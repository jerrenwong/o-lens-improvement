"""t5 set B (runs/t5/SPEC.md): Task 6 two-hop pairs, HALF A only (t6_common.load_half_a), prompts twohopA / twohopB,
read at the descriptor's last token and the prompt's last token. Arms 1-4 x alpha {0, 0.5, 1} x control
{none, other, dsmean, random}; ranks of the needed / associated bridge groups (f4) exactly as scripts/t6/t6_readout.py.
Next-token exclusions are taken from .hf27/t6/readout_A.pt (same model, same prompts); check: raw arms reproduce t6 ranks.
Out .hf27/t5/readout_B.pt (t6 format: ranks[arm][f"twohop{s}.{pos}.B{A|B}"] [n, 7])."""
import importlib.util
import os
import sys

import torch

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, f"{HERE}/../t6")
from t5_lib import LAY, M9, R, Terms, apply_arm, derangement, earlier_means, fwd_all, rand_dirs  # noqa: E402
from t6_common import load_half_a  # noqa: E402

sys.path.insert(0, f"{HERE}/../ph1")
from ph1_common import DEV, load_model, log  # noqa: E402

torch.set_grad_enabled(False)
pairs = load_half_a()
n = len(pairs)
T6 = torch.load(f"{R}/.hf27/t6/readout_A.pt", weights_only=False)
assert [p["id"] for p in T6["pairs"]] == [p["id"] for p in pairs]
model = load_model(M9)
tok = model.tokenizer
enc = lambda s: tok(s, add_special_tokens=False).input_ids  # noqa: E731
fs = importlib.util.spec_from_file_location("w1_filters", f"{R}/auto/filters.py")
fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
from olens.readout import Bench  # noqa: E402
FLT = fm.Filters(tok, model._lm_head.weight.shape[0], [Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")]).apply("f4")
gid = FLT.group_ids.to(DEV); G = int(gid.max()) + 1
excl = torch.zeros(model._lm_head.weight.shape[0], dtype=torch.bool, device=DEV); excl[FLT.excluded_ids.to(DEV)] = True
T = Terms()
DS = torch.load(f"{R}/.hf27/t5/meansA.pt", weights_only=False)
ds = {**{("J", l): v for l, v in DS["dsJ"].items()}, **{("A", l): v for l, v in DS["dsA"].items()}}
rd = rand_dirs(4096, 0)


def ranks_of(V, targets):
    """= t6_readout.ranks_of (ranks only)."""
    out = {k: [] for k in targets}
    tops = []
    for b0 in range(0, V.shape[0], 64):
        lg = model.unembed(V[b0:b0 + 64]).float().masked_fill(excl, float("-inf"))
        gm = torch.full((lg.shape[0], G), float("-inf"), device=DEV).scatter_reduce(1, gid.expand_as(lg), lg, "amax", include_self=True)
        for k, t in targets.items():
            tt = t[b0:b0 + 64]
            tv = gm.gather(1, tt)
            rkk = torch.stack([(gm > tv[:, j:j + 1]).sum(1) + 1 for j in range(tt.shape[1])], 1).min(1).values
            out[k].append(rkk.clamp(max=32000).to(torch.int16).cpu())
        tg = gm.topk(10, -1).indices
        tops.append(torch.stack([lg.masked_fill(gid[None] != tg[:, j:j + 1], float("-inf")).argmax(-1) for j in range(10)], 1).cpu())
    return {k: torch.cat(v) for k, v in out.items()}, torch.cat(tops)


Ba, Bb = T6["groupA"].to(DEV), T6["groupB"].to(DEV)
# per variant and position: hJ, hA, mJ, mA [n, d] per layer
store = {}
for s in "AB":
    for i, p in enumerate(pairs):
        ids = enc(p["prompts"][f"twohop{s}"])
        d = enc(p["prompts"][f"desc{s}"]); assert ids[:len(d)] == d
        pos = {"last": len(ids) - 1, "desc": len(d) - 1}
        H = fwd_all(model, ids)
        e = earlier_means(T, H, [pos["last"], pos["desc"]])
        for j, pn in enumerate(("last", "desc")):
            st = store.setdefault((s, pn), {"hJ": {l: [] for l in LAY}, "hA": {l: [] for l in LAY}, "mJ": {l: [] for l in LAY},
                                            "mA": {l: [] for l in LAY}, "n": []})
            for l in LAY:
                h = H[l][pos[pn]][None]
                st["hJ"][l].append(T.J(h, l)[0]); st["hA"][l].append(T.A(h, l)[0])
                st["mJ"][l].append(e["mJ"][l][j]); st["mA"][l].append(e["mA"][l][j])
            st["n"].append(int(e["n"][j]))
    log(f"forward twohop{s} done")
ARMS = {}
for a in (1, 2, 3):
    ARMS[f"a{a}_raw"] = (a, 0.0, "none")
for a in (1, 2, 3, 4):
    for al in (1.0, 0.5):
        for c in ("none", "other", "dsmean", "random"):
            ARMS[f"a{a}_al{al:g}_{c}"] = (a, al, c)
ranks, top10, ncent = {k: {} for k in ARMS}, {k: {} for k in ARMS}, {}
for pn in ("last", "desc"):
    # other-prompt derangement over the 2n prompts of this position (A rows then B rows), seed 0
    nA = torch.tensor(store[("A", pn)]["n"] + store[("B", pn)]["n"])
    ok = (nA >= 2).to(DEV)
    other = derangement(ok.tolist(), 0)
    ncent[pn] = int((~ok).sum())
    cat = {k: {l: torch.stack(store[("A", pn)][k][l] + store[("B", pn)][k][l]) for l in LAY} for k in ("hJ", "hA", "mJ", "mA")}
    for name, (a, al, c) in ARMS.items():
        per, tops = {}, []
        for l in LAY:
            V = apply_arm(a, al, c, cat["hJ"][l], cat["hA"][l], cat["mJ"][l], cat["mA"][l], ok, other=other, ds=ds, rdir=rd, layer=l)
            rk, tp = ranks_of(V, {"BA": torch.cat([Ba, Ba]), "BB": torch.cat([Bb, Bb])})
            for k, v in rk.items():
                per.setdefault(k, []).append(v)
            tops.append(tp)
        for k, v in per.items():
            r = torch.stack(v, 1)
            ranks[name][f"twohopA.{pn}.{k}"], ranks[name][f"twohopB.{pn}.{k}"] = r[:n], r[n:]
        tp = torch.stack(tops, 1)
        top10[name][f"twohopA.{pn}"], top10[name][f"twohopB.{pn}"] = tp[:n], tp[n:]
    log(f"{pn}: arms done; not centred {ncent[pn]}")
chk = {}
for mine, ref in (("a1_raw", "jpp"), ("a2_raw", "A"), ("a3_raw", "jpp+A")):
    chk[mine] = all(torch.equal(ranks[mine][k], T6["ranks"][ref][k]) for k in ranks[mine])
    chk[mine + "_maxdiff"] = max(int((ranks[mine][k].int() - T6["ranks"][ref][k].int()).abs().max()) for k in ranks[mine])
chk["a1_al0_vs_raw"] = True
log(f"check raw == t6: {chk}")
with open(f"{R}/.hf27/t5/readout_B.pt", "wb") as f:
    torch.save(dict(pairs=pairs, arms=ARMS, layers=LAY, ranks=ranks, top10=top10, not_centred=ncent, check=chk,
                    next_top1=T6["next_top1"], next_top5=T6["next_top5"], groupA=T6["groupA"], groupB=T6["groupB"],
                    group_shuf=T6["group_shuf"]), f)
log("saved .hf27/t5/readout_B.pt")
