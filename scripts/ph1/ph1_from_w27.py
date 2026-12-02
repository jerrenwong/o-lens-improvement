"""ph1 for Qwen3.6-27B WITHOUT a new collection: lay the existing w27 chat-format data out as a ph1 collection.
Source (scripts/w27/w27_collect2.py --mode chat, 20k passages = rows of runs/w9/prefixes_100k.json):
  .hf27/w27/chat/XC_L<l>.pt [n, 12, d]   chat-wrapped passage, slots last_content, tail0..8, mid0, mid1
  .hf27/w27/targets_q8mid.pt  T [2n, d]   q8 answer (mean kept unit state over 3 wordings) for the passage truncated
                                          after mid0 / mid1 (rows i*2 + j; zero where the slot is empty)
  .hf27/w27/targets_q8.pt     T [100k, d] q8 answer for the full passage (rows = prefixes_100k)
ph1 layout written to .hf27/ph1/27b/c000000/: slots [mid0, mid1, full] (P = 3; full = the last content token),
X_L<l>.pt [3n, d], Y_w0.pt [3n, d] = the stored T (one "wording": the per-wording states of the mid answers were not
kept, so the 27B centring is of the wording-averaged answer state; ph1_targets re-normalises it, a per-row rescale),
meta.json as ph1_collect (wordings [0]). Then, on a GPU:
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
TM = torch.load(f"{R}/.hf27/w27/targets_q8mid.pt", mmap=True)["T"]
TF = torch.load(f"{R}/.hf27/w27/targets_q8.pt", mmap=True)["T"]
Y = torch.zeros(n, 3, TF.shape[1], dtype=torch.float16)
Y[:, :2] = TM[:2 * n].view(-1, 2, TF.shape[1])[:n]
Y[:, 2] = TF[torch.tensor(rows)]
mid_ok = torch.tensor([[bool(t) for t in p] for p in meta["mids_txt"][:n]])
Y[:, :2][~mid_ok] = 0
torch.save(Y.flatten(0, 1).contiguous(), f"{cd}/Y_w0.pt")
pos = [[p[10] if ok[0] else -1, p[11] if ok[1] else -1, p[0]] for p, ok in zip(meta["pos"][:n], mid_ok.tolist())]
json.dump(dict(rows=rows, pos=pos, n_ids=meta["n_ids"][:n], K=2, layers=LAY, slots=["mid0", "mid1", "full"],
               wordings=[0], model="Qwen/Qwen3.6-27B", source="w27 chat + targets_q8mid/targets_q8 T"),
          open(f"{cd}/meta.json", "w"))
print(f"[ph1 from w27] {n} passages -> {cd}: slots mid0/mid1/full, mid slots present {mid_ok.float().mean():.3f}")
