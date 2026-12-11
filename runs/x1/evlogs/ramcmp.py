import json, sys
R = "/workspace/o-lens-improvement/auto/runs/"
def rows(n, k): return [",".join(c for i, c in enumerate(l.split(",")) if i != 1) for l in open(f"{R}{n}/readout_{k}.csv").read().splitlines()]
for a, b in [("x1v_old_jpp_f4_heldout", "x1v_new_jpp_f4_heldout"), ("x1v_old_mapasked_f4_heldout", "x1v_new_mapasked_f4_heldout")]:
    try:
        for k in ("filtered", "unfiltered"):
            print(a, k, "identical" if rows(a, k) == rows(b, k) else "DIFFER", len(rows(a, k)))
        A, B = (json.load(open(f"{R}{x}/summary.json")) for x in (a, b))
        print(" summary equal:", all(A[k] == B[k] for k in A if k not in ("total_seconds", "build_seconds", "peak_vram_gb")),
              "total_seconds old/new", round(A["total_seconds"]), round(B["total_seconds"]))
    except FileNotFoundError as e:
        print(a, "missing", e)
