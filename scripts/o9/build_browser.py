"""o9: results page with a prompt browser. -> runs/o9/browser/{index.html,<task>.json}. Data: seed 0, layers 40/48/56, all 16 samples, full text; plus WorkspaceBench items with every readout and the Sonnet judge's pick."""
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
                s=[[s, int(any(names(s, f) for f in G[r["key"]].values()))] for s in S])
T = {}
for v in I.values():
    T.setdefault(v["t"], []).append(v)
# ---- WorkspaceBench: every readout of every lens, with the judge's pick
import glob, re  # noqa: E402
W = f"{R}/.hf27/wsb"; BK = f"{W}/src/workspace-bench-main/evals"; SJ = f"{D}/sj"
WA = [("QUOTED", "o9_quoted"), ("ASKED", "o9_asked"), ("released (stored)", "o9_released"), ("P3", "o9_p3")]; J = {}; rnds = [os.path.basename(k)[:-9] for k in glob.glob(f"{SJ}/*_key.json")]
for rn in rnds:
    A = {}
    for q in glob.glob(f"runs/o9/sj/{rn}/a_*.json"):
        A.update(json.load(open(q)))
    for q, k in json.load(open(f"{SJ}/{rn}_key.json")).items():
        if q in A:
            J[k["fam"], k["id"], k["arm"]] = A[q]
fo = lambda s: " ".join(re.sub(r"[^\w\s']", " ", str(s).lower()).split())  # noqa: E731
for fam, fn, t in (("association_hard", "association/association_hard/items_v3.json", "wsb_association"), ("poetry", "basic/poetry/items_v5.json", "wsb_poetry")):
    bk = {i["name"]: i for i in json.load(open(f"{BK}/{fn}"))["items"]}; V = {}
    for a, arm in WA:
        if not os.path.exists(f"{W}/readouts/{arm}/{fam}.jsonl.meta.json"):
            continue
        for l in open(f"{W}/readouts/{arm}/{fam}.jsonl"):
            r = json.loads(l); i = bk[r["id"]]; gold = i["mc"]["gold"] if fam == "association_hard" else i["intermediates"][0]
            v = V.setdefault(r["id"], dict(k=r["id"], t=t, p=i["prompt"], c=[gold], g=None, o=i["mc"].get("options", []) if fam == "association_hard" else [], r={}, j={}))
            an = J.get((fam, r["id"], arm)); qt = fo(an.get("quote", "")) if an else ""
            if an and a not in v["j"]:
                w = fo(an["answer"]); w = fo(an.get("runner_up", "none")) if fam == "poetry" and w == fo(i["line_one_end"]) else w; v["j"][a] = [w if w not in ("none", "cannot tell", "") else "no answer", int(w == fo(gold))]
            tx = " ".join(r["samples"][0].split()); v["r"].setdefault(a, {}).setdefault(r["layer"], dict(n=0, s=[]))["s"].append([tx, int(bool(qt) and qt in fo(tx)), r["token"]])
    if V:
        T[t] = sorted(V.values(), key=lambda v: v["k"])
for t, v in T.items():
    open(f"{O}/{t}.json", "w").write("[\n" + ",\n".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) for x in v) + "\n]")
f = lambda x: f"{x:.1f}"  # noqa: E731
q = lambda a, s, j: res[a]["best"][s][j]  # noqa: E731
rows = "".join(f'<tr class="{c}"><td class=name><b>{n}</b></td><td><i style="width:{q(a,"all",3)*1.3:.0f}px"></i>{f(q(a,"all",3))}</td><td>{f(q(a,"primary",3))}</td><td>{f(q(a,"all",0))}</td><td>{f(q(a,"all",2))}</td></tr>' for a, n, _, c in L)
SC = json.load(open("runs/o9/sonnet_judge.json")); pc = lambda k, i=1: f"{100 * SC[k][i]:.0f}" if k in SC else "–"  # noqa: E731
wsb = "".join(f"<tr><td><b>{n}</b></td><td>{k}</td><td>{pc('association_hard|' + a)}</td><td>{pc('association_hard|' + a, 2)} to {pc('association_hard|' + a, 3)}</td><td>{pc('poetry|' + a)}</td></tr>" for a, n, k in (("o9_p3", "Released, bullets version", 87), ("o9_released", "Released O-lens", 32), ("o9_asked", "Asked at the cut", 3), ("o9_quoted", "Asked, passage quoted", 3), ("REL_CUT", "Released O-lens, cut to the asked lens's length", 3), ("CTRL", "Check: another item's readouts", 3)))
html = open("scripts/o9/browser_template.html").read().replace("@@WSB@@", wsb).replace("@@ROWS@@", rows).replace("@@LENSES@@", json.dumps([[a, n, c] for a, n, _, c in L])).replace("@@COUNTS@@", json.dumps({t: len(v) for t, v in T.items()}))
html = html.replace("@@Q@@", f(q("QUOTED", "all", 3))).replace("@@R@@", f(q("released (stored)", "all", 3))).replace("@@R1@@", f(q("released (stored)", "all", 0))).replace("@@Q1@@", f(q("QUOTED", "all", 0)))
open(f"{O}/index.html", "w").write(html); print({t: os.path.getsize(f"{O}/{t}.json") // 1000 for t in T}, len(html), [x[0] for x in L])
