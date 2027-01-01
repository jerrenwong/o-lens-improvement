"""rows of o10 + SHOTS answers; rows with a junk SHOTS answer leave every o12 arm. AR rows get 8 more layers (12 distinct) for the from-scratch ARs; the first 4 are o10's."""
import glob, json, os, random, re
import torch
from collections import Counter
S = "/dev/shm/o12"; os.makedirs(S, exist_ok=True); rows = torch.load("/dev/shm/o10/rows.pt"); A = {}
for p in glob.glob("/workspace/o-lens-improvement/.hf27/o12/shots_*.jsonl"):
    for l in open(p): r = json.loads(l); A[r["i"]] = r
assert sorted(A) == list(range(len(rows))), (len(A), len(rows))
META = re.compile(r"^(oh|sure|okay|here|let's|let’s|i'm|i’m|as an ai|i |hello|hi\b|great|incomplete|unfinished|truncated|typo|cut off|missing word)|thought process|how can i (help|assist)", re.I); out = []; drop = Counter(); g = random.Random(12)
for i, r in enumerate(rows):
    a = A[i]["a"].strip().strip('"*.'); why = "unfinished" if not A[i]["done"] else "newline" if "\n" in a else "empty" if not re.search(r"\w", a) else "meta" if META.search(a) else None
    if why: drop[why] += 1; continue
    r = dict(r, SHOTS=a); L = list(r["layers"])
    if r["split"] == "ar": L += g.sample([x for x in range(64) if x not in L], 8)
    out.append(dict(r, layers=L))
torch.save(out, f"{S}/rows.pt"); n = [A[i]["n"] for i in range(len(rows))]
print("PREP DONE", len(rows), len(out), dict(drop), Counter(r["split"] for r in out), "mean tokens", sum(n) / len(n)); print([(r["NEXT"][:40], r["ASKL"][:60], r["SHOTS"][:80]) for r in out[:12]])
