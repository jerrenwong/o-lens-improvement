"""CPU tests of x1_jfit.py / x1_jpost.py on the tiny random Qwen3.5 (d=64, 8 layers, real Qwen tokenizer).
Run with scripts/x1/tests_j/run_tests.sh. Writes runs/x1/j/cpu_tests.json. Scratch under $X1J_WORK (/dev/shm).

Stand-ins: the pool (runs/x1/pool_100k.json is not written yet) is built from the ao1 passages
(runs/e1/prefixes.json, ao1 seed order) cut into prefix (5..24 tokens) + continuation (up to 32 tokens); ids 0..2299
with ids >= 2000 as training ids. x1_prompts.py is the real one.
"""
import json
import os
import random
import shutil
import sys
import time
from argparse import Namespace

R = "/workspace/o-lens-improvement"
W = os.environ.get("X1J_WORK", "/dev/shm/x1j/work")
TINY = os.environ.get("X1J_TINY", "/dev/shm/x1j/tiny")
os.makedirs(W, exist_ok=True)
os.environ["X1_POOL"] = f"{W}/pool.json"
sys.path.insert(0, f"{R}/scripts/x1")
import x1_jfit as J  # noqa: E402
import ao1_fit as A  # noqa: E402
import torch as t  # noqa: E402
from workspace_lens.config import LensConfig  # noqa: E402
from workspace_lens.fitting.types import ExpertFitSums  # noqa: E402
from workspace_lens.lrp import apply_lrp_rules_for_mode  # noqa: E402
from workspace_lens.routing.router import ActivationRouterCollection  # noqa: E402

t.manual_seed(0)
LAY = [2, 4, 6]
LS = "2,4,6"
RES = {}
OUT = f"{R}/runs/x1/j/cpu_tests.json"


