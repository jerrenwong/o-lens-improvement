"""x1: one Jacobian fitter (J++ backward rules, K=8 experts + pooled) for the five Task-1 target layouts.

Built on scripts/ao1/ao1_fit.py (AskTrainer: the authors' ExpertJacobianRelPTrainer + prefix cache + LRP surgery,
validated against brute force) and scripts/w3/fitwrap.py (gc after every prompt; memory cap). Only the record
builder, the source set and the cotangent positions are generalised.

Layouts (INTERFACE.md "Targets"; P = len(prefix_ids); sources always = prefix tokens with index >= 3):
  next_all       ids = prefix_ids + cont_ids (raw)   sources 3..P-1   targets 3..len(ids)-1 (cotangent 1 at each)
  next_end       ids = prefix_ids (raw)              sources 3..P-1   target  P-1
  asked          ids = x1_prompts.build_question(tok, prefix, "unstated")   sources = in-prompt prefix tokens [3:]
  asked_nextword / asked_reply: the same with labels "nextword" / "reply"    target = last prompt token
Per source p the backward gives G_p = d(sum_{q in targets} h_L[q]) / d h_l[p] (= sum over targets q >= p, by
causality; targets before the first source are dropped, they contribute 0). Accumulated as the stock ExpertFitSums
(per expert e: sum_{p in e} G_p, count). Pooled (single) lens = sum_e sums / sum_e counts; experts via x1_jpost.

    python x1_jfit.py fit    --model M --layout L --ids-file F --n N --lrp rlens --rpp 16 --out DIR [--router R]
    python x1_jfit.py router --model M --src raw|asked|asked_nextword|asked_reply --ids-file F --nr 1000 --out R.pt
DIR gets: snap_n<n>/ (n in 64,128,256,512,1024,...: stock experts_K8_checkpoint.pt + info.json with the ids),
resume slots slot0/ slot1/ + resume.json pointer, ids_used.json, timing.json. Rerunning with a larger --n resumes
from the pointer (no recomputation). Env: X1_EVERY (resume-slot cadence, default 16), X1_MEM_GB (GPU cap, 70),
X1_STOP_AT (test hook: exit after that many prompts), X1_POOL (pool path), X1_SRC0 (first source index, 3).
"""
import argparse
import gc
import hashlib
import json
import os
import sys
import time

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ao1")
sys.path.insert(0, f"{R}/scripts/x1")
import ao1_fit as A  # noqa: E402  (hides fla unless JA1_FLA=1; imports the stock trainer)
import torch as t  # noqa: E402

from jlens.hooks import ActivationRecorder  # noqa: E402
from workspace_lens.config import LensConfig  # noqa: E402
from workspace_lens.fitting.types import ExpertFitSums  # noqa: E402
from workspace_lens.fitting.utils import expert_checkpoint_filename, source_gradients_summed_over_streams  # noqa: E402
from workspace_lens.routing.router import ActivationRouterCollection  # noqa: E402

POOL = os.environ.get("X1_POOL", f"{R}/runs/x1/pool_100k.json")
LAYERS = {"Qwen/Qwen3.5-2B": [3, 6, 9, 12, 15, 18, 21], "Qwen/Qwen3.5-9B": [4, 8, 12, 16, 20, 24, 28]}
LABEL = {"next_all": None, "next_end": None, "asked": "unstated", "asked_nextword": "nextword", "asked_reply": "reply"}
SRCSET = {"next_all": "raw", "next_end": "raw", "asked": "asked", "asked_nextword": "asked_nextword",
          "asked_reply": "asked_reply"}
SRC0 = int(os.environ.get("X1_SRC0", "3"))  # first source index (the 4th token); 0 only for the ao1 reproduction check
K = 8
SNAPS = (64, 128, 256, 512, 1024, 2048, 4096)
EVERY = int(os.environ.get("X1_EVERY", "16"))


def sha1(ids):
    return hashlib.sha1(json.dumps(list(ids)).encode()).hexdigest()


def load_pool(ids):
    pool = json.load(open(POOL))
    out = []
    for i in ids:
        ex = pool[i]
        assert ex["id"] == i, (ex["id"], i)
        out.append(ex)
    return out


