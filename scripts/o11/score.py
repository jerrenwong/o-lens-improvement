"""327 items, untrained elicitations against each other and next words (same measures as scripts/o10/score.py) -> runs/o11/stage3.json"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
src = open("scripts/o9/score.py").read(); i = src.index("def items(c)"); ns = {}; sys.argv = ["x"]
exec(compile(src[:src.index("\n\n\n", i)], "score", "exec"), ns); O = f"{ns['R']}/.hf27"; HARD = [ns["keys"].index(k) for k in ns["SUB"]["primary"]]
F = {k: f"{O}/o11/gen_text_{k}.jsonl" for k in ("l3", "token", "new", "shots", "next")}; F["act"] = f"{O}/o11/gen_act.jsonl"
def one(n): return n, np.array(ns["items"](ns["load"](F[n]))["best"]) * 100
if __name__ == "__main__":
    X = dict(ProcessPoolExecutor(6).map(one, F)); g = np.random.default_rng(0); out = {}
    b = lambda v: [round(float(q), 1) for q in (v.mean(), *np.percentile(v[g.integers(0, len(v), (4000, len(v)))].mean(1), [2.5, 97.5]))]  # noqa: E731
    r = lambda x: dict(M1=b(x[:, 3]), M1_hard=b(x[HARD, 3]), one=b(x[:, 0]), k16=b(x[:, 2]))  # noqa: E731
    for n, x in X.items(): out[n] = r(x); print(n.ljust(8), out[n])
    for p in ("token", "new", "shots", "act"):
        for q in ("l3", "next"): out[f"{p} - {q}"] = r(X[p] - X[q]); print(p, "-", q, out[f"{p} - {q}"])
    json.dump(out, open("runs/o11/stage3.json", "w"), indent=1)
