"""WSB round o12e: seed-averaged contrast, paired bootstrap over the 50 questions (and the same with the two o12c lenses)."""
import contextlib, io, json, shutil, sys
import numpy as np
T = {}
for r in ("o12c", "o12e"):
    sys.argv = ["sj.py", "score", r]; g = {"__name__": "x"}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open("scripts/o9/sj.py").read(), "sj", "exec"), g)
    T[r] = {a: {k: z[0] for k, z in v.items()} for a, v in g["T"]["association_hard"].items()}
shutil.copy("runs/o9/sonnet_judge_o9rounds.json", "runs/o9/sonnet_judge.json")
ids = sorted(T["o12e"]["CTRL"]); v = lambda r, a: np.array([T[r][a][i] for i in ids]) * 100.; rg = np.random.default_rng(0); ix = rg.integers(0, 50, (10000, 50)); out = {}
S = (v("o12e", "o12_RL150_SHOTS_kl0.1") + v("o12e", "o12_RL150_SHOTS_kl0.1_s1")) / 2; N = (v("o12e", "o12_RL150_NEXT_kl0.1") + v("o12e", "o12_RL150_NEXT_kl0.1_s1")) / 2; N5 = v("o12c", "o10_RL150_NEXT")
for n, x in (("SHOTS_kl0.1 mean", S), ("NEXT_kl0.1 mean", N), ("SHOTS_kl0.1 - NEXT_kl0.1", S - N), ("SHOTS_kl0.1 - NEXT (normal pull, other round)", S - N5)):
    out[n] = [round(float(q), 1) for q in (x.mean(), *np.percentile(x[ix].mean(1), [2.5, 97.5]))]; print(n, out[n])
json.dump(out, open("runs/o12/wsb_pooled.json", "w"), indent=1)
R = "/workspace/o-lens-improvement/.hf27/wsb/readouts"