def make_record(tok, ex, layout):
    """{id, ids, pos (sources), tgt (cotangent positions)} for one pool example."""
    if LABEL[layout] is None:
        P = len(ex["prefix_ids"])
        ids = list(ex["prefix_ids"]) + (list(ex["cont_ids"]) if layout == "next_all" else [])
        src = list(range(SRC0, P))
        tgt = list(range(SRC0, len(ids))) if layout == "next_all" else [P - 1]
    else:
        import x1_prompts
        prompt, span = x1_prompts.build_question(tok, ex["prefix"], LABEL[layout])
        ids, pp = A.encode(tok, prompt, span)
        src = pp[SRC0:]  # index >= 3 in the IN-PROMPT tokenisation of the passage span (INTERFACE, 10 Dec)
        tgt = [len(ids) - 1]
        match = [ids[q] for q in pp[1:]] == list(ex["prefix_ids"][1:])
    assert src and tgt[-1] >= src[-1], (ex["id"], src, tgt)
    r = dict(id=ex["id"], ids=ids, pos=src, tgt=tgt)
    if LABEL[layout] is not None:
        r["inprompt_match"] = match  # in-prompt passage tokens [1:] == raw prefix_ids[1:]
    return r


def load_model(name):
    if t.cuda.is_available():
        return A.load_model(name)
    import jlens  # CPU test path: fp32 so brute-force checks are tight
    from transformers import AutoModelForCausalLM, AutoTokenizer
    hf = AutoModelForCausalLM.from_pretrained(name, dtype=t.float32, attn_implementation="sdpa")
    for p in hf.parameters():
        p.requires_grad_(False)
    return jlens.from_hf(hf, AutoTokenizer.from_pretrained(name))


# ------------------------------------------------------------------ trainer


class X1Trainer(A.AskTrainer):
    """AskTrainer (prefix cache before the first source, LRP surgery, stock routing/accumulation) with the cotangent
    at an arbitrary target set, own snapshot/resume writes, per-prompt timing and the fitwrap gc fix."""

    out = None
    ids = None
    timing = None
    _ptr_dir = None

    def _run_fit_forward(self, prompt):
        rec = json.loads(prompt)
        fs = super()._run_fit_forward(prompt)
        a = rec["pos"][0] if self.prefix_cache else 0
        tg = [q - a for q in rec["tgt"] if q >= a]  # targets before the first source: zero gradient (causality)
        self._tgt = t.tensor(tg, dtype=t.long)
        return fs

    def _backward_passes(self, fs):
        d, B = self.model.d_model, self.config.jacobian_rows_per_pass
        target = fs.target_residual_BSF
        tg = self._tgt.to(target.device)
        b = t.arange(B, device=target.device)
        cot = t.zeros_like(target)
        starts = list(range(0, d, B))
        for k, ds in enumerate(starts):
            n = min(B, d - ds)
            cot.zero_()
            cot[b[:n, None], tg[None, :], ds + b[:n, None]] = 1.0
            grads = tuple(source_gradients_summed_over_streams(fs, cot, retain_graph=k < len(starts) - 1))
            yield ds, n, grads
            del grads

    def _fit_prompt(self, prompt_idx, prompt, prompt_start_time):
        cuda = t.cuda.is_available()
        if cuda:
            t.cuda.synchronize()
        t0 = time.time()
        super()._fit_prompt(prompt_idx, prompt, prompt_start_time)
        if cuda:
            t.cuda.synchronize()
        rec = json.loads(prompt)
        self.timing.append(dict(id=self.ids[prompt_idx], sec=round(time.time() - t0, 3), seq=len(rec["ids"]),
                                graph=len(rec["ids"]) - (rec["pos"][0] if self.prefix_cache else 0),
                                n_src=len(rec["pos"]), n_tgt=len(rec["tgt"]),
                                inprompt_match=rec.get("m"),
                                peak_gb=round(t.cuda.max_memory_allocated() / 2**30, 2) if cuda else 0.0))
        gc.collect()  # fitwrap leak fix (prefix-cache reference cycle)
        if cuda:
            t.cuda.empty_cache()

    def write_checkpoint(self, *, final=False):
        n = self.next_prompt_idx
        if n == getattr(self, "_written", -1):
            return
        if n in SNAPS:
            d = f"{self.out}/snap_n{n}"
        elif final or n % EVERY == 0:
            d = f"{self.out}/slot0" if self._ptr_dir != f"{self.out}/slot0" else f"{self.out}/slot1"
        else:
            return
        self._write_to(d)  # stock per-K checkpoint, in-place writes (SnapMixin)
        info = dict(n=n, ids=self.ids[:n], ids_sha1=sha1(self.ids[:n]), timing=self.timing[:n],
                    layout=self.layout, lrp=self.config.lrp_mode, rpp=self.config.jacobian_rows_per_pass,
                    model=self.config.hf_model_name, layers=self.source_layers, router=self.router_path, src0=SRC0)
        with open(f"{d}/info.json", "w") as f:
            json.dump(info, f)
        with open(f"{self.out}/resume.json", "w") as f:
            json.dump(dict(n=n, dir=d), f)
        self._ptr_dir, self._written = d, n
        with open(f"{self.out}/ids_used.json", "w") as f:
            json.dump(self.ids[:n], f)
        with open(f"{self.out}/timing.json", "w") as f:
            json.dump(timing_summary(self.timing[:n]) | dict(per_example=self.timing[:n]), f)
        mx = t.cuda.max_memory_reserved() / 2**30 if t.cuda.is_available() else 0
        print(f"[x1] wrote {d} at n={n} ({time.strftime('%T')}, max reserved {mx:.1f} GiB)", flush=True)
        stop = int(os.environ.get("X1_STOP_AT", "0") or 0)
        if stop and n >= stop and not final:
            print(f"[x1] X1_STOP_AT={stop}: stopping", flush=True)
            raise SystemExit(3)


