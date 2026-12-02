"""ph1 targets: centred (position-specific) and uncentred answer targets for every (passage, slot) row of the ph1
collection (scripts/ph1/ph1_collect.py).

Space (stated choice): the existing CE fit (scripts/d2/d2_fit.py, w9 lin_ce) compares the map's decoded distribution
softmax(tau * unembed(unit(map(h)))) with a sparse target distribution built from the model's ANSWER LOGITS, so the
centring is done on the answer logits:
  u_k     = unit(Y_k)                       answer state of wording k (unembed(Y_k) = W_U (gamma * u_k): u_k IS the
                                            model's answer logits up to the fixed linear map W_U diag(gamma))
  T       = mean over kept wordings of u_k  (wording kept unless its raw top-1 is a junk token = the w2 junk rule)
  T_c[p]  = T[p] - mean over the passage's valid slots q of T[q]
  logits  z_c[p] = W_U (gamma * T_c[p])     = mean-over-wordings answer logits at p minus their passage mean (exact,
                                            because the map T -> logits is linear; no re-normalisation)
  target  top-10 kept tokens of z_c[p] (no non-word / junk tokens, as the w2 rule), softmax over those 10 logits
Because z is linear in T, centring the logits and centring the answer states are the same operation; T_c is also the
ridge target (scripts/ph1/ph1_fit.py init), so ridge and CE see the same centred quantity.
The uncentred control uses the identical rule on T (targets_u): it differs from the centred target ONLY by the centring.
(Reading the centred state through the model's final norm, unembed(T_c), only rescales each row's logits; the CE fit's
learned tau absorbs a global scale, and the top-10 / ranking is unchanged.)
Rows: chunk order, row = passage * P + slot. Valid: slot exists, >= 1 kept wording, and (centred) the passage has >= 3
valid slots. Split by passage row of runs/w9/prefixes_100k.json: val 0..999, test 1000..1999 (never used), train >=2000
(same rows as every earlier A-lens fit).
Output <dir>/targets_{c,u}.pt: dict(ids [N,30] int32, val [N,30] (top-10 then zero pad), valid [N] bool, T [N,d] fp16
(ridge target), word [N] (top-1), passage [N], slot [N], split [N] (0 train 1 val 2 test), P, note).
Usage: python ph1_targets.py <hf model | tiny dir> [--dir .hf27/ph1/9b] [--min_slots 3]
"""
import argparse
import glob
import json
import os
import sys
from collections import Counter

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph1_common import DEV, P_, load_model, log, passages, setup_C, tag_of, unit  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--dir", default="")
ap.add_argument("--min_slots", type=int, default=3)
ap.add_argument("--val", default="0,1000", help="passage-row range of the val split")
ap.add_argument("--test", default="1000,2000", help="passage-row range of the test split (never used)")
ap.add_argument("--K", type=int, default=10)
args = ap.parse_args()
torch.set_grad_enabled(False)
TAG = tag_of(args.model)
D = P_(args.dir or f".hf27/ph1/{TAG}")


def load_chunks(D):
    metas = sorted(glob.glob(f"{D}/c*/meta.json"))
    assert metas, f"no complete chunk under {D}"
    M = [json.load(open(m)) for m in metas]
    P = len(M[0]["slots"])
    rows = sum((m["rows"] for m in M), [])
    pos = torch.tensor(sum((m["pos"] for m in M), []))
    return metas, M, P, rows, pos


