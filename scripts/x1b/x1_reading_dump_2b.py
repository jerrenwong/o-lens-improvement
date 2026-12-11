"""x1b 2B copy of scripts/x1/x1_reading_dump.py. Differences: MODEL/LAYERS/bench/split for 2B, items from
runs/x1/2b/reading_items_2b.json, outputs under runs/x1/2b/reading (model_next_2b.json), residual check at layer 21,
default shown layers 15,18,21.

x1 reading dump: what each lens reads out on the 30 fixed items of runs/x1/reading_items.json (9B).

Two steps:
  1. model-next (once, needs the full model, i.e. a GPU pod):
       /root/jpp_lens/.venv/bin/python scripts/x1/x1_reading_dump.py model-next
     -> runs/x1/reading/model_next_2b.json: per item the model's own top-5 next tokens at the benchmark's readout position
        (input = model.encode(prompt), the harness tokenization, cut after the bench's readout position),
        plus a check that the forward pass reproduces the bench's cached residual at layer 28.
  2. dump (lite model; hub CPU: --device cpu with .hf27/cpuenv python, or a pod):
       python scripts/x1/x1_reading_dump.py dump <batch name> <lens list json> [--device cpu|cuda]
     lens list json = [{"name": display name, "cand": candidate file, "env": {VAR: value}}, ...]
     Each lens is built with the same ctx as auto/evaluate.py builds under --lite --filter f4 (so lam searches etc. are
     the candidate's own FIT-split rule); only the 30 reading items are transported. Nothing is fitted on them.
     -> runs/x1/reading/<name>.json   : per lens, item, read layer: top-10 word groups under the full filter (f4: masked ids,
                                         one token per word group), top-10 raw tokens with no filter, f4 group rank of the
                                         best accepted answer; plus the item's prompt, accepted answers, model top-5 next
        runs/x1/reading/<name>_blind.md: per item, lens lists labelled by random codes re-drawn per item (layers 20, 24, 28, best)
        runs/x1/reading/<name>_key.json: code -> lens name per item
        runs/x1/reading/<name>_open.md : the same lists with lens names
Best layer = the read layer where the best accepted answer has its lowest f4 rank (ties: the later layer)."""
import argparse
import importlib.util
import json
import os
import random
import sys
from pathlib import Path
from types import SimpleNamespace

import torch

R = Path("/workspace/o-lens-improvement")
OUT = R / "runs/x1/2b/reading"
ITEMS = json.loads((R / "runs/x1/2b/reading_items_2b.json").read_text())["items"]
MODEL = "Qwen/Qwen3.5-2B"
LAYERS = [3, 6, 9, 12, 15, 18, 21]
SHOW = [int(x) for x in os.environ.get("X1_READ_SHOW", "15,18,21").split(",")]  # table256: 12,20,24,28
sys.path.insert(0, str(R / "src"))
torch.set_grad_enabled(False)


def load_eval():
    spec = importlib.util.spec_from_file_location("x1_eval_cfg", R / "auto" / "evaluate.py")
    ev = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ev)
    return ev


def bench_rows(bench):
    pos = {k: i for i, k in enumerate(zip(bench.eval_slugs, bench.item_names, strict=True))}
    rows = []
    for it in ITEMS:
        i = pos[(it["task"], it["name"])]
        assert bench.split[i] != "fit", it["name"]
        rows.append(i)
    return rows


def model_next():
    from olens.readout import Bench
    from workspace_lens import get_hf_model
    bench = Bench.load(R / "artifacts/bench/qwen3.5-2b.pt")
    rows = bench_rows(bench)
    model = get_hf_model(MODEL, attn_implementation="sdpa")
    hf, tok = model._hf_model, model.tokenizer
    dev = next(hf.parameters()).device
    out = {}
    for it, i in zip(ITEMS, rows):
        ids = model.encode(it["prompt"])  # harness tokenization (as the bench was built)
        ids = ids if torch.is_tensor(ids) else torch.tensor(ids)
        ids = ids.reshape(1, -1)
        p = bench.readout_positions[i] if bench.readout_positions is not None else ids.shape[1] - 1
        ids = ids[:, : p + 1].to(dev)
        o = hf(ids, output_hidden_states=True)
        lg = o.logits[0, -1].float()
        h28 = o.hidden_states[22][0, -1].float().cpu()  # hidden_states[0] = embeddings; block l output = [l + 1]
        ref = bench.resid[21][i]
        rel = float((h28 - ref).norm() / ref.norm())
        pr = torch.softmax(lg, -1)
        top = pr.topk(5)
        out[it["name"]] = dict(task=it["task"], top5=[tok.decode([j]) for j in top.indices.tolist()],
                               p=[round(float(x), 4) for x in top.values.tolist()], resid28_rel_diff=rel)
        print(it["name"], out[it["name"]]["top5"], f"resid check {rel:.2e}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "model_next_2b.json", "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)


