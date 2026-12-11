"""T7 score tables from auto/runs (f4 held-out): pass@10 / pass@1 (best over layers) and per-task pass@10; W4(a) layer-L shares.
-> runs/t7/scores.md"""
import json, os
import pandas as pd
R = "/workspace/o-lens-improvement/"
def run(stem):
    p = R + f"auto/runs/{stem}_f4_heldout/"
    return (json.load(open(p + "summary.json")), pd.read_csv(p + "readout_filtered.csv")) if os.path.exists(p + "summary.json") else (None, None)
K = ["eval", "item", "intermediate"]
def layer_share(df, L, k):
    d = df[df.layer == L]; h = (d.groupby(K)["rank"].min() <= k).groupby(level=[0, 1]).mean()
    return h.groupby(level=0).mean().mean()  # item mean within task, unweighted task mean (as pass_at_k)
TASKS = ["association", "multihop", "multilingual", "poetry", "typo"]
out = ["# T7 scores (f4, held-out; pass@10 / pass@1 = best over the 7 layers)", ""]
groups = {
 "W2 prior or input": [("A const on", "x1_9b_map__asked__nall__ce"), ("A const off", "x1_9b_map__asked__nall__ce__noconst"),
     ("A constant only", "t7_9b_asked_const"), ("A shuffled answers", "t7_9b_asked_shuf"), ("J++ released", "x1_9b_ref_jpp"),
     ("J++ released + A constant", "t7_9b_t7_jpp_plus_aconst"), ("logit lens", "x1_9b_ref_logit")],
 "W3 asking needed?": [("A (asked)", "x1_9b_map__asked__nall__ce"), ("A no const", "x1_9b_map__asked__nall__ce__noconst"),
     ("continuation words", "t7_9b_map__contwords__nall__ce"), ("continuation words no const", "t7_9b_map__contwords__nall__ce__noconst"),
     ("passage words", "t7_9b_map__prefwords__nall__ce"), ("passage words no const", "t7_9b_map__prefwords__nall__ce__noconst"),
     ("Next word: map", "x1_9b_map__asked_nextword__nall__ce"), ("tuned lens next_same", "x1_9b_map__next_same__nall__ce")],
 "W4(c) input subspace": [("A", "x1_9b_map__asked__nall__ce"), ("A, input in J++ top-256", "t7_9b_t7_proj_a_inJ_k256"),
     ("A, input in J++ top-1024", "t7_9b_t7_proj_a_inJ_k1024"), ("J++", "x1_9b_ref_jpp"),
     ("J++, input in A top-256", "t7_9b_t7_proj_jpp_inA_k256"), ("J++, input in A top-1024", "t7_9b_t7_proj_jpp_inA_k1024")],
}
for g, rows in groups.items():
    out += [f"## {g}", "", "| lens | run | top-10 | top-1 | " + " | ".join(TASKS) + " |", "|---|---|---|---|" + "---|" * 5]
    for name, st in rows:
        s, _ = run(st)
        if s is None: out.append(f"| {name} | {st} | missing | | " + " | " * 4 + " |"); continue
        out.append(f"| {name} | {st} | {100*s['pass10']:.1f} | {100*s['pass1']:.1f} | " + " | ".join(f"{100*s['per_task_pass10'][t]:.1f}" for t in TASKS) + " |")
    out.append("")
out += ["## W4(a) layer transfer: top-10 / top-1 at read layer L only (task-mean of item shares)", "",
        "| lens | L <- map of L' | native L | transferred | native L' map at its own layer |", "|---|---|---|---|---|"]
for nm, base in [("a", "x1_9b_map__asked__nall__ce"), ("jpp", "x1_9b_ref_jpp")]:
    _, nat = run(base)
    for L, Lp in [(24, 20), (24, 28), (20, 24), (12, 24)]:
        _, tr = run(f"t7_9b_t7_xfer_{nm}_L{L}from{Lp}")
        f = lambda d, l: f"{100*layer_share(d, l, 10):.1f} / {100*layer_share(d, l, 1):.1f}" if d is not None else "missing"
        out.append(f"| {nm} | {L} <- {Lp} | {f(nat, L)} | {f(tr, L)} | {f(nat, Lp)} |")
open(R + "runs/t7/scores.md", "w").write("\n".join(out) + "\n"); print("\n".join(out))
