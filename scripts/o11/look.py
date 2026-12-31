"""look.py <file> [passages...]: task words, overlap with the token before, overlap with the next words, length; then samples."""
import json, re, sys
R = [json.loads(l) for l in open(f"/workspace/o-lens-improvement/.hf27/o11/{sys.argv[1]}")]
K = [k for k in R[0] if k not in ("p", "where", "j", "ids", "x", "c", "next") and not (sys.argv[1] == "act.jsonl" and "_t" not in k)]
T = re.compile(r"summar|sentence|translat|json|format|concise|instruction|request|prompt|task|output|respon|answer|constraint|bullet|unstated|clarif|user", re.I)
w = lambda s: {x for x in re.findall(r"[a-z]{4,}", s.lower())}  # noqa: E731
jac = lambda a, b: len(a & b) / max(1, len(a | b))  # noqa: E731
m = lambda v: sum(v) / max(1, len(v))  # noqa: E731
D = {(r["p"], r["j"]): r for r in R}
print("n", len(R), "| where: task% / same as previous token % / overlap prev / overlap 9 tokens away / % words copied from last 10 words / words")
for k in K:
    for wh in ("user", "reply"):
        r = [x for x in R if x["where"] == wh]; pr = [(x, D[x["p"], x["j"] - 1]) for x in r if x["j"]]; far = [(D[x["p"], 9], x) for x in r if x["j"] == 0]
        print(k.ljust(13), wh.ljust(5), round(100 * m([bool(T.search(x[k])) for x in r])), round(100 * m([a[k] == b[k] for a, b in pr])), round(m([jac(w(a[k]), w(b[k])) for a, b in pr]), 2), round(m([jac(w(a[k]), w(b[k])) for a, b in far]), 2), round(100 * m([len(w(x[k]) & w(x["c"])) / max(1, len(w(x[k]))) for x in r])), round(m([len(x[k].split()) for x in r]), 1))
for p in map(int, sys.argv[2:]):
    for j in (0, 2, 4, 6, 8):
        r = D.get((p, j))
        if r:
            print(f"\n[{p} {r['where']}] …{r['c']} ‖ {r['next'][:50]!r}")
            for k in K: print("   ", k.ljust(12), r[k][:120].replace("\n", " / "))
