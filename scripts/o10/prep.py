"""text_*.jsonl + long_*.jsonl -> /dev/shm/o10/rows.pt (same rows for every arm; junk in any asked arm drops the row)."""
import glob, json, os, random, re, sys
O = "/workspace/o-lens-improvement/.hf27/o10"; S = "/dev/shm/o10"; os.makedirs(S, exist_ok=True); rows = []; n = 0; drop = dict(short=0, long=0)
META = re.compile(r"^(oh|sure|okay|here|let's|let’s|i'm|i’m|as an ai|i |hello|hi\b|great)|thought process|how can i (help|assist)", re.I)
for f in range(3):
    L = {}
    for p in glob.glob(f"{O}/long_{f}_*.jsonl"):
        for l in open(p):
            r = json.loads(l); L[r["i"]] = r
    for i, l in enumerate(open(f"{O}/text_{f}.jsonl")):
        r = json.loads(l); n += 1
        if i not in L:
            continue
        a, b = r["ask"].strip().strip('"*.'), L[i]["long"].strip().strip('"*.')
        ok = lambda t, d: d and "\n" not in t and re.search(r"\w", t) and not META.search(t)  # noqa: E731
        if not ok(a, r["ask_done"]):
            drop["short"] += 1; continue
        if not ok(b, L[i]["long_done"]) or not r["next"].strip():
            drop["long"] += 1; continue
        rows.append(dict(h=r["h"], split=r["split"], ids=r["ids"], NEXT=r["next"], ASKS=a, ASKL=b))
g = random.Random(0); pool = []
for r in rows:   # 4 distinct layers per cut, balanced over the 64 layers
    r["layers"] = []
    while len(r["layers"]) < 4:
        if not pool:
            pool = list(range(64)); g.shuffle(pool)
        x = pool.pop()
        if x not in r["layers"]:
            r["layers"].append(x)
import torch
torch.save(rows, f"{S}/rows.pt"); from collections import Counter
print("PREP DONE", n, len(rows), drop, Counter(r["split"] for r in rows)); print([(r["NEXT"][:40], r["ASKS"][:40], r["ASKL"][:80]) for r in rows[:8]])
