"""o8: token lenses on the 27B J-lens benchmark, held-out items (pod, /root/jpp_lens/.venv, lite model = final norm + LM head).

  gate : released J++ (ctx.JPP of auto/evaluate27.py = artifacts/baselines/jpp27b_released.pt), all 7 read layers, f1,
         pass@10 / pass@1 with evaluate27's pass_at_k; must equal the registered run auto/runs/jpp_27b_heldout
         (summary pass10 .58897, pass1 .35070) and its readout_filtered.csv row by row.
  rows : jpp, A, jpp+A at the o8 layers, f4 (full filter, group ranks) -> best-group rank of every (item, concept, layer)
  top50: per (item, layer, lens) the top-50 f4 groups (best member token id + its text)
Lenses: jpp = unit(J++ h); A = unit(m(h)), m = .hf27/w27/maps/a1.pt ((h - mx) W*scale + my; the 27B "unstated word"
trained map); jpp+A = unit(J++ h) + 1 * unit(m(h)) (equal weight, as runs/t6/SPEC.md). unit = x / RMS(x).
-> .hf27/o8/toklens_bench.json, runs/o8/gate.md"""
import csv, importlib.util, json, sys
from collections import defaultdict
from pathlib import Path
import torch

R = Path("/workspace/o-lens-improvement")
sys.path.insert(0, str(R / "src")); sys.path.insert(0, str(R / "scripts/perf1"))
torch.set_grad_enabled(False)
LAYERS = [int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else "40,48,56").split(",")]
ALL7 = [8, 16, 24, 32, 40, 48, 56]
MODEL = "Qwen/Qwen3.6-27B"
dev = "cuda"


def unit(x):
    return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)


def main():
    from olens.readout import Bench, readout_rows
    from lite_model import get_lite_model
    from workspace_lens.utils import load_lens_file
    spec = importlib.util.spec_from_file_location("ev27", R / "auto/evaluate27.py"); ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    fs = importlib.util.spec_from_file_location("w1_filters", R / "auto/filters.py"); fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm)
    bench = Bench.load(R / "artifacts/bench/qwen3.6-27b.pt")
    idx = bench.index("held-out")
    model = get_lite_model(MODEL)
    JPP = {int(l): v.to(dev).float() for l, v in load_lens_file(str(R / "artifacts/baselines/jpp27b_released.pt"), hf_model_name=MODEL).jacobians_L_dict_FN.items()}
    resid = {l: bench.resid[l][torch.as_tensor(idx)].to(dev).float() for l in ALL7}
    # ---- gate (f1, untouched bench)
    rows = []
    for l in ALL7:
        rows += readout_rows("gate", l, bench, resid[l] @ JPP[l].T, model, filtered=True, items=idx, chunk_size=1)
    p10, pt = ev.pass_at_k(rows, 10); p1, _ = ev.pass_at_k(rows, 1)
    reg = json.load(open(R / "auto/runs/jpp_27b_heldout/summary.json"))
    regrows = {(r["eval"], r["item"], r["intermediate"], int(r["layer"])): int(r["rank"]) for r in csv.DictReader(open(R / "auto/runs/jpp_27b_heldout/readout_filtered.csv"))}
    mine = {(r["eval"], r["item"], r["intermediate"], int(r["layer"])): int(r["rank"]) for r in rows}
    same = sum(mine[k] == regrows.get(k) for k in mine)
    gate = (f"# o8 gate: released 27B J++, held-out (327 items), 7 layers, f1\n\n| | pass@10 | pass@1 |\n|---|---|---|\n"
            f"| registered auto/runs/jpp_27b_heldout | {reg['pass10']:.5f} | {reg['pass1']:.5f} |\n| o8_toklens.py | {p10:.5f} | {p1:.5f} |\n\n"
            f"Rows: {len(mine)} here vs {len(regrows)} registered; identical rank in {same}.\n"
            f"GATE {'PASS' if abs(p10 - reg['pass10']) < 1e-9 and abs(p1 - reg['pass1']) < 1e-9 and same == len(mine) == len(regrows) else 'FAIL'}\n")
    print(gate, flush=True)
    (R / "runs/o8/gate.md").write_text(gate)
    # ---- f4 rows + top-50 at the o8 layers
    FL = fm.Filters(model.tokenizer, model._lm_head.weight.shape[0], [bench]); F4 = FL.apply("f4")
    m = torch.load(R / ".hf27/w27/maps/a1.pt", map_location="cpu")
    maps = {int(l): (v["mx"].to(dev).float(), v["W"].to(dev).float() * v["scale"], v["my"].to(dev).float()) for l, v in m.items() if l != "_meta"}
    A = lambda h, l: unit((h - maps[l][0]) @ maps[l][1] + maps[l][2])  # noqa: E731
    lenses = {"jpp": lambda h, l: unit(h @ JPP[l].T), "A": A, "jpp+A": lambda h, l: unit(h @ JPP[l].T) + A(h, l)}
    mask = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=dev); mask[F4.excluded_ids.to(dev)] = True
    texts = FL.texts
    out = {"layers": LAYERS, "items": [[bench.eval_slugs[i], bench.item_names[i]] for i in idx], "ranks": {}, "top50": {}}
    for name, f in lenses.items():
        for l in LAYERS:
            v = f(resid[l], l)
            for r in readout_rows(name, l, bench, v, model, filtered=True, items=idx, chunk_size=1, group_ids=F4.group_ids):
                out["ranks"][f"{name}|{r['eval']}|{r['item']}|{r['intermediate']}|{l}"] = int(r["rank"])
            for j, i in enumerate(idx):
                lg = model.unembed(v[j:j + 1])[0].float(); lg[mask] = float("-inf")
                top = fm.group_topk(lg, F4.group_ids, 50)
                out["top50"][f"{name}|{bench.eval_slugs[i]}|{bench.item_names[i]}|{l}"] = [[t, texts[t]] for t in top]
            print(name, l, "done", flush=True)
    (R / ".hf27/o8").mkdir(parents=True, exist_ok=True)
    json.dump(out, open(R / ".hf27/o8/toklens_bench.json", "w"), ensure_ascii=False)
    print("TOKLENS DONE", flush=True)


if __name__ == "__main__":
    main()
