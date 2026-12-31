"""quick scores: gen files given -> all/hard, first-10-words, one sample, 16 samples (best of layers 40/48/56)."""
import sys, os, json
sys.argv = [sys.argv[0]] + sys.argv[1:]
import importlib.util as u
src = open("scripts/o9/score.py").read(); i = src.index("def items(c)"); j = src.index("\n\n\n", i); ns = {}
exec(compile(src[:j], "score", "exec"), ns)
import numpy as np
for f in sys.argv[1:]:
    c = ns["load"](f); r = ns["items"](c); b = np.array(r["best"]) * 100; h = [ns["keys"].index(k) for k in ns["SUB"]["primary"]]
    print(os.path.basename(f)[4:-6].ljust(16), "M1 all %.1f hard %.1f | one %.1f | 16 %.1f" % (b[:, 3].mean(), b[h, 3].mean(), b[:, 0].mean(), b[:, 2].mean()), "n", len(b), flush=True)
