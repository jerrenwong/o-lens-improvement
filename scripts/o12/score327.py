"""327 items, all o10 lenses: means + paired bootstrap over items (best of layers 40/48/56) -> runs/o12/results.json"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
src = open("scripts/o9/score.py").read(); i = src.index("def items(c)"); ns = {}; sys.argv = ["x"]
exec(compile(src[:src.index("\n\n\n", i)], "score", "exec"), ns); O = f"{ns['R']}/.hf27"; HARD = [ns["keys"].index(k) for k in ns["SUB"]["primary"]]
F = {n: p for n in ('INV_NEXT','INV_ASKL','INV_SHOTS','RL150_NEXT','RL150_ASKL','RL150_ASKS','REL150','RL150_SHOTS','RL150_SHOTS_kl0.1','RL150_SHOTS_kl0.1_s1','RL150_NEXT_kl0.1','RL150_NEXT_kl0.1_s1','RL150_ASKL_kl0.1','INV_SHOTS_SCR','INV_NEXT_SCR','RL150_SHOTS_SCR','RL150_NEXT_SCR') if os.path.exists(p := f'{O}/o10/gen_{n}.jsonl') and sum(1 for _ in open(p)) == 2943}
def one(n): return n, np.array(ns["items"](ns["load"](F[n]))["best"]) * 100
if __name__ == "__main__":
    X = dict(ProcessPoolExecutor(8).map(one, F)); g = np.random.default_rng(0); out = {}
    b = lambda v: [round(float(q), 1) for q in (v.mean(), *np.percentile(v[g.integers(0, len(v), (4000, len(v)))].mean(1), [2.5, 97.5]))]  # noqa: E731
    for n, x in X.items(): out[n] = dict(M1=b(x[:, 3]), M1_hard=b(x[HARD, 3]), one=b(x[:, 0]), k16=b(x[:, 2])); print(n.ljust(18), out[n])
    for k in ('SHOTS', 'NEXT'):
        if f'RL150_{k}_kl0.1_s1' in X: X[f'{k}_kl0.1_2seeds'] = (X[f'RL150_{k}_kl0.1'] + X[f'RL150_{k}_kl0.1_s1']) / 2
    for p, q in (('SHOTS_kl0.1_2seeds','NEXT_kl0.1_2seeds'),('RL150_SHOTS_kl0.1','RL150_NEXT_kl0.1'),('RL150_SHOTS_kl0.1_s1','RL150_NEXT_kl0.1_s1'),('NEXT_kl0.1_2seeds','RL150_NEXT'),('INV_SHOTS','INV_ASKL'),('INV_SHOTS','INV_NEXT'),('RL150_SHOTS','RL150_NEXT'),('RL150_SHOTS','RL150_ASKL'),('RL150_SHOTS_kl0.1','RL150_NEXT'),('INV_SHOTS_SCR','INV_NEXT_SCR'),('RL150_SHOTS_SCR','RL150_NEXT_SCR')):
        if p in X and q in X: d = X[p] - X[q]; out[f"{p} - {q}"] = dict(M1=b(d[:, 3]), M1_hard=b(d[HARD, 3]), one=b(d[:, 0]), k16=b(d[:, 2])); print(p, "-", q, out[f"{p} - {q}"])
    json.dump(out, open("runs/o12/results.json", "w"), indent=1)