def log(k, v):
    RES[k] = v
    print(f"[test] {k}: {json.dumps(v)}", flush=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(RES, f, indent=1)


def rel(a, b):
    return float((a - b).norm() / b.norm())


# ------------------------------------------------------------------ stand-in pool
model = J.load_model(TINY)
tok = model.tokenizer
if not os.path.exists(f"{W}/pool.json"):
    data, order = A.passages()
    pool, j = [], 0
    while len(pool) < 2300:
        text = data[order[j]]["text"].strip("\n")
        j += 1
        ids = tok(text, add_special_tokens=False).input_ids
        P = 5 + len(pool) % 20
        if len(ids) < P + 4:
            continue
        pi, ci = ids[:P], ids[P:P + 32]
        pool.append(dict(id=len(pool), src="e1", kind="standin", prefix=tok.decode(pi), cont=tok.decode(ci),
                         prefix_ids=pi, cont_ids=ci))
    json.dump(pool, open(f"{W}/pool.json", "w"))
    json.dump(list(range(2000, 2300)), open(f"{W}/ids.json", "w"))
pool = json.load(open(f"{W}/pool.json"))
IDS = f"{W}/ids.json"


def fit(out, layout, n, lrp="none", rpp=64, ids=IDS, router=None, fresh=True):
    if fresh and os.path.exists(out):
        shutil.rmtree(out)
    J.cmd_fit(Namespace(model=TINY, layout=layout, ids_file=ids, n=n, lrp=lrp, rpp=rpp, layers=LS,
                        router=router or f"{W}/routers/router_{J.SRCSET[layout]}_K8.pt", out=out))


def sums(d):
    st = t.load(f"{d}/experts_K8_checkpoint.pt", map_location="cpu", weights_only=True)
    return ExpertFitSums.from_state_dict(st)


# ------------------------------------------------------------------ routers
for src in ("raw", "asked", "asked_nextword", "asked_reply"):
    J.cmd_router(Namespace(model=TINY, src=src, ids_file=IDS, nr=60, layers=LS, out=f"{W}/routers/router_{src}_K8.pt"))
    info = json.load(open(f"{W}/routers/router_{src}_K8.json"))
    rc = ActivationRouterCollection.load(f"{W}/routers/router_{src}_K8.pt")
    log(f"router_{src}", dict(K=rc.num_clusters, proj=rc.projection_dim, positions=info["n_positions"],
                             counts_layer4=info["counts"]["4"]))


# ------------------------------------------------------------------ brute force
def brute_full(ids, layer, lrp):
    """Jfull[q, i, p, :] = d h_7[q, i] / d h_layer[p] (full sequence, no cache), all q, i."""
    st = {}

    def repl(m, i, o):
        h = o if t.is_tensor(o) else o[0]
        x = h.detach().clone().requires_grad_(True)
        st["x"] = x
        return x if t.is_tensor(o) else (x, *o[1:])

    def grab(m, i, o):
        st["y"] = o if t.is_tensor(o) else o[0]

    TL = len(model.layers) - 1
    with apply_lrp_rules_for_mode(model, lrp), t.enable_grad():
        h1 = model.layers[layer].register_forward_hook(repl)
        h2 = model.layers[TL].register_forward_hook(grab)
        try:
            model.forward(t.tensor(ids)[None])
        finally:
            h1.remove()
            h2.remove()
    y, x = st["y"][0], st["x"]
    S, d = y.shape
    out = t.zeros(S, d, S, d)
    for q in range(S):
        for i in range(d):
            (g,) = t.autograd.grad(y[q, i], x, retain_graph=True)
            out[q, i] = g[0]
    return out


def brute_layout(recs, layer, lrp):
    """sum_{p in sources} d (sum_{q in targets} h_7[q]) / d h_layer[p], full sequence, one backward per output dim."""
    ref = t.zeros(64, 64)
    TL = len(model.layers) - 1
    for r in recs:
        st = {}

        def repl(m, i, o):
            h = o if t.is_tensor(o) else o[0]
            x = h.detach().clone().requires_grad_(True)
            st["x"] = x
            return x if t.is_tensor(o) else (x, *o[1:])

        def grab(m, i, o):
            st["y"] = o if t.is_tensor(o) else o[0]

        with apply_lrp_rules_for_mode(model, lrp), t.enable_grad():
            h1 = model.layers[layer].register_forward_hook(repl)
            h2 = model.layers[TL].register_forward_hook(grab)
            try:
                model.forward(t.tensor(r["ids"])[None])
            finally:
                h1.remove()
                h2.remove()
        y = st["y"][0, r["tgt"]].sum(0)
        for i in range(64):
            (g,) = t.autograd.grad(y[i], st["x"], retain_graph=i < 63)
            ref[i] += g[0, r["pos"]].sum(0)
    return ref


def records(layout, n, ids_list=None):
    ids_list = ids_list or json.load(open(IDS))
    return [J.make_record(tok, pool[i], layout) for i in ids_list[:n]]


t0 = time.time()
for lrp in ("none", "rlens"):
    for layout in J.LABEL:
        n = 2
        fit(f"{W}/brute_{layout}_{lrp}", layout, n, lrp=lrp, rpp=64)
        S = sums(f"{W}/brute_{layout}_{lrp}/slot0")
        recs = records(layout, n)
        res = {}
        for layer in (2, 6):
            got = S.layer_sums_L_dict[layer].weighted_jacobian_row_sum_EFN.sum(0)
            ref = brute_layout(recs, layer, lrp)
            res[layer] = dict(relF=rel(got, ref), maxabs=float((got - ref).abs().max()), refmax=float(ref.abs().max()))
        cnt = int(S.layer_sums_L_dict[2].position_count_E.sum())
        log(f"brute_{layout}_{lrp}", dict(layers=res, positions=cnt, expected_positions=sum(len(r["pos"]) for r in recs),
                                          seq=[len(r["ids"]) for r in recs], n_tgt=[len(r["tgt"]) for r in recs]))
# rows-per-pass invariance (4 passes of 16 rows vs 1 pass of 64)
fit(f"{W}/rpp16", "next_all", 2, lrp="rlens", rpp=16)
a_, b_ = sums(f"{W}/rpp16/slot0"), sums(f"{W}/brute_next_all_rlens/slot0")
log("rpp16_vs_rpp64_next_all_rlens", {l: rel(a_.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN,
                                               b_.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN) for l in LAY})
print(f"brute section {time.time() - t0:.0f}s", flush=True)

# ------------------------------------------------------------------ causality (next_all)
r = records("next_all", 1)[0]
layer = 4
Jf = brute_full(r["ids"], layer, "none")
router = ActivationRouterCollection.load(f"{W}/routers/router_raw_K8.pt")
cfg = LensConfig(hf_model_name=TINY, checkpoint_name="c", artifacts_base_dir=W, source_layers=LAY,
                 relative_end_transport_layer=-1, jacobian_rows_per_pass=64, max_seq_len=4096,
                 skip_first_n_positions=0, checkpoint_every_n_prompts=None, lrp_mode="none")
worst, upper, rows = 0.0, 0.0, []
for p in r["pos"]:
    for cache in (True, False):
        J.X1Trainer.prefix_cache = cache
        tr = J.X1Trainer(cfg, model, [], router_collections_K_dict={8: router})
        tr.fit_step(json.dumps(dict(ids=r["ids"], pos=[p], tgt=r["tgt"])))
        got = tr.fit_sums_K_dict[8].layer_sums_L_dict[layer].weighted_jacobian_row_sum_EFN.sum(0)
        ref = sum(Jf[q, :, p] for q in r["tgt"] if q >= p)
        worst = max(worst, rel(got, ref))
    upper = max(upper, float(Jf[[q for q in r["tgt"] if q < p], :, p].abs().max()) if p > r["tgt"][0] else 0.0)
    rows.append(dict(p=p, n_later_targets=sum(q >= p for q in r["tgt"]), relF=rel(got, ref)))
J.X1Trainer.prefix_cache = True
log("causality_next_all", dict(layer=layer, worst_relF=worst, max_abs_J_target_before_source=upper,
                               seq=len(r["ids"]), per_source=rows))

# ------------------------------------------------------------------ equivalence with ao1_fit (layout asked)
J.SRC0 = 0  # ao1 takes every passage token as a source
data = [{"text": pool[i]["prefix"]} for i in json.load(open(IDS))[:3]]
A.passages = lambda: (data, list(range(len(data))))
old = A.prompt_records(tok, "unstated", 3)
new = records("asked", 3)
same_tokens = all(o["ids"] == n_["ids"] and o["pos"] == n_["pos"] for o, n_ in zip(old, new))
router = ActivationRouterCollection.load(f"{W}/routers/router_asked_K8.pt")
cfg = LensConfig(hf_model_name=TINY, checkpoint_name="e", artifacts_base_dir=W, source_layers=LAY,
                 relative_end_transport_layer=-1, jacobian_rows_per_pass=16, max_seq_len=4096,
                 skip_first_n_positions=0, checkpoint_every_n_prompts=None, lrp_mode="rlens")
ta = A.AskTrainer(cfg, model, [], router_collections_K_dict={8: router})
ta.mass = []
tb = J.X1Trainer(cfg, model, [], router_collections_K_dict={8: router})
for o, n_ in zip(old, new):
    ta.fit_step(json.dumps(dict(ids=o["ids"], pos=o["pos"])))
    tb.fit_step(json.dumps(dict(ids=n_["ids"], pos=n_["pos"], tgt=n_["tgt"])))
eq = {}
for l in LAY:
    x, y = ta.fit_sums_K_dict[8].layer_sums_L_dict[l], tb.fit_sums_K_dict[8].layer_sums_L_dict[l]
    eq[l] = dict(maxabs=float((x.weighted_jacobian_row_sum_EFN - y.weighted_jacobian_row_sum_EFN).abs().max()),
                 counts_equal=bool(t.equal(x.position_count_E, y.position_count_E)))
log("equivalence_ao1_asked_rlens", dict(same_prompt_ids_and_sources=same_tokens, layers=eq,
                                        n_src=[len(o["pos"]) for o in old]))
J.SRC0 = 3

# ------------------------------------------------------------------ snapshots, blocks, resume
fit(f"{W}/snapA", "next_end", 128, lrp="rlens")
ids = json.load(open(IDS))
json.dump(ids[64:], open(f"{W}/ids_block.json", "w"))
fit(f"{W}/blockB", "next_end", 64, lrp="rlens", ids=f"{W}/ids_block.json")
s128, s64, sB = sums(f"{W}/snapA/snap_n128"), sums(f"{W}/snapA/snap_n64"), sums(f"{W}/blockB/snap_n64")
blk = {l: dict(relF=rel(s128.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN - s64.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN,
                        sB.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN),
               counts_equal=bool(t.equal(s128.layer_sums_L_dict[l].position_count_E - s64.layer_sums_L_dict[l].position_count_E,
                                         sB.layer_sums_L_dict[l].position_count_E))) for l in LAY}
log("snapshot_block_128_minus_64_vs_fit_on_64_127", blk)
# interruption: stop at the first write >= 40 (slot at 48), then rerun to 128
os.environ["X1_STOP_AT"] = "40"
try:
    fit(f"{W}/snapC", "next_end", 128, lrp="rlens")
except SystemExit as e:
    print("stopped:", e.code, json.load(open(f"{W}/snapC/resume.json")))
os.environ["X1_STOP_AT"] = ""
stopped_at = json.load(open(f"{W}/snapC/resume.json"))["n"]
fit(f"{W}/snapC", "next_end", 128, lrp="rlens", fresh=False)
# continuation: 64 then 128 in two calls
fit(f"{W}/snapD", "next_end", 64, lrp="rlens")
fit(f"{W}/snapD", "next_end", 128, lrp="rlens", fresh=False)
sC, sD = sums(f"{W}/snapC/snap_n128"), sums(f"{W}/snapD/snap_n128")
iC = json.load(open(f"{W}/snapC/snap_n128/info.json"))
log("resume_identical", dict(
    stopped_at=stopped_at,
    interrupted_equal={l: bool(t.equal(sC.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN, s128.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN)) for l in LAY},
    continued_64_to_128_equal={l: bool(t.equal(sD.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN, s128.layer_sums_L_dict[l].weighted_jacobian_row_sum_EFN)) for l in LAY},
    ids_written_ok=iC["ids"] == ids[:128], timing_entries=len(iC["timing"])))

# ------------------------------------------------------------------ x1_jpost
import subprocess  # noqa: E402
LD = f"{W}/lenses"
shutil.rmtree(LD, ignore_errors=True)
PY = [sys.executable, "-s", f"{R}/scripts/x1/x1_jpost.py", "--model", "Qwen/Qwen3.5-9B", "--load", TINY, "--tag", "tiny",
      "--lens-dir", LD, "--scratch", f"{W}/scratch", "--cache-path", f"{W}/readout_cache.pt"]
for extra in (["--snap", f"{W}/snapA/snap_n128", "--form", "both"],
              ["--snap", f"{W}/snapA/snap_n128", "--minus", f"{W}/snapA/snap_n64", "--form", "single"]):
    p = subprocess.run(PY + extra, capture_output=True, text=True)
    print(p.stdout[-3000:], p.stderr[-3000:], flush=True)
    assert p.returncode == 0
files = sorted(os.listdir(LD))
chk = {}
for f in files:
    if not f.endswith(".pt"):
        continue
    L = t.load(f"{LD}/{f}", weights_only=False)
    chk[f] = dict(layers=L["layers"], shape=list(L["W"][4].shape), dtype=str(L["W"][4].dtype), b=L["b"], meta={k: L["meta"][k] for k in
              ("estimator", "target", "n", "draw", "orientation_maxabs", "fit_gpu_seconds")})
# the single lens is the pooled matrix of the sums
S = s128.layer_sums_L_dict[4]
L1 = t.load(f"{LD}/jpp_single__next_end__n128.pt", weights_only=False)
chk["single_equals_pooled_sum"] = bool(t.allclose(L1["W"][4].float(), S.weighted_jacobian_row_sum_EFN.sum(0) / S.weight_sum_E.sum(), rtol=2e-3, atol=1e-4))
Ld = t.load(f"{LD}/jpp_single__next_end__n64_d1.pt", weights_only=False)
chk["draw1_equals_block_fit"] = rel(Ld["W"][4].float(), sB.layer_sums_L_dict[4].weighted_jacobian_row_sum_EFN.sum(0) / sB.layer_sums_L_dict[4].weight_sum_E.sum())
wj = json.load(open(f"{LD}/jpp_experts__next_end__n128_expert_weights.json"))
chk["weights_json_keys"] = list(wj)[:6]
chk["files"] = files
log("jpost", chk)
print("ALL DONE", flush=True)
