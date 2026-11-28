"""d2 (I2): merge whatever parts of .hf27/d2/later_<tag>_parts/ exist into .hf27/d2/later_<tag>.pt (rows without a
part get val = 0, i.e. no later target). u = mean p_later over the u_rows (scripts/d2/d2_later2.py) that were computed.
    python d2_later_merge.py <tag> [--nall 100000]"""
import glob
import sys

import torch

R = "/workspace/o-lens-improvement"
tag = sys.argv[1]
NALL = 100000
P = sorted(glob.glob(f"{R}/.hf27/d2/later_{tag}_parts/*.pt"), key=lambda p: int(p.split("/")[-1][:-3]))
ids = val = gen = None
usum, un, have = 0, 0, torch.zeros(NALL, dtype=torch.bool)
for p in P:
    s = int(p.split("/")[-1][:-3])
    d = torch.load(p)
    n = d["ids"].shape[0]
    if ids is None:
        ids = torch.zeros(NALL, d["ids"].shape[1], dtype=torch.int32)
        val = torch.zeros(NALL, d["val"].shape[1], dtype=torch.float16)
        gen = torch.full((NALL, d["gen"].shape[1]), -1, dtype=torch.int32)
    ids[s:s + n], val[s:s + n], gen[s:s + n] = d["ids"], d["val"], d["gen"]
    have[s:s + n] = True
    usum = usum + d["usum"]; un += d["un"]
    print(f"part {s}: {n} rows, u rows {d['un']}")
torch.save(dict(ids=ids, val=val, gen=gen, u=(usum / max(1, un)).float(), n_u=un, have=have),
           f"{R}/.hf27/d2/later_{tag}.pt")
print(f"saved .hf27/d2/later_{tag}.pt: {int(have.sum())} rows, u from {un} rows")