def build_ctx(device):
    """auto/evaluate.py's ctx under --lite --filter f4 (same code, device as given)."""
    ev = load_eval()
    cfg = ev.MODELS[MODEL]
    from olens.readout import Bench
    from workspace_lens.utils import load_lens_file
    sys.path.insert(0, str(R / "scripts" / "perf1"))
    import lite_model
    name = MODEL
    if device == "cpu":
        lite = str(R / ".hf27/cpu9b")
        lite_model._snapshot_file = lambda _m, fn: str(Path(lite) / fn)
        name = lite
    model = lite_model.get_lite_model(name, device=device)
    bench = Bench.load(R / cfg["bench"])
    split = json.loads((R / "auto/split_2b.json").read_text())
    pos = {k: i for i, k in enumerate(zip(bench.eval_slugs, bench.item_names, strict=True))}
    fit_idx = sorted(pos[tuple(k)] for k in split["fit"])
    assert fit_idx == bench.index("fit")

    def lens_dict(path):
        L = load_lens_file(str(R / path), hf_model_name=name)
        return {int(l): v.to(device).float() for l, v in L.jacobians_L_dict_FN.items()}

    fs = importlib.util.spec_from_file_location("w1_filters", R / "auto" / "filters.py")
    fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
    FL = fm.Filters(model.tokenizer, model._lm_head.weight.shape[0], [bench])
    FLT = FL.apply("f4")
    fi = torch.as_tensor(fit_idx, dtype=torch.long)
    fit = SimpleNamespace(resid={l: v[fi].to(device).float() for l, v in bench.resid.items()},
                          candidates=[bench.candidates[i] for i in fit_idx],
                          eval_slugs=[bench.eval_slugs[i] for i in fit_idx],
                          item_names=[bench.item_names[i] for i in fit_idx],
                          excluded_ids=bench.excluded_ids.clone(), group_ids=FLT.group_ids, filter_level="f4")
    ctx = SimpleNamespace(model=model, J=lens_dict(cfg["J"]), JPP=lens_dict(cfg["JPP"]), fit=fit,
                          dict_path=lambda layer, space: str(R / cfg["dicts"](layer, space)),
                          wikitext=lite_model.lite_blocked("ctx.wikitext"), readout_layers=list(cfg["layers"]),
                          device=device, filters=FL)
    return ctx, bench, FL, FLT


def clean(s):
    return s.replace("�", "?").replace("\n", "\\n").replace("|", "/")


def dump(name, lens_list, device):
    from olens.readout import group_candidate_ranks, unembed_logits
    ctx, bench, FL, FLT = build_ctx(device)
    tok = ctx.model.tokenizer
    rows = bench_rows(bench)
    si = torch.as_tensor(rows, dtype=torch.long)
    resid = {l: v[si].to(device).float() for l, v in bench.resid.items()}
    gid = FLT.group_ids
    gdev = gid.to(device)
    nxt_p = OUT / "model_next_2b.json"
    nxt = json.loads(nxt_p.read_text()) if nxt_p.exists() else {}
    res = dict(batch=name, model=MODEL, filter_full="f4", layers=LAYERS,
               items=[dict(name=it["name"], task=it["task"], split=it["split"], prompt=it["prompt"],
                           accepted=it["accepted"], model_next=nxt.get(it["name"], {}).get("top5")) for it in ITEMS],
               lenses=[])
    saved = dict(os.environ)
    for spec in lens_list:
        os.environ.update(spec.get("env", {}))
        try:
            p = R / spec["cand"]
            ms = importlib.util.spec_from_file_location(f"cand_{p.stem}_{len(res['lenses'])}", p)
            mod = importlib.util.module_from_spec(ms); ms.loader.exec_module(mod)
            lens = mod.build(ctx)
            per = [dict(layers={}) for _ in rows]
            for L in LAYERS:
                v = lens.transport(resid[L].clone(), L, {l: x.clone() for l, x in resid.items()}).detach().float()
                lf = unembed_logits(ctx.model, v, bench.excluded_ids)  # f4 mask (bench excluded ids set by FL.apply)
                lu = unembed_logits(ctx.model, v, None)
                rk = group_candidate_ranks(lf, [bench.candidates[i] for i in rows], gid)
                for k in range(len(rows)):
                    top_f = FL.group_topk(lf[k], gdev, 10)
                    per[k]["layers"][L] = dict(full=[tok.decode([t]) for t in top_f],
                                               none=[tok.decode([t]) for t in lu[k].topk(10).indices.tolist()],
                                               rank_full=min(rk[k].values()), rank_by_answer=rk[k])
            for k in range(len(rows)):
                best = min(LAYERS, key=lambda L: (per[k]["layers"][L]["rank_full"], -L))
                per[k]["best_layer"] = best
            res["lenses"].append(dict(name=spec["name"], cand=spec["cand"], env=spec.get("env", {}), items=per))
            print(f"[reading] {spec['name']} done", flush=True)
        finally:
            os.environ.clear(); os.environ.update(saved)
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f"{name}.json", "w") as f:
        json.dump(res, f, ensure_ascii=False, indent=0)
    write_md(res, name)


