"""Judge-noise study: several independent judgings of byte-identical readouts per arm.
Usage: python3 scripts/wsb/noise.py   (reads runs/wsb/openai_gpt-6-luna/<run>/<family>/results.json)
Per run: macro = unweighted mean of the family fast values over the 10 families (as in compare_5L tables).
Test: exact permutation test of mean(A4 runs) - mean(J++ runs) over run labels (runs are the unit of replication).
Also: per-family mean and SD across runs, and the SD of a single run's macro within each arm."""
import json, os, itertools, statistics as st
ROOT = "runs/wsb/openai_gpt-6-luna"
FAM = "arithmetic_intermediates association_hard introspection model_multihop model_specific_directed_modulation moral_rationale multi_concept_directed_modulation nyt_connections poetry wrong_intermediate".split()
ARMS = {"J++": ["jpp_L5", "jpp_rep_L5", "jpp_rep2_L5", "jpp_rep3_L5", "jpp_rep4_L5"],
        "J++ + centred A-lens": ["jpp_A4_L5", "jpp_A4r2_L5", "jpp_A4r3_L5", "jpp_A4r4_L5"]}
def fam_value(run, f):
    p = os.path.join(ROOT, run, f, "results.json")
    if not os.path.exists(p): return None
    n = json.load(open(p))["numbers"]
    return (n.get("extras") or {}).get("fast_family_value", n.get("value"))
vals = {a: {r: {f: fam_value(r, f) for f in FAM} for r in rs} for a, rs in ARMS.items()}
macro = {a: {r: (sum(v.values()) / len(FAM) if all(x is not None for x in v.values()) else None) for r, v in d.items()} for a, d in vals.items()}
print("| run | macro |\n|---|---|")
for a in ARMS:
    for r in ARMS[a]: print(f"| {a}: {r} | {macro[a][r] if macro[a][r] is None else round(macro[a][r], 4)} |")
ok = {a: [m for m in macro[a].values() if m is not None] for a in ARMS}
(a0, x), (a1, y) = list(ok.items())
d = st.mean(y) - st.mean(x)
print(f"\n{a0}: n={len(x)} mean={st.mean(x):.4f} sd={st.stdev(x) if len(x) > 1 else float('nan'):.4f}")
print(f"{a1}: n={len(y)} mean={st.mean(y):.4f} sd={st.stdev(y) if len(y) > 1 else float('nan'):.4f}")
allv = x + y; cnt = tot = 0
for idx in itertools.combinations(range(len(allv)), len(y)):
    yy = [allv[i] for i in idx]; xx = [allv[i] for i in range(len(allv)) if i not in idx]
    tot += 1; cnt += (st.mean(yy) - st.mean(xx)) >= d - 1e-12
print(f"difference {a1} - {a0} = {d:+.4f}; one-sided exact permutation p = {cnt}/{tot} = {cnt/tot:.3f}")
print("\n| family | " + " | ".join(f"{a} mean (sd)" for a in ARMS) + " |\n|---|" + "---|" * len(ARMS))
for f in FAM:
    cells = []
    for a in ARMS:
        v = [vals[a][r][f] for r in ARMS[a] if vals[a][r][f] is not None]
        cells.append(f"{st.mean(v):.3f} ({st.stdev(v) if len(v) > 1 else 0:.3f})" if v else "-")
    print(f"| {f} | " + " | ".join(cells) + " |")
