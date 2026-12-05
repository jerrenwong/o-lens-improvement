"""mp1 targets: ph1_targets.py generalised to (a) several collection dirs concatenated in order and (b) a centring
factor alpha: target state S_p = T_p - alpha * mean_q T_q (q over the passage's valid slots). alpha 0 = uncentred
(ph1u rule), 0.5 = half-centred, 1 = fully centred (ph1c rule). Everything else is the ph1_targets rule (mean of kept
unit U answer states over wordings, top-10 kept tokens of W_U(gamma*S), softmax; centred variants need >= 3 valid slots).
Output <out>/targets_<name>.pt (same format as ph1 targets, loadable by mp1_fit.py) and <out>/chunks.json (the meta files
in row order, used by mp1_fit / mp1_eval to load X).
Usage: python mp1_targets.py <model> --dirs .hf27/ph1/9b,.hf27/mp1/9b --out .hf27/mp1/9b --alphas u=0,h=0.5,c=1
"""
import argparse
import glob
import json
import os
import sys

import torch

sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/../ph1")
from ph1_common import DEV, P_, load_model, log, setup_C, unit  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--dirs", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--alphas", default="u=0,h=0.5,c=1")
ap.add_argument("--min_slots", type=int, default=3)
ap.add_argument("--K", type=int, default=10)
ap.add_argument("--val", default="0,1000")
ap.add_argument("--test", default="1000,2000")
args = ap.parse_args()
torch.set_grad_enabled(False)
OUT = P_(args.out)
os.makedirs(OUT, exist_ok=True)

metas = []
for d in args.dirs.split(","):
    metas += sorted(glob.glob(f"{P_(d)}/c*/meta.json"))
M = [json.load(open(m)) for m in metas]
P = len(M[0]["slots"])
rows = sum((m["rows"] for m in M), [])
assert len(set(rows)) == len(rows), "overlapping chunks"
pos = torch.tensor(sum((m["pos"] for m in M), []))
WK = M[0]["wordings"]
json.dump(metas, open(f"{OUT}/chunks.json", "w"))
model = load_model(args.model, lite=True)
C = setup_C(model)
KEEP = ~C.nonword & ~C.junk_tok
Wu, gamma = C.Wu.float(), C.gamma
n = len(rows); N = n * P
log(f"[mp1 targets] {len(metas)} chunks, {n} passages (rows {min(rows)}..{max(rows)}), P={P}, N={N}")
Tsum = torch.zeros(N, C.d, device=DEV)
cnt = torch.zeros(N, device=DEV)
for k in WK:
    off = 0
    for m in metas:
        Y = torch.load(f"{os.path.dirname(m)}/Y_w{k}.pt")
        for s0 in range(0, len(Y), 4096):
            y = Y[s0:s0 + 4096].to(DEV).float()
            u = unit(y)
            nz = y.abs().sum(-1) > 0
            keep = nz & ~C.junk_tok[C.topk(u, 1, m=None)[:, 0]]
            Tsum[off + s0:off + s0 + len(y)] += u * keep[:, None]
            cnt[off + s0:off + s0 + len(y)] += keep
        off += len(Y)
        del Y
    assert off == N
slot_ok = (pos.flatten().to(DEV) >= 0) & (cnt > 0)
T = Tsum.div_(cnt.clamp_min(1)[:, None])
del Tsum
T[~slot_ok] = 0
okP = slot_ok.view(n, P)
nsl = okP.sum(1)
mean = (T.view(n, P, -1) * okP[..., None]).sum(1) / nsl.clamp_min(1)[:, None]
prow = torch.tensor(rows).repeat_interleave(P)
split = torch.zeros(N, dtype=torch.int8)
v0, v1 = map(int, args.val.split(",")); t0, t1 = map(int, args.test.split(","))
split[(prow >= v0) & (prow < v1)] = 1
split[(prow >= t0) & (prow < t1)] = 2
slot = torch.arange(P).repeat(n)
for spec in args.alphas.split(","):
    name, a = spec.split("="); a = float(a)
    S = (T.view(n, P, -1) - a * mean[:, None]).flatten(0, 1) if a else T
    valid = slot_ok & (nsl >= args.min_slots).repeat_interleave(P) if a else slot_ok
    ids_all, val_all = [], []
    for s0 in range(0, N, 1024):
        z = ((S[s0:s0 + 1024] * gamma) @ Wu.T).masked_fill(~KEEP, float("-inf"))
        vv, ii = z.topk(args.K, -1)
        ids_all.append(torch.cat([ii, torch.zeros(len(ii), 30 - args.K, dtype=ii.dtype, device=DEV)], 1).int().cpu())
        val_all.append(torch.cat([torch.softmax(vv, -1), torch.zeros(len(vv), 30 - args.K, device=DEV)], 1).cpu())
    ids, val = torch.cat(ids_all), torch.cat(val_all)
    vc = valid.cpu()
    val[~vc] = 0
    Sh = S.half().cpu()
    Sh[~vc] = 0
    torch.save(dict(ids=ids, val=val, valid=vc, T=Sh, word=ids[:, 0].clone(), passage=prow, slot=slot, split=split,
                    P=P, rows=rows, alpha=a, chunks=metas,
                    note=f"top-10 softmax of W_U(gamma*(T - {a:g} * passage mean of T)), T = mean kept unit U answer state"),
               f"{OUT}/targets_{name}.pt")
    log(f"[mp1 targets] {name} alpha {a:g}: valid {int(vc.sum())}/{N} (train {int((vc & (split == 0)).sum())}, "
        f"val {int((vc & (split == 1)).sum())}, test {int((vc & (split == 2)).sum())})")
    del S, Sh
log("[mp1 targets] done")