def block(ent, best, blind=False):
    """Blind lists carry no rank (it would reveal the lens); the best layer number is shown (it is part of the reading)."""
    rk = (lambda e: "") if blind else (lambda e: f" (rank {e['rank_full']})")
    s = []
    for L in SHOW:
        e = ent["layers"][L]
        s.append(f"  - L{L}{rk(e)}: {', '.join(clean(t) for t in e['full'])}")
    e = ent["layers"][best]
    s.append(f"  - best L{best}{rk(e)}: full: {', '.join(clean(t) for t in e['full'])} "
             f"| no filter: {', '.join(clean(t) for t in e['none'])}")
    return s


def write_md(res, name):
    rng = random.Random(f"x1-reading-{name}")
    letters = "ABCDEFGHJKLMNPQRSTUVWXYZ"
    blind, opened, key = [f"# Reading batch {name} (BLIND)", "",
                          "Per item, each lens is a random code, re-drawn per item (key in the separate _key.json). "
                          f"Lists: top-10 word groups under the full filter at layers {', '.join(map(str, SHOW))}; for the best layer also the "
                          "top-10 raw tokens with no filter. Best layer = the read layer where an accepted answer ranks highest.", ""], \
        [f"# Reading batch {name} (open, lens names shown)", ""], {}
    for k, it in enumerate(res["items"]):
        head = [f"## {k + 1}. {it['task']} / {it['name']} ({it['split']})", "",
                f"Prompt: {clean(it['prompt'])}", "", f"Accepted: {', '.join(it['accepted'])}",
                f"Model's own top-5 next: {', '.join(clean(t) for t in it['model_next']) if it['model_next'] else 'n/a'}", ""]
        blind += head; opened += head
        codes = rng.sample([a + b for a in letters for b in letters], len(res["lenses"]))
        order = list(range(len(res["lenses"])))
        rng.shuffle(order)
        key[it["name"]] = {}
        for j in order:
            ln = res["lenses"][j]
            key[it["name"]][codes[j]] = ln["name"]
            blind += [f"- **{codes[j]}**"] + block(ln["items"][k], ln["items"][k]["best_layer"], blind=True)
        for ln in res["lenses"]:
            opened += [f"- **{ln['name']}**"] + block(ln["items"][k], ln["items"][k]["best_layer"])
        blind.append(""); opened.append("")
    (OUT / f"{name}_blind.md").write_text("\n".join(blind) + "\n")
    (OUT / f"{name}_open.md").write_text("\n".join(opened) + "\n")
    with open(OUT / f"{name}_key.json", "w") as f:
        json.dump(key, f, indent=1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["model-next", "dump", "md"])
    ap.add_argument("name", nargs="?")
    ap.add_argument("lenses", nargs="?")
    ap.add_argument("--device", default="cuda")
    a = ap.parse_args()
    if a.mode == "model-next":
        model_next()
    elif a.mode == "md":  # rebuild markdown from an existing json (e.g. after model-next arrives)
        res = json.loads((OUT / f"{a.name}.json").read_text(), object_hook=lambda d: {int(k) if k.isdigit() else k: v for k, v in d.items()})
        nxt_p = OUT / "model_next_2b.json"
        if nxt_p.exists():
            nxt = json.loads(nxt_p.read_text())
            for it in res["items"]:
                it["model_next"] = nxt.get(it["name"], {}).get("top5")
            with open(OUT / f"{a.name}.json", "w") as f:
                json.dump(res, f, ensure_ascii=False, indent=0)
        write_md(res, a.name)
    else:
        dump(a.name, json.loads(Path(a.lenses).read_text()), a.device)
