"""o8hb (hub, stdlib): the reading material of runs/o8v2/SPEC.md -> runs/o8v2/reading.md"""
import json, random, sys
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8hb")
import hb_tables as T
R = T.R; d = f"{R}/.hf27/o8v2"
pr = [p for p in json.load(open(f"{R}/probes/twohop_pairs_v2_27b.json")) if p["strict"]]
D = T.load(pr, f"{d}/base.json", f"{d}/pool_scored.jsonl", f"{d}/text.jsonl"); B = D["B"]
units = sorted((p["id"], s) for p in pr for s in "AB"); P = {p["id"]: p for p in pr}
q = lambda s: " ".join(s.split())[:260].replace("|", "/")  # noqa: E731
md = ["# 10 strict v2 prompts (random.Random(0)); layer 56; spans cut to 260 characters\n"]
for pid, s in random.Random(0).sample(units, 10):
    p = P[pid]; o = T.OTH[s]
    md += [f"\n## {pid} {s}: {p[s]['twohop']} ...\n", f"needed **{p[s]['bridge']}** (answer {p[s]['answer']}), associated **{p[o]['bridge']}** ({p[o]['answer']})\n"]
    for pos in ("desc", "last"):
        k = f"{pid}|twohop{s}|{pos}"
        n = [T.mean([D["cnt"][(k, t, 56, 0)] / 16]) for t in (s, o)]; x = [D["txt"][(k, t, 0)] / 16 for t in (s, o)]
        md += [f"\n{T.POSN[pos]}:", f"- O-lens top span: {q(D['spans'][(k, 56, 0)][0])}  (of 16 spans, needed / associated named: {n[0]:.2f} / {n[1]:.2f})",
               f"- text-only span 0: {q(D['tspans'][(k, 0)][0])}  ({x[0]:.2f} / {x[1]:.2f})"]
        md += [f"- {nm} top-10: " + ", ".join(repr(t.strip()) for t in B["top10"][f"{a}|{k}|56"]) for a, nm in T.J]
open(f"{R}/runs/o8v2/reading.md", "w").write("\n".join(md) + "\n"); print("\n".join(md))
