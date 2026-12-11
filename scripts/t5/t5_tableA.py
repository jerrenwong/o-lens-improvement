"""t5 set A tables (hub: env -u PYTHONPATH python3 scripts/t5/t5_tableA.py [--controls]).
Uses scripts/x1/x1_table.py (table, paired bootstrap diff). Adds: alpha-0 checks against the x1 reference runs,
per-task top-10 deltas, and (item, concept) pairs gained / lost at top-10 (best over layers, full filter).
Writes runs/t5/setA_table.md, runs/t5/setA_diff.md, runs/t5/setA_lists.md, runs/t5/setA.json."""
import json
import sys

import numpy as np

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/x1")
import x1_table as X  # noqa: E402

CTRL = sys.argv[1:] == ["--controls"]
RAW = {1: "t5_9b_a1_al0_none", 2: "t5_9b_a2_al0_none", 3: "t5_9b_a3_al0_none", 4: "t5_9b_a3_al0_none"}
NAME = {1: "J++", 2: "A-lens", 3: "J++ + A (A centred)", 4: "J++ + A (both centred)"}
ctrls = ["none"] + (["other", "dsmean", "random"] if CTRL else [])
rows = [(f"{NAME[a]} raw", RAW[a]) for a in (1, 2, 3)]
for c in ctrls:
    for al in ("1", "0.5"):
        for a in (1, 2, 3, 4):
            rows.append((f"{NAME[a]} a={al} {c}", f"t5_9b_a{a}_al{al}_{c}"))
rows = [r for r in rows if X.have(r[1], "f4")]
md = []
# alpha-0 checks: identical ranks to the raw reference runs
for mine, ref in (("t5_9b_a1_al0_none", "x1_9b_ref_jpp"), ("t5_9b_a2_al0_none", "x1_9b_ref_alens98k")):
    a, b = X.rows(mine, "f4", "filtered"), X.rows(ref, "f4", "filtered")
    k = ["eval", "item", "intermediate", "layer"]
    m = a.merge(b, on=k, suffixes=("", "_r"))
    md.append(f"- check alpha 0: `{mine}` vs `{ref}`: {len(m)} of {len(a)} rows matched, ranks equal on "
              f"{int((m['rank'] == m['rank_r']).sum())}, max |diff| {int((m['rank'] - m['rank_r']).abs().max())}")
txt = X.table(rows, "")
open(f"{R}/runs/t5/setA_table.md", "w").write("# t5 set A: held-out (156 dev + 153 test), full filter\n\n" + "\n".join(md) + "\n\n" + txt)
pairs = [(nm, f"{NAME[min(3, int(st.split('_a')[1][0]))]} raw") for nm, st in rows if "raw" not in nm]
dtxt = X.diff(rows, pairs, False, "")
open(f"{R}/runs/t5/setA_diff.md", "w").write("# t5 set A: centred - raw, paired bootstrap (x1_table diff)\n\n" + dtxt)

# per-task deltas and gained / lost lists
def best(stem):
    df = X.rows(stem, "f4", "filtered")
    return df.groupby(["eval", "item", "intermediate"])["rank"].min()


L = ["# t5 set A: (item, concept) pairs gained / lost at top-10 (full filter, best over layers)\n",
     "| config | " + " | ".join(f"{t} d top-10 | {t} gained/lost" for t in X.TASKS) + " | all gained / lost |",
     "|---|" + "---|---|" * len(X.TASKS) + "---|"]
out, lists = {}, []
for nm, st in rows:
    if "raw" in nm:
        continue
    a = int(st.split("_a")[1][0])
    r0, r1 = best(RAW[a]), best(st)
    r1 = r1.reindex(r0.index)
    g = r0.index[(r0 > 10) & (r1 <= 10)]
    lo = r0.index[(r0 <= 10) & (r1 > 10)]
    s0, s1 = X.scores(RAW[a], "f4", "filtered", 10), X.scores(st, "f4", "filtered", 10)
    cells = []
    for t in X.TASKS:
        cells.append(f"{100 * (s1['per_task'][t] - s0['per_task'][t]):+.1f} | {sum(x[0] == t for x in g)}/{sum(x[0] == t for x in lo)}")
    L.append(f"| {nm} | " + " | ".join(cells) + f" | {len(g)} / {len(lo)} |")
    out[st] = dict(gained=[list(x) for x in g], lost=[list(x) for x in lo], d_task={t: s1["per_task"][t] - s0["per_task"][t] for t in X.TASKS})
    if st.endswith("_none"):
        lists.append(f"\n## {nm}\n")
        for t in X.TASKS:
            lists.append(f"- **{t}** gained: " + ", ".join(f"{i}:{c}" for e, i, c in g if e == t)
                         + f"\n  - lost: " + ", ".join(f"{i}:{c}" for e, i, c in lo if e == t))
open(f"{R}/runs/t5/setA_lists.md", "w").write("\n".join(L + lists) + "\n")
json.dump(out, open(f"{R}/runs/t5/setA.json", "w"), indent=0)
print("\n".join(md)); print("\n".join(L))
