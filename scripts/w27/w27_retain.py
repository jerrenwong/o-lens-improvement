"""share of J++'s top-10 tokens (per cell, 5 layers) kept in each arm's top-10, per family; and share of the arm's
top-10 tokens that occur at EVERY position of the item at that layer (a 'theme' token).  python3 w27_retain.py arm ..."""
import json, sys
from collections import defaultdict
R = "/workspace/o-lens-improvement/.hf27/wsb/readouts"
LAY = {24, 32, 40, 48, 56}
FAMS = ["arithmetic_intermediates", "association_hard", "introspection", "model_multihop", "model_specific_directed_modulation",
        "moral_rationale", "multi_concept_directed_modulation", "nyt_connections", "poetry", "wrong_intermediate"]
def load(a, f):
    d = {}
    for l in open(f"{R}/{a}/{f}.jsonl"):
        r = json.loads(l)
        if r["layer"] in LAY:
            d[(r["id"], r["layer"], r["pos"])] = [t.strip().lower() for t in r["tokens"]]
    return d
arms = sys.argv[1:]
print("| family | " + " | ".join(f"{a} keep / theme" for a in arms) + " |\n|---|" + "---|" * len(arms))
tot = defaultdict(list)
for f in FAMS:
    J = load("jpp", f)
    cells = []
    for a in arms:
        A = load(a, f)
        keep = sum(len(set(J[k]) & set(v)) for k, v in A.items()) / (10 * len(A))
        g = defaultdict(list)
        for (i, l, p), v in A.items():
            g[(i, l)].append(set(v))
        th = []
        for s in g.values():
            if len(s) > 2:
                inter = set.intersection(*s)
                th.append(len(inter) / 10)
        theme = sum(th) / max(1, len(th))
        tot[a].append((keep, theme))
        cells.append(f"{keep:.2f} / {theme:.2f}")
    print(f"| {f} | " + " | ".join(cells) + " |")
print("| mean | " + " | ".join(f"{sum(x for x, _ in tot[a]) / len(tot[a]):.2f} / {sum(y for _, y in tot[a]) / len(tot[a]):.2f}" for a in arms) + " |")