def timing_summary(tm):
    if not tm:
        return {}
    s = [x["sec"] for x in tm[1:]] or [tm[0]["sec"]]  # first example includes warm-up
    return dict(n=len(tm), sec_per_example=sum(s) / len(s), sec_total=sum(x["sec"] for x in tm),
                peak_gb=max(x["peak_gb"] for x in tm), mean_seq=sum(x["seq"] for x in tm) / len(tm),
                mean_graph=sum(x["graph"] for x in tm) / len(tm), mean_src=sum(x["n_src"] for x in tm) / len(tm),
                mean_tgt=sum(x["n_tgt"] for x in tm) / len(tm))


def resume(tr):
    p = f"{tr.out}/resume.json"
    if not os.path.exists(p):
        return 0
    ptr = json.load(open(p))
    n, d = ptr["n"], ptr["dir"]
    info = json.load(open(f"{d}/info.json"))
    assert info["n"] == n and info["ids"] == tr.ids[:n], "resume: id list differs from the one fitted so far"
    assert info["layout"] == tr.layout and info["lrp"] == tr.config.lrp_mode, info
    st = t.load(f"{d}/{expert_checkpoint_filename(K)}", map_location="cpu", weights_only=True)
    assert st["config"]["num_prompts_trained_on"] == n
    tr.fit_sums_K_dict[K] = ExpertFitSums.from_state_dict(st)
    tr.position_records = list(st["position_records"])
    tr.completed_prompt_count = tr.next_prompt_idx = n
    tr.timing = list(info["timing"])
    tr._ptr_dir, tr._written = d, n
    print(f"[x1] resumed at n={n} from {d}", flush=True)
    return n


