"""hub: python3 s27_analyze3.py -> tables of part 3. Bootstrap = st2_analyze.boot."""
import json
R = "/workspace/o-lens-improvement"; src = open(f"{R}/scripts/st2/st2_analyze.py").read(); exec("import random\n" + src[src.index("def boot"):src.index("def cell")])
D = json.load(open(f"{R}/.hf27/st2_27b/ablate3.json")); M, res, CH = D["rows"], D["res"], D["chk"]; n = len(M); cl = [m["subject"] for m in M]; A = ["OWN", "MATCHED-WORD", "MATCHED-RANDOM", "OTHER"]
f = lambda v, s="": "{:{s}.3f} [{:{s}.3f}, {:{s}.3f}]".format(*boot(v, cl), s=s)  # noqa: E731
col = lambda a, k: [float(x.get(k, 0)) for x in res[a]]; sub = lambda a, b: [x - y for x, y in zip(a, b)]  # noqa: E731
print("prompts", n, "letter", sum(m["letter"] for m in M), "subjects", len(set(cl)))
print("\n### KEEP\n\n| arm | KEEP (n 500) | pair's other answer | change of log p, own letter |\n|---|---|---|---|")
for a in ["NONE"] + A: print(f"| {'not ablated' if a == 'NONE' else a} | {f(col(a, 'keep'))} | {sum(col(a, 'flip')) / n:.3f} | {f(col(a, 'dlp')) if a != 'NONE' else 0} |")
print("\n### Contrasts\n\n| contrast | KEEP | change of log p, own letter |\n|---|---|---|")
for a in A[1:]: print(f"| {a} - OWN | {f(sub(col(a, 'keep'), col('OWN', 'keep')), '+')} | {f(sub(col(a, 'dlp'), col('OWN', 'dlp')), '+')} |")
print("\n### Removed\n\n| arm | layer 32 | 40 | 48 | 56 | sum | generated tokens, sum | length subtracted / length of the OWN component, min-max | overshoot, share of prompt tokens |\n|" + "---|" * 9)
for a in A:
    r = [100 * sum(x["rem"][j] for x in res[a]) / n for j in range(4)]; c = [CH[a][str(l)] for l in D["layers"]]; mt = "MATCHED" in a
    print(f"| {a} | " + " | ".join(f"{x:.3f}" for x in r) + f" | {sum(r):.3f} | {sum(100 * v[4] / v[5] for v in c):.3f} | " + (f"{min(v[0] for v in c):.4f}-{max(v[1] for v in c):.4f} | {' / '.join(f'{v[3] / v[2]:.2f}' for v in c)} |" if mt else "- | - |"))
print("\nprompts where MATCHED removes at least the OWN run's sum:", {a: sum(sum(x["rem"]) >= sum(y["rem"]) * 0.999 for x, y in zip(res[a], res["OWN"])) for a in A[1:3]}, "of", n)
print("mean cos with OWN", {k: [round(sum(m["cos"][k][j] for m in M) / n, 3) for j in range(4)] for k in M[0]["cos"]})
