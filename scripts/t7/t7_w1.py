"""T7 W1: where the A-lens wins and loses vs J++ (per-row ranks of existing runs, full filter f4, held-out).
Unit = (task, item, concept); hit@10 = best rank over the 7 layers <= 10 (auto/evaluate.py rule).
Writes runs/t7/w1.md and runs/t7/w1_items.json (24 items for the reading dump: fixed rule = largest rank difference)."""
import json, sys
import pandas as pd
R = "/workspace/o-lens-improvement/"
L = {"A": "x1_9b_map__asked__nall__ce_f4_heldout", "A98": "x1_9b_ref_alens98k_f4_heldout",
     "Jrel": "x1_9b_ref_jpp_f4_heldout", "Jour": "x1_9b_jpp_experts__next_all__n256_f4_heldout"}
K = ["eval", "item", "intermediate"]
df = {k: pd.read_csv(R + f"auto/runs/{v}/readout_filtered.csv") for k, v in L.items()}
best = {k: d.groupby(K)["rank"].min() for k, d in df.items()}
B = pd.DataFrame(best)
assert not B.isna().any().any(), "row sets differ"
out = ["# T7 W1: where the A-lens wins and loses (f4, held-out, top-10; unit = item x concept)", ""]
pairs = [("A", "Jrel"), ("A", "Jour"), ("A98", "Jrel"), ("A", "A98")]
out += ["## Concepts in top 10 for one lens and not the other, per task", "",
        "| pair | task | n | both | only 1st | only 2nd | neither |", "|---|---|---|---|---|---|---|"]
for a, b in pairs:
    for t, g in list(B.groupby(level=0)) + [("all", B)]:
        x, y = g[a] <= 10, g[b] <= 10
        out.append(f"| {a} vs {b} | {t} | {len(g)} | {(x&y).sum()} | {(x&~y).sum()} | {(~x&y).sum()} | {(~x&~y).sum()} |")
out += ["", "## Per read layer: share of concepts in top 10 at that layer (task-pooled; per-task in w1_layers.csv)", "",
        "| lens | " + " | ".join(f"L{l}" for l in [4, 8, 12, 16, 20, 24, 28]) + " | mean #layers in top10 | share with >=4 layers |",
        "|---|" + "---|" * 9]
rows = []
for k, d in df.items():
    d = d.assign(hit=d["rank"] <= 10)
    p = d.groupby("layer")["hit"].mean()
    n = d.groupby(K)["hit"].sum()
    for (t, l), v in d.groupby(["eval", "layer"])["hit"].mean().items():
        rows.append(dict(lens=k, task=t, layer=l, share=v))
    out.append(f"| {k} | " + " | ".join(f"{p[l]:.2f}" for l in [4, 8, 12, 16, 20, 24, 28]) + f" | {n.mean():.2f} | {(n>=4).mean():.2f} |")
pd.DataFrame(rows).to_csv(R + "runs/t7/w1_layers.csv", index=False)
out += ["", "## Per task and layer, share in top 10 (A / Jrel)", "", "| task | " + " | ".join(f"L{l}" for l in [4,8,12,16,20,24,28]) + " |", "|---|" + "---|"*7]
P = pd.DataFrame(rows).set_index(["lens", "task", "layer"])["share"]
for t in sorted(B.index.get_level_values(0).unique()):
    out.append(f"| {t} | " + " | ".join(f"{P[('A',t,l)]:.2f} / {P[('Jrel',t,l)]:.2f}" for l in [4,8,12,16,20,24,28]) + " |")
# item selection: per item, log best rank difference A vs released J++ over concepts (min rank per lens per item)
import numpy as np
it = B.groupby(level=[0, 1]).min()
it["d"] = np.log(it["Jrel"]) - np.log(it["A"])  # >0: A better
gain = it[(it["A"] <= 10) & (it["Jrel"] > 10)].sort_values(["d"], ascending=False).head(12)
lost = it[(it["Jrel"] <= 10) & (it["A"] > 10)].sort_values(["d"]).head(12)
sel = [dict(task=t, name=n, kind=kd, rankA=int(r.A), rankJ=int(r.Jrel)) for kd, g in [("gained", gain), ("lost", lost)] for (t, n), r in g.iterrows()]
json.dump(sel, open(R + "runs/t7/w1_items.json", "w"), indent=1)
out += ["", "## Reading-dump items (rule: item-level best rank; gained = A top10 & Jrel not, largest log-rank gap; lost = reverse)", "",
        "| kind | task | item | rank A | rank Jrel |", "|---|---|---|---|---|"]
out += [f"| {s['kind']} | {s['task']} | {s['name']} | {s['rankA']} | {s['rankJ']} |" for s in sel]
open(R + "runs/t7/w1.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
