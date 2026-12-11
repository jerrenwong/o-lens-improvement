"""prox sweep table from runs/t4/fits/t4__next_same__nall__jpp*__none__T1__smoke.json -> runs/t4/prox_sweep.md"""
import glob, json
R = "/workspace/o-lens-improvement/runs/t4"
rows = []
for f in glob.glob(f"{R}/fits/t4__next_same__nall__jpp*__none__T1__smoke.json"):
    d = json.load(open(f)); L = d["layers"]
    lam = d["args"]["prox"]
    m = lambda k: sum(L[l]["fit"][k] for l in L) / len(L)
    rows.append((lam, m("val_full"), m("drift"), m("agree_val"), m("val_top10T1"), sum(L[l]["start"]["val_kl"] for l in L) / len(L)))
rows.sort()
free = rows[0][1]
out = ["# t4 prox sweep (validation rows of the pool only; next_same, form none, T = 1, J++ start, n = all, layers 8/16/24, means)", "",
       "| lambda | val KL | vs free | drift ||W-W0||/||W0|| | agree (top-1 word in top 10) | val KL vs Task-1 top-10 target |", "|---|---|---|---|---|---|"]
for lam, v, dr, ag, t10, s0 in rows:
    out.append(f"| {lam:g} | {v:.4f} | {100 * (v / free - 1):+.1f}% | {dr:.3f} | {ag:.3f} | {t10:.4f} |")
ok = [r[0] for r in rows if r[1] <= 1.02 * free]
out += ["", f"J++ start val KL {rows[0][5]:.4f}. Rule: largest lambda with val KL within 2% of the free fit -> **lambda = {max(ok):g}**"]
open(f"{R}/prox_sweep.md", "w").write("\n".join(out) + "\n"); print("\n".join(out))
