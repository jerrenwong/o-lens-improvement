"""x1 off-benchmark check: does a lens read at the last prefix token agree with the model's next tokens or with its
asked answers? Pool ids 0..1999 (validation rows, never fitted on), valid rows only, any lens file in the INTERFACE format.

Per lens and read layer, over the rows:
  next10  = |lens top-10 groups  intersect  model's own top-10 next-token groups at the last prefix token| / 10
            (model's = unembed(final-block state there), T_end of the collection)
  real32  = share of the lens's top-10 groups that occur among the groups of the real next 32 tokens (pool cont_ids)
  real32_any = share of rows with at least one such hit
  asked10 = |lens top-10 groups  intersect  model's top-10 groups of the asked answer (T_asked)| / 10
  asked1  = share of rows whose asked top-1 group is in the lens top-10
Top-10 lists everywhere: the FULL FILTER (auto/filters.py level f4: Filters(...).get("f4").excluded_ids masked, then
filters.group_topk, i.e. rank over word groups). Reference rows "model_next" / "model_asked" are written once (lens
= the model's own next / asked list).
Read-out: out = h @ W[l].T (+ b[l] unless --no-const) -> final norm + unembedding (fp32 on the bf16 weights).
Output: runs/x1/offbench/<lens stem>[__noconst].json ;  --table: runs/x1/offbench/table.md from every json there.
Usage: python scripts/x1/x1_offbench.py Qwen/Qwen3.5-9B --lens .hf27/x1/lenses/9b/map__asked__n128__ce.pt [...]
       python scripts/x1/x1_offbench.py --table
"""
import argparse
import glob
import importlib.util
import json
import os
import sys
import time

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
sys.path.insert(0, f"{R}/scripts/x1")
sys.path.insert(0, f"{R}/src")
OUTD = f"{R}/runs/x1/offbench"


