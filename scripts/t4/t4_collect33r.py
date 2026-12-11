"""t4 collect33: UNMASKED next_33 target for Task 4 (the x1 collection only stores a word-token-masked top 50).

For each finished chunk of .hf27/x1/<tag>/<tokens>/c*/ (same pool ids, same rows: row_ex / row_pos read from its meta.pt):
  raw pass over prefix_ids + cont_ids (as x1_collect.py), final block -> model.unembed -> softmax over the FULL vocabulary
  (T = 1, nothing masked) at every position; per stored row (token t) the mean over positions t .. t+32; keep its top K.
Writes .hf27/t4/<tag>/<tokens>/c<..>/ : U33_id.pt [R, K] int32, U33_p.pt [R, K] fp16 (probabilities of the mean
  distribution, NOT renormalised), U33_cov.pt [R] fp32 (= sum of the kept K probabilities), done.pt (marker, with K).
Resumable (a chunk with done.pt is skipped). Usage (pod): python scripts/t4/t4_collect33.py Qwen/Qwen3.5-9B --tokens last4
"""
import argparse
import glob
import json
import os
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
from ph1_common import DEV, Stop, load_model, log, tag_of  # noqa: E402

H = 32
ap = argparse.ArgumentParser()
ap.add_argument("model")
ap.add_argument("--tokens", default="last4")
ap.add_argument("--K", type=int, default=512)
ap.add_argument("--bs", type=int, default=16)
ap.add_argument("--src", default="/dev/shm/olens/x1")
ap.add_argument("--out", default="/dev/shm/olens/t4")
ap.add_argument("--max-chunks", type=int, default=0)
ap.add_argument("--shard", default="", help="k/m: only chunks with index % m == k")
ap.add_argument("--only", default="", help="comma list of chunk dir names")
args = ap.parse_args()


def final_states(model, seqs, last):
    rec = {}

    def hook(m, i, oo):
        rec["h"] = oo if torch.is_tensor(oo) else oo[0]
        raise Stop
    hk = model.layers[last].register_forward_hook(hook)
    try:
        model.forward(torch.tensor(seqs, device=DEV))
    except Stop:
        pass
    finally:
        hk.remove()
    return rec["h"]


@torch.no_grad()
def main():
    TAG = tag_of(args.model)
    pool = json.load(open(f"{R}/runs/x1/pool_100k.json"))
    model = load_model(args.model)
    last = len(model.layers) - 1
    dirs = sorted(os.path.dirname(m) for m in glob.glob(f"{args.src}/{TAG}/{args.tokens}/c*/meta.pt"))
    log(f"[t4 collect33] {len(dirs)} chunks, K {args.K}, last block {last}")
    done = 0
    if args.shard:
        k, mm = map(int, args.shard.split("/"))
        dirs = [d for i, d in enumerate(dirs) if i % mm == k]
    for cd in dirs:
        od = f"{args.out}/{TAG}/{args.tokens}/{os.path.basename(cd)}"
        if os.path.exists(f"{od}/done.pt") or (args.only and os.path.basename(cd) not in args.only.split(",")):
            continue
        t0 = time.time()
        m = torch.load(f"{cd}/meta.pt")
        ids, row_ex, row_pos = m["ids"], m["row_ex"], m["row_pos"]
        Rn = len(row_ex)
        Iout, Pout, Cov = torch.zeros(Rn, args.K, dtype=torch.int32), torch.zeros(Rn, args.K, dtype=torch.float16), torch.zeros(Rn)
        rows_of = {}
        for r, j in enumerate(row_ex.tolist()):
            rows_of.setdefault(j, []).append(r)
        seqs = [pool[i]["prefix_ids"] + pool[i]["cont_ids"] for i in ids]
        for j, i in enumerate(ids):
            assert pool[i]["id"] == i and len(pool[i]["prefix_ids"]) == int(m["P"][j])
        groups = {}
        for j, s in enumerate(seqs):
            groups.setdefault(len(s), []).append(j)
        for L, idx in sorted(groups.items()):
            for b0 in range(0, len(idx), args.bs):
                bi = idx[b0:b0 + args.bs]
                hf = final_states(model, [seqs[j] for j in bi], last)  # [B, S, d]
                for k, j in enumerate(bi):
                    rr = rows_of[j]
                    p = row_pos[rr].to(DEV)
                    a = int(p.min())
                    q = torch.softmax(model.unembed(hf[k, a:]).float(), -1)  # [S-a, V]
                    Wn = torch.zeros(len(rr), q.shape[0], device=DEV)
                    for u, t in enumerate(p.tolist()):
                        Wn[u, t - a:t - a + H + 1] = 1.0 / (H + 1)
                    assert int(p.max()) - a + H + 1 <= q.shape[0]
                    mq = Wn @ q
                    v, ii = mq.topk(args.K, -1)
                    rt = torch.tensor(rr)
                    Iout[rt], Pout[rt], Cov[rt] = ii.int().cpu(), v.half().cpu(), v.sum(-1).cpu()
                    del q, mq
                del hf
        os.makedirs(od, exist_ok=True)
        torch.save(Iout, f"{od}/U33_id.pt"); torch.save(Pout, f"{od}/U33_p.pt"); torch.save(Cov, f"{od}/U33_cov.pt")
        torch.save(dict(K=args.K, ids=ids, rows=Rn, src=cd), f"{od}/done.pt")
        log(f"[t4 collect33] {od}: {Rn} rows, {time.time() - t0:.0f}s, coverage mean {Cov.mean():.4f} min {Cov.min():.4f}")
        done += 1
        if args.max_chunks and done >= args.max_chunks:
            break
    log("[t4 collect33] done")


if __name__ == "__main__":
    main()
