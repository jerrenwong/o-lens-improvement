"""ph1 for Qwen3.6-27B WITHOUT a new collection: lay the existing w27 chat-format data out as a ph1 collection.
Source (scripts/w27/w27_collect2.py --mode chat, 20k passages = rows of runs/w9/prefixes_100k.json):
  .hf27/w27/chat/XC_L<l>.pt [n, 12, d]   chat-wrapped passage, slots last_content, tail0..8, mid0, mid1
  .hf27/w27/chat/YM_w<k>.pt   [n, 2, d]   U answer state (plain "unstated word" question = scripts/ask5/ask5_collect.W,
                                          wording k) for the passage truncated after mid0 / mid1 (zeros where empty)
  full-passage U answer states, wording k, rows of prefixes_100k: .hf27/ask5/Y_27b_w<k>.pt (rows 0..30499) +
  .hf27/w27/ynew/Y_w<k>.pt (rows 30500..99999) (= the Y of scripts/w27/w27_targets.py main -> targets_u.pt)
The decoy question q8 (targets_q8mid / targets_q8) is no longer used (user, 2026-12-02).
ph1 layout written to .hf27/ph1/27b/c000000/: slots [mid0, mid1, full] (P = 3; full = the last content token),
X_L<l>.pt [3n, d], Y_w<k>.pt [3n, d] for k = 0, 1, 2 (per-wording states, so the 27B targets use the same per-wording
junk rule as 9B), meta.json as ph1_collect (wordings [0, 1, 2]). Then, on a GPU:
  python scripts/ph1/ph1_targets.py Qwen/Qwen3.6-27B && python scripts/ph1/ph1_fit.py Qwen/Qwen3.6-27B --target c
Usage: python ph1_from_w27.py [--limit N]   (CPU is fine; reads the big files memory-mapped)
"""
import argparse
import json
import os

import torch

R = "/workspace/o-lens-improvement"
ap = argparse.ArgumentParser()
ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--out", default=f"{R}/.hf27/ph1/27b")
args = ap.parse_args()
LAY = [24, 32, 40, 48, 56]
meta = json.load(open(f"{R}/.hf27/w27/chat/meta.json"))
rows = meta["rows"][:args.limit] if args.limit else meta["rows"]
n = len(rows)
cd = f"{args.out}/c000000"
os.makedirs(cd, exist_ok=True)
SL = [10, 11, 0]
for l in LAY:
    f = f"{cd}/X_L{l}.pt"
    if not os.path.exists(f):
        XC = torch.load(f"{R}/.hf27/w27/chat/XC_L{l}.pt", mmap=True)
        torch.save(XC[:n][:, SL].flatten(0, 1).contiguous().clone(), f)
        print("X", l, flush=True)
FULL = [(f"{R}/.hf27/ask5/Y_27b_w{{k}}.pt", 0, 30500), (f"{R}/.hf27/w27/ynew/Y_w{{k}}.pt", 30500, 100000)]
mid_ok = torch.tensor([[bool(t) for t in p] for p in meta["mids_txt"][:n]])
rt = torch.tensor(rows)
for k in range(3):
    f = f"{cd}/Y_w{k}.pt"
    if os.path.exists(f):
        continue
    YM = torch.load(f"{R}/.hf27/w27/chat/YM_w{k}.pt", mmap=True)
    Y = torch.zeros(n, 3, YM.shape[-1], dtype=torch.float16)
    Y[:, :2] = YM[:n]
    Y[:, :2][~mid_ok] = 0
    got = torch.zeros(n, dtype=torch.bool)
    for pat, a, b in FULL:
        part = torch.load(pat.format(k=k), mmap=True)
        assert len(part) == b - a, (pat, len(part))
        sel = (rt >= a) & (rt < b)
        Y[sel, 2] = part[rt[sel] - a].to(torch.float16)
        got |= sel
    assert got.all()
    torch.save(Y.flatten(0, 1).contiguous(), f)
    print("Y", k, flush=True)
pos = [[p[10] if ok[0] else -1, p[11] if ok[1] else -1, p[0]] for p, ok in zip(meta["pos"][:n], mid_ok.tolist())]
json.dump(dict(rows=rows, pos=pos, n_ids=meta["n_ids"][:n], K=2, layers=LAY, slots=["mid0", "mid1", "full"],
               wordings=[0, 1, 2], model="Qwen/Qwen3.6-27B", question="U (scripts/ask5/ask5_collect.W)",
               source="w27 chat X + U answers: chat/YM_w{k} (mid), ask5/Y_27b_w{k} + w27/ynew/Y_w{k} (full)"),
          open(f"{cd}/meta.json", "w"))
print(f"[ph1 from w27] {n} passages -> {cd}: slots mid0/mid1/full, mid slots present {mid_ok.float().mean():.3f}")
