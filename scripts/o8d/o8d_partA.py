"""o8d PART A (hub): pool size n in {4,8,16,32,48} drawn from the 48 spans (3 seeds x 16) of the step 0 pool (runs/o8/SPEC4.md).
python3 scripts/o8d/o8d_partA.py -> .hf27/o8d/partA.json (item scores), .hf27/o8d/partA_body.md"""
import json, sys
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8d")
import o8d_lib as L
R = L.R
NS, RULES, ND = [4, 8, 16, 32, 48], ["S0", "S1", "S4", "S6"], 50
FR = json.load(open(f"{R}/.hf27/o8b/formranks_bench.json"))["ranks"]
raw = {}
for line in open(f"{R}/.hf27/o8/pool_bench_scored.jsonl"):
    r = json.loads(line)
    if r["layer"] in L.TL: raw.setdefault((r["key"], r["layer"]), {})[r["seed"]] = r
# one fixed draw sequence over items x layers x draws x n (default_rng(0)); drawn up front so workers are deterministic
rng = np.random.default_rng(0)
DRAWS = {}
for k in L.keys:
    for Ly in L.TL:
        for d in range(ND):
            for n in NS:
                DRAWS[(k, Ly, d, n)] = (rng.choice(48, n, replace=False), rng.permutation(n))


def item(k):
    sp = {}
    for Ly in L.TL:
        texts, ars = [], []
        for s in (0, 1, 2):
            texts += raw[(k, Ly)][s]["spans"]; ars += raw[(k, Ly)][s]["scores"]
        sp[Ly] = L.make_spans(k, Ly, texts, ars, FR)
    out = {}
    for n in NS:
        for rule in RULES:
            acc = {(m, ls): 0.0 for m in ("M1", "M2") for ls in ("best", "L56")}
            for d in range(ND):
                vb = {}
                for Ly in L.TL:
                    sub, perm = DRAWS[(k, Ly, d, n)]
                    spans = [sp[Ly][j] for j in sub]
                    o = list(perm) if rule == "S0" else L.order(rule, spans)
                    vb[Ly] = L.measures(k, spans, o)
                for mi, m in enumerate(("M1", "M2")):
                    acc[(m, "best")] += np.any([vb[Ly][mi] for Ly in L.TL], 0).mean() / ND
                    acc[(m, "L56")] += vb[56][mi].mean() / ND
            for (m, ls), v in acc.items(): out[f"{rule}|{n}|{m}|{ls}"] = v
    return k, out


if __name__ == "__main__":
    with Pool(32) as p: res = dict(p.map(item, L.keys))
    json.dump(res, open(f"{R}/.hf27/o8d/partA.json", "w"))
    sc = lambda row: {k: res[k][row] for k in L.keys}  # noqa: E731
    COLS = ["all", "dev", "test", "not guess.", "primary"]
    md = []
    for ls, lab in (("best", "best of 40/48/56"), ("L56", "layer 56")):
        md += [f"\n### A: M1 and M2 k=4 by pool size n, {lab} (mean over 50 random n-subsets of the 48 spans)\n",
               "| rule | n | " + " | ".join(f"M1 {c}" for c in COLS) + " | " + " | ".join(f"M2k4 {c}" for c in ("all", "primary")) + " |",
               "|---|---|" + "---|" * (len(COLS) + 2)]
        for rule in RULES:
            for n in NS:
                md.append(f"| {rule} | {n} | " + " | ".join(f"{L.macro(sc(f'{rule}|{n}|M1|{ls}'), L.SUBS[c]):.1f}" for c in COLS)
                          + " | " + " | ".join(f"{L.macro(sc(f'{rule}|{n}|M2|{ls}'), L.SUBS[c]):.1f}" for c in ("all", "primary")) + " |")
    md += ["\n### A: paired bootstrap, M1, best of 40/48/56 (items within task, 5,000 draws)\n", "| comparison | all | test | primary | primary test |", "|---|---|---|---|---|"]
    for a, b in (("S4|48", "S4|16"), ("S6|48", "S6|16"), ("S4|48", "S1|16"), ("S4|16", "S1|16"), ("S1|48", "S1|16"), ("S0|48", "S0|16")):
        md.append(f"| {a} - {b} | " + " | ".join(L.boot(sc(f"{a}|M1|best"), sc(f"{b}|M1|best"), L.SUBS[c]) for c in ("all", "test", "primary", "primary test")) + " |")
    open(f"{R}/.hf27/o8d/partA_body.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
