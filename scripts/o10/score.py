"""327 items, all o10 lenses: means + paired bootstrap over items (best of layers 40/48/56) -> runs/o10/results.json"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
src = open("scripts/o9/score.py").read(); i = src.index("def items(c)"); ns = {}; sys.argv = ["x"]
exec(compile(src[:src.index("\n\n\n", i)], "score", "exec"), ns); O = f"{ns['R']}/.hf27"; HARD = [ns["keys"].index(k) for k in ns["SUB"]["primary"]]
F = {n: f"{O}/o10/gen_{n}.jsonl" for n in ("INV_NEXT", "INV_ASKL", "INV_ASKS", "RL150_NEXT", "RL150_ASKL", "RL150_ASKS", "RL150_ASKL_kl0.1", "REL150")}; F["RELINV"] = f"{O}/o9/gen_inverter.jsonl"
def one(n): return n, np.array(ns["items"](ns["load"](F[n]))["best"]) * 100
if __name__ == "__main__":
    X = dict(ProcessPoolExecutor(5).map(one, [n for n in F if os.path.exists(F[n])])); g = np.random.default_rng(0); out = {}
    b = lambda v: [round(float(q), 1) for q in (v.mean(), *np.percentile(v[g.integers(0, len(v), (4000, len(v)))].mean(1), [2.5, 97.5]))]  # noqa: E731
    for n, x in X.items(): out[n] = dict(M1=b(x[:, 3]), M1_hard=b(x[HARD, 3]), one=b(x[:, 0]), k16=b(x[:, 2])); print(n.ljust(18), out[n])
    for p, q in (("INV_ASKL", "INV_NEXT"), ("INV_ASKS", "INV_NEXT"), ("RL150_ASKL", "RL150_NEXT"), ("RL150_ASKS", "RL150_NEXT"), ("RL150_ASKL_kl0.1", "RL150_NEXT"), ("RL150_ASKS", "REL150")):
        if p in X: d = X[p] - X[q]; out[f"{p} - {q}"] = dict(M1=b(d[:, 3]), M1_hard=b(d[HARD, 3]), one=b(d[:, 0]), k16=b(d[:, 2])); print(p, "-", q, out[f"{p} - {q}"])
    json.dump(out, open("runs/o10/results.json", "w"), indent=1)