def cmd_fit(a):
    ids = json.load(open(a.ids_file))[:a.n]
    assert len(ids) == a.n and min(ids) >= 2000, "need n training ids (>= 2000)"
    os.makedirs(a.out, exist_ok=True)
    p = f"{a.out}/resume.json"
    if os.path.exists(p) and json.load(open(p))["n"] >= a.n:
        print(f"[x1] {a.out} already holds n >= {a.n}; nothing to do", flush=True)
        return
    if t.cuda.is_available():
        gb = float(os.environ.get("X1_MEM_GB", "70"))
        t.cuda.set_per_process_memory_fraction(min(1.0, gb * 2**30 / t.cuda.get_device_properties(0).total_memory))
    model = load_model(a.model)
    tok = model.tokenizer
    recs = [make_record(tok, ex, a.layout) for ex in load_pool(ids)]
    print("[x1] example:", repr(tok.decode(recs[0]["ids"])), flush=True)
    print("[x1] its sources:", repr(tok.decode([recs[0]["ids"][q] for q in recs[0]["pos"]])),
          "| targets:", len(recs[0]["tgt"]), flush=True)
    router_path = a.router or f"{os.path.dirname(a.out.rstrip('/'))}/routers/router_{SRCSET[a.layout]}_K8.pt"
    router = ActivationRouterCollection.load(router_path)
    assert router.num_clusters == K
    layers = [int(x) for x in a.layers.split(",")] if a.layers else LAYERS[a.model]
    cfg = LensConfig(hf_model_name=a.model, checkpoint_name="x1", artifacts_base_dir=a.out, source_layers=layers,
                     relative_end_transport_layer=-1, jacobian_rows_per_pass=a.rpp, max_seq_len=4096,
                     skip_first_n_positions=0, checkpoint_every_n_prompts=1, lrp_mode=a.lrp,
                     creation_time=A.FIXED_TIME)
    X1Trainer.prefix_cache = os.environ.get("JA1_PREFIX_CACHE", "1") == "1"
    tr = X1Trainer(cfg, model, [json.dumps(dict(ids=r["ids"], pos=r["pos"], tgt=r["tgt"], m=r.get("inprompt_match"))) for r in recs],
                   router_collections_K_dict={K: router})
    tr.out, tr.ids, tr.layout, tr.router_path, tr.timing = a.out, ids, a.layout, router_path, []
    n0 = resume(tr)
    t0 = time.time()
    tr.fit()
    dt = time.time() - t0
    s = timing_summary(tr.timing)
    print(f"[x1] done n={a.n} (resumed at {n0}) in {dt:.0f}s; {json.dumps(s)}", flush=True)


def cmd_router(a):
    """K=8 router (authors' settings: unit norm, PCA 64, k-means++ seed 0 inside ActivationRouterCollection) on the
    source positions of the first nr ids, for one source set (raw prefix tokens or in-prompt prefix tokens)."""
    ids = json.load(open(a.ids_file))[:a.nr]
    model = load_model(a.model)
    tok = model.tokenizer
    layout = {"raw": "next_end", "asked": "asked", "asked_nextword": "asked_nextword", "asked_reply": "asked_reply"}[a.src]
    layers = [int(x) for x in a.layers.split(",")] if a.layers else LAYERS[a.model]
    acts = {l: [] for l in layers}
    with t.no_grad():
        for ex in load_pool(ids):
            r = make_record(tok, ex, layout)
            with ActivationRecorder(model.layers, at=layers) as rec:
                model.forward(t.tensor(r["ids"], device=model.input_device)[None])
            for l in layers:
                acts[l].append(rec.activations[l][0, r["pos"]].float().cpu())
    acts = {l: t.cat(v) for l, v in acts.items()}
    rc = ActivationRouterCollection(K, 64, seed=0)
    rc.fit(acts)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    rc.save(a.out)
    dev = model.input_device
    counts = {l: t.bincount(rc.assign(acts[l].to(dev), l).cpu(), minlength=K).tolist() for l in layers}
    json.dump(dict(src=a.src, ids_sha1=sha1(ids), n_ids=len(ids), n_positions=acts[layers[0]].shape[0],
                   counts=counts), open(a.out.replace(".pt", ".json"), "w"))
    print(f"[x1 router] {a.src}: {len(ids)} ids, {acts[layers[0]].shape[0]} positions; counts {counts}", flush=True)


if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(message)s")
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["fit", "router"])
    ap.add_argument("--model", required=True)
    ap.add_argument("--layout", choices=list(LABEL))
    ap.add_argument("--src", choices=["raw", "asked", "asked_nextword", "asked_reply"])
    ap.add_argument("--ids-file", required=True)
    ap.add_argument("--n", type=int)
    ap.add_argument("--nr", type=int, default=1000)
    ap.add_argument("--lrp", default="rlens", choices=["rlens", "none"])
    ap.add_argument("--rpp", type=int, default=16)
    ap.add_argument("--layers", default=None, help="comma list (default: the INTERFACE read layers)")
    ap.add_argument("--router", default=None, help="default <out>/../routers/router_<srcset>_K8.pt")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    {"fit": cmd_fit, "router": cmd_router}[a.cmd](a)
