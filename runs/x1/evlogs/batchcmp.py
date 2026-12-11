import json
R = "/workspace/o-lens-improvement/auto/runs/"
def rows(n, k): return [",".join(c for i, c in enumerate(l.split(",")) if i != 1) for l in open(f"{R}{n}/readout_{k}.csv").read().splitlines()]
pairs = []
for f in ("f4", "f1"):
    pairs += [(f"x1b_ref__released_jpp_{f}_heldout", f"x1_9b_ref_jpp_{f}_heldout"),
              (f"x1b_map__asked__nall__ce_{f}_heldout", f"x1_9b_map__asked__nall__ce_{f}_heldout"),
              (f"x1b_map__asked__nall__ce__noconst_{f}_heldout", f"x1_9b_map__asked__nall__ce__noconst_{f}_heldout"),
              (f"x1b_jpp_experts__next_all__n256_{f}_heldout", f"x1_9b_jpp_experts__next_all__n256_{f}_heldout")]
for a, b in pairs:
    try:
        out = []
        for k in ("filtered", "unfiltered"):
            A, B = rows(a, k), rows(b, k)
            nd = sum(x != y for x, y in zip(A, B)) + abs(len(A) - len(B))
            out.append(f"{k} {'identical' if A == B else f'DIFFER {nd} rows'}")
        SA, SB = (json.load(open(f"{R}{x}/summary.json")) for x in (a, b))
        eq = all(SA[k] == SB[k] for k in ("pass10", "pass1", "pass10_unf", "pass1_unf", "per_task_pass10", "n_items"))
        print(a, "|", "; ".join(out), "| summary equal:", eq)
    except FileNotFoundError as e:
        print(a, "missing", e)
