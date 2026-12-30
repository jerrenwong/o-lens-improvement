"""o9: results page with a prompt browser. -> runs/o9/browser/{index.html,<task>.json}. Data: seed 0, layers 40/48/56, first 8 samples (cut at 170 chars)."""
import json, os, sys
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
from o8_name import names  # noqa: E402
R = "/workspace/o-lens-improvement"; D = f"{R}/.hf27/o9"; O = "runs/o9/browser"; os.makedirs(O, exist_ok=True)
b = json.load(open(f"{R}/.hf27/o8/base_bench.json")); G = b["groups"]; gs = json.load(open(f"{R}/runs/o8/step0_bench.json"))["guessable"]
res = json.load(open("runs/o9/results.json"))["bench"]
L = [("QUOTED", "Asked, passage quoted", f"{D}/gen_QUOTED_s0.jsonl", "ours"), ("ASKED", "Asked at the cut", f"{D}/gen_ASKED_s0.jsonl", "ours"),
     ("released (stored)", "Released O-lens", f"{R}/.hf27/o8/pool_bench_scored.jsonl", ""), ("P3", "Released, bullets version", f"{D}/gen_P3.jsonl", ""),
     ("inverter", "Starting point", f"{D}/gen_inverter.jsonl", ""), ("NEXT", "Next words", f"{D}/gen_NEXT_s0.jsonl", ""), ("NEXTLEN", "Next words, same length", f"{D}/gen_NEXTLEN_s0.jsonl", ""),
     ("SHUFFLED", "Answers shuffled (control)", f"{D}/gen_SHUFFLED_s0.jsonl", ""), ("ASKTEXT", "The model itself, asked with the full text", f"{D}/gen_ASKTEXT.jsonl", "")]
L = [x for x in L if x[0] in res]
I = {k: dict(k=k, t=k.split("|")[0], p=b["items"][k]["prompt"], c=list(G[k]), g=bool(gs[k]), r={}) for k in sorted(G)}
for a, _, fn, _ in L:
    for l in open(fn):
        r = json.loads(l)
        if r["seed"] == 0 and r["layer"] in (0, 40, 48, 56) and r["key"] in I:
            S = [" ".join(s.split()) for s in r["spans"]]
            I[r["key"]]["r"].setdefault(a, {})[r["layer"]] = dict(n=sum(any(names(s, f) for f in G[r["key"]].values()) for s in r["spans"]),
                s=[[s[:170] + ("…" if len(s) > 170 else ""), int(any(names(s, f) for f in G[r["key"]].values()))] for s in S[:8]])
T = {}
for v in I.values():
    T.setdefault(v["t"], []).append(v)
for t, v in T.items():
    open(f"{O}/{t}.json", "w").write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in v) + "\n]")
f = lambda x: f"{x:.1f}"  # noqa: E731
q = lambda a, s, j: res[a]["best"][s][j]  # noqa: E731
rows = "".join(f'<tr class="{c}"><td class=name><b>{n}</b></td><td><i style="width:{q(a,"all",3)*1.3:.0f}px"></i>{f(q(a,"all",3))}</td><td>{f(q(a,"primary",3))}</td><td>{f(q(a,"all",0))}</td><td>{f(q(a,"all",2))}</td></tr>' for a, n, _, c in L)
html = open("scripts/o9/browser_template.html").read().replace("@@ROWS@@", rows).replace("@@LENSES@@", json.dumps([[a, n, c] for a, n, _, c in L])).replace("@@COUNTS@@", json.dumps({t: len(v) for t, v in T.items()}))
html = html.replace("@@Q@@", f(q("QUOTED", "all", 3))).replace("@@R@@", f(q("released (stored)", "all", 3))).replace("@@R1@@", f(q("released (stored)", "all", 0))).replace("@@Q1@@", f(q("QUOTED", "all", 0)))
open(f"{O}/index.html", "w").write(html); print({t: os.path.getsize(f"{O}/{t}.json") // 1000 for t in T}, len(html), [x[0] for x in L])