def main():
    metas, M, P, rows, pos = load_chunks(D)
    WK = M[0]["wordings"]
    model = load_model(args.model, lite=True)
    C = setup_C(model)
    KEEP = ~C.nonword & ~C.junk_tok
    Wu, gamma = C.Wu.float(), C.gamma
    n = len(rows)
    N = n * P
    log(f"[ph1 targets] {D}: {len(metas)} chunks, {n} passages, P={P}, N={N} rows, wordings {WK}")
    Tsum = torch.zeros(N, C.d, device=DEV)
    cnt = torch.zeros(N, device=DEV)
    for k in WK:
        Y = torch.cat([torch.load(f"{os.path.dirname(m)}/Y_w{k}.pt") for m in metas])
        for s0 in range(0, N, 4096):
            u = unit(Y[s0:s0 + 4096].to(DEV).float())
            nz = Y[s0:s0 + 4096].to(DEV).abs().sum(-1) > 0
            raw1 = C.topk(u, 1, m=None)[:, 0]
            keep = nz & ~C.junk_tok[raw1]
            Tsum[s0:s0 + 4096] += u * keep[:, None]
            cnt[s0:s0 + 4096] += keep
        del Y
    slot_ok = (pos.flatten().to(DEV) >= 0) & (cnt > 0)
    T = Tsum / cnt.clamp_min(1)[:, None]
    del Tsum
    T[~slot_ok] = 0
    okP = slot_ok.view(n, P)
    nsl = okP.sum(1)
    mean = (T.view(n, P, -1) * okP[..., None]).sum(1) / nsl.clamp_min(1)[:, None]
    Tc = (T.view(n, P, -1) - mean[:, None]).flatten(0, 1)
    Tc[~slot_ok] = 0
    valid_c = slot_ok & (nsl >= args.min_slots).repeat_interleave(P)
    prow = torch.tensor(rows).repeat_interleave(P)
    v0, v1 = map(int, args.val.split(",")); t0, t1 = map(int, args.test.split(","))
    split = torch.zeros(N, dtype=torch.int8)
    split[(prow >= v0) & (prow < v1)] = 1
    split[(prow >= t0) & (prow < t1)] = 2
    slot = torch.arange(P).repeat(n)

    def build(S, valid, name, note):
        ids_all, val_all = [], []
        for s0 in range(0, N, 1024):
            z = ((S[s0:s0 + 1024] * gamma) @ Wu.T).masked_fill(~KEEP, float("-inf"))
            vv, ii = z.topk(args.K, -1)
            p = torch.softmax(vv, -1)
            ids_all.append(torch.cat([ii, torch.zeros(len(ii), 30 - args.K, dtype=ii.dtype, device=DEV)], 1).int().cpu())
            val_all.append(torch.cat([p, torch.zeros(len(p), 30 - args.K, device=DEV)], 1).cpu())
        ids, val = torch.cat(ids_all), torch.cat(val_all)
        val[~valid.cpu()] = 0
        out = dict(ids=ids, val=val, valid=valid.cpu(), T=S.half().cpu(), word=ids[:, 0].clone(), passage=prow,
                   slot=slot, split=split, P=P, rows=rows, note=note)
        torch.save(out, f"{D}/targets_{name}.pt")
        log(f"[ph1 targets] saved {D}/targets_{name}.pt: valid {int(valid.sum())}/{N} (train "
            f"{int((valid.cpu() & (split == 0)).sum())}, val {int((valid.cpu() & (split == 1)).sum())})")
        return out

    tu = build(T, slot_ok, "u", "uncentred: top-10 softmax of W_U(gamma*T), T = mean kept unit q8 answer state")
    tc = build(Tc, valid_c, "c", "centred: top-10 softmax of W_U(gamma*(T - passage mean of T over valid slots))")
    # ---- report: theme repetition and examples
    data = passages()
    nn = C.NORM

    def rep_rate(t, valid):
        """share of valid truncation slots whose top-1 (NORM) equals the passage's full-slot top-1."""
        w = nn[t["word"].long().to(DEV)].view(n, P)
        v = valid.view(n, P)
        m = v[:, :-1] & v[:, -1:]
        return ((w[:, :-1] == w[:, -1:]) & m).sum().item() / max(1, m.sum().item())
    log(f"[ph1 targets] truncation slots whose top-1 equals the full passage's top-1: uncentred "
        f"{rep_rate(tu, slot_ok):.3f}, centred {rep_rate(tc, valid_c):.3f}")
    for name, t, v in (("u", tu, slot_ok), ("c", tc, valid_c)):
        cnt1 = Counter(C.strs[int(i)] for i, ok in zip(t["word"].tolist(), v.tolist()) if ok)
        log(f"   most common top-1 ({name}): {cnt1.most_common(25)}")
    for i in range(min(4, n)):
        r = rows[i]
        log(f"   passage {r}: {data[r]['text'][:160]!r}")
        for j in range(P):
            q = i * P + j
            p = pos[i, j].item()
            if p < 0:
                continue
            txt = model.tokenizer.decode(data[r]["ids"][max(0, p - 5):p + 1])
            fu = ", ".join(C.strs[int(x)].strip() for x in tu["ids"][q, :5])
            fc = ", ".join(C.strs[int(x)].strip() for x in tc["ids"][q, :5]) if valid_c[q] else "-"
            log(f"     slot {j} p={p:2d} ...{txt!r:40s} | U: {fu} | C: {fc}")


if __name__ == "__main__":
    main()
