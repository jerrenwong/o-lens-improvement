"""POST HOC (not in runs/t6v2/SPEC.md): the max-5-pairs-per-bridge cap and the no-bridge-word filter on the PRIMARY v2 set. Pod python, T6_SET=v2 T6_HALF=all."""
import t6v2_analyze as Z
torch, T, P, n = Z.torch, Z.T, Z.P, Z.n
cnt, cap = Z.Counter(), torch.zeros(n, dtype=torch.bool)
for i in sorted(range(n), key=lambda i: P[i]["id"]):
    bs = [P[i][s]["bridge"] for s in "AB"]
    if all(cnt[b] < 5 for b in bs):
        cnt.update(bs); cap[i] = True
out = ["# POST HOC: primary v2 set with at most 5 pairs per bridge, and without bridge words in prompt or answer (P1, any layer)\n",
       "Most used bridges in the primary set: " + ", ".join(f"{b} {c}" for b, c in Z.Counter(p[s]["bridge"] for p in P for s in "AB").most_common(6)) + "\n",
       "| set | pairs | position | lens | needed | associated | difference [95% CI] | n |\n|" + "---|" * 8]
for k, m in (("primary", Z.allp), ("primary, max 5 per bridge", cap), ("primary, no bridge word in prompt or answer", Z.noleak)):
    for pos in ("desc", "last"):
        for a in Z.ARMS:
            out.append(f"| {k} | {int(m.sum())} | {pos} | {a} | {Z.cell(T.contrast(*T.units(a, pos, 1, mask=m)))} |")
open(f"{Z.RUN}/posthoc_cap.md", "w").write("\n".join(out) + "\n")
print("=====\n" + "\n".join(out))