def table():
    rows = []
    for f in sorted(glob.glob(f"{OUTD}/*.json")):
        o = json.load(open(f))
        L = o["layers"]
        mean = {k: sum(v[k] for v in L.values()) / len(L) for k in ("next10", "real32", "asked10", "asked1")}
        best = {k: max(v[k] for v in L.values()) for k in ("next10", "real32", "asked10", "asked1")}
        rows.append((os.path.basename(f)[:-5], o["n_rows"], mean, best))
    lines = ["| lens | rows | next10 mean / best | real32 mean / best | asked10 mean / best | asked1 mean / best |",
             "|---|---|---|---|---|---|"]
    for nm, n, m, b in rows:
        lines.append(f"| {nm} | {n} | " + " | ".join(f"{m[k]:.3f} / {b[k]:.3f}" for k in ("next10", "real32", "asked10", "asked1")) + " |")
    open(f"{OUTD}/table.md", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"[x1 offbench] wrote {OUTD}/table.md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", nargs="?")
    ap.add_argument("--lens", nargs="*", default=[])
    ap.add_argument("--no-const", action="store_true")
    ap.add_argument("--table", action="store_true")
    ap.add_argument("--root", default=f"{R}/.hf27/x1")
    ap.add_argument("--pool", default=f"{R}/runs/x1/pool_100k.json")
    ap.add_argument("--bench-model", default="Qwen/Qwen3.5-9B", help="auto/evaluate.py MODELS key (spared answers)")
    ap.add_argument("--ids", default="0,2000")
    ap.add_argument("--out", default=OUTD)
    a = ap.parse_args()
    if a.table:
        return table()
    from ph1_common import DEV, log, tag_of
    from x1_fit_maps import Head, chunks
    from olens.readout import Bench
    torch.set_grad_enabled(False)
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    head = Head(a.model)
    tag = tag_of(a.model) if not os.path.exists(f"{a.model}/lite.safetensors") else "9b"
    spec = importlib.util.spec_from_file_location("eval_cfg", f"{R}/auto/evaluate.py")
    ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)
    bench = Bench.load(f"{R}/{ev.MODELS[a.bench_model]['bench']}")
    FM = head.FM
    F = FM.Filters(head.model.tokenizer, head.V, [bench]).get("f4")
    ex_mask = torch.zeros(head.V, dtype=torch.bool); ex_mask[F.excluded_ids] = True
    ex_mask = ex_mask.to(DEV)
    gid = F.group_ids
    i0, i1 = map(int, a.ids.split(","))
    pool = json.load(open(a.pool))
    # rows: last prefix token of each valid id in [i0, i1), from any collection (all first)
    got = {}
    for tokens in ("last4", "all"):
        for cd in chunks(a.root, tag, tokens):
            m = torch.load(f"{cd}/meta.pt")
            if m["ids"][0] >= i1 or m["ids"][-1] < i0:
                continue
            last = torch.nonzero(m["row_pos"] == m["P"][m["row_ex"]] - 1)[:, 0]
            for r in last.tolist():
                j = int(m["row_ex"][r]); pid = m["ids"][j]
                if i0 <= pid < i1 and bool(m["valid"][j]):
                    got[pid] = (cd, r, j)
    ids = sorted(got)
    assert ids, "no collected rows for these ids"
    log(f"[x1 offbench] {len(ids)} valid rows in ids {i0}..{i1 - 1}")
    by_cd = {}
    for k, pid in enumerate(ids):
        by_cd.setdefault(got[pid][0], []).append(k)

    def gather(fname, use_row):
        out = None
        for cd, ks in by_cd.items():
            A = torch.load(f"{cd}/{fname}")
            sel = torch.tensor([got[ids[k]][1 if use_row else 2] for k in ks])
            if out is None:
                out = torch.zeros(len(ids), A.shape[1], dtype=A.dtype)
            out[torch.tensor(ks)] = A[sel]
        return out

    def top10_groups(logits):
        out = []
        lg = logits.masked_fill(ex_mask, float("-inf")).cpu()
        for row in lg:
            out.append({int(gid[t]) for t in FM.group_topk(row, gid, 10)})
        return out

    def lists_from_states(S):
        return top10_groups(torch.cat([head.logits(S[i:i + 256].to(DEV)) for i in range(0, len(S), 256)]))

    nxt = lists_from_states(gather("T_end.pt", False))
    Ta = gather("T_asked.pt", False)
    ask = lists_from_states(Ta)
    lgA = torch.cat([head.logits(Ta[i:i + 256].to(DEV)) for i in range(0, len(Ta), 256)]).masked_fill(ex_mask, float("-inf"))
    ask1 = [int(gid[int(t)]) for t in lgA.argmax(-1).cpu()]
    real = [{int(gid[t]) for t in pool[pid]["cont_ids"] if not ex_mask[t]} for pid in ids]

    def score(L):
        n = len(L)
        return dict(next10=sum(len(x & y) for x, y in zip(L, nxt)) / 10 / n,
                    real32=sum(len(x & y) for x, y in zip(L, real)) / 10 / n,
                    real32_any=sum(bool(x & y) for x, y in zip(L, real)) / n,
                    asked10=sum(len(x & y) for x, y in zip(L, ask)) / 10 / n,
                    asked1=sum(a1 in x for x, a1 in zip(L, ask1)) / n)
    for nm, L in (("model_next", nxt), ("model_asked", ask)):
        f = f"{a.out}/ref__{nm}__{tag}.json"
        json.dump(dict(lens=nm, n_rows=len(ids), layers={"final": score(L)}), open(f, "w"), indent=1)
        log(f"[x1 offbench] wrote {f}")
    for lp in a.lens:
        Lf = torch.load(lp, map_location="cpu")
        use_b = Lf.get("b") is not None and not a.no_const
        res = {}
        for l in Lf["layers"]:
            X = gather(f"X_L{l}.pt", True).float().to(DEV)
            W = Lf["W"][l].float().to(DEV)
            out = X @ W.T + (Lf["b"][l].float().to(DEV) if use_b else 0)
            res[str(l)] = score(top10_groups(torch.cat([head.logits(out[i:i + 256]) for i in range(0, len(out), 256)])))
            log(f"   {os.path.basename(lp)} L{l}: " + ", ".join(f"{k} {v:.3f}" for k, v in res[str(l)].items()))
        f = f"{a.out}/{os.path.basename(lp)[:-3]}{'' if use_b else '__noconst'}.json"
        json.dump(dict(lens=lp, const=use_b, n_rows=len(ids), ids=[i0, i1], filter="f4", meta=Lf.get("meta"),
                       layers=res), open(f, "w"), indent=1, default=str)
        log(f"[x1 offbench] wrote {f}")
    log(f"[x1 offbench] done {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
