"""A-lens side, per fit-time form: unfiltered benchmark top-1 / top-10 per layer (held-out pooled) and the junk / repeat share of the
unfiltered top 10 on pool validation rows (fit log), at the best layer (by unfiltered top-10) and at layer 24 -> runs/t4/table_ii_layers.md"""
import json, os, sys
R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/x1")
import x1_table as X  # noqa
rows = [(f, f"t4_9b_t4__asked__nall__ridge__{f}__T1", f"{R}/runs/t4/fits/t4__asked__nall__ridge__{f}__T1.json") for f in ("none", "tokens", "words", "top10")]
rows += [("Task 1 recipe (top-10 CE)", "x1_9b_map__asked__nall__ce", None), ("Task 1 ridge", "x1_9b_map__asked__nall__ridge", None)]
rows += [(f"J-side next_same J++ prox {f}", f"t4_9b_t4__next_same__nall__jppprox100__{f}__T1", f"{R}/runs/t4/fits/t4__next_same__nall__jppprox100__{f}__T1.json") for f in ("none", "tokens", "words", "top10")]
rows += [("released J++", "x1_9b_ref_jpp", None)]
L = ["| lens | best layer (unf. top-10) | unf. top-1 / top-10 at best | junk / repeat share of unf. top 10 at best (val rows) | unf. top-1 / top-10 at L24 | junk / repeat at L24 |", "|---|---|---|---|---|---|"]
for name, stem, fj in rows:
    if not X.have(stem, "f4"):
        L.append(f"| {name} | not scored | | | | |"); continue
    a1 = X.scores(stem, "f4", "unfiltered", 1)["per_layer"]; a10 = X.scores(stem, "f4", "unfiltered", 10)["per_layer"]
    b = max(a10, key=a10.get)
    jr = lambda l: "n/a"
    if fj and os.path.exists(fj):
        lay = json.load(open(fj))["layers"]
        jr = lambda l: f"{100 * lay[str(l)]['fit']['junk_top10']:.0f}% / {100 * lay[str(l)]['fit']['repeat_top10']:.0f}%"
    L.append(f"| {name} | L{b} | {100 * a1[b]:.1f} / {100 * a10[b]:.1f} | {jr(b)} | {100 * a1[24]:.1f} / {100 * a10[24]:.1f} | {jr(24)} |")
open(f"{R}/runs/t4/table_ii_layers.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
