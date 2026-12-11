"""t5 shared helpers (runs/t5/SPEC.md): lens terms, all-token forward, EARLIER means, arms and controls.
Terms per layer: J(h) = unit(h @ JPP[l].T); A(h) = unit(unit(m(h)) + unit(m(h))), m = the w9 U CE 98k map.
Arms: 1 J centred; 2 A centred; 3 J + A centred; 4 J centred + A centred. A term's centring: T(h_p) - alpha * M."""
import sys

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/ph1")
from ph1_common import DEV, emap, load_lens, load_map, unit  # noqa: E402,F401

LAY = [4, 8, 12, 16, 20, 24, 28]
M9 = "Qwen/Qwen3.5-9B"
AMAP = ".hf27/w9/maps/E_9b_spec_lin_ce_98k.pt"
FIRST = 3  # EARLIER = token indices FIRST..p-1


class Terms:
    def __init__(self, dev=DEV):
        self.JPP = load_lens(M9, "JPP")
        self.mp = load_map(AMAP, LAY)

    def J(self, h, l):
        return unit(h.float() @ self.JPP[l].T)

    def A(self, h, l):
        m = emap(self.mp, h.float(), l)
        return unit(unit(m) + unit(m))


@torch.no_grad()
def fwd_all(model, ids, layers=LAY):
    """ids: list[int] -> {l: [S, d] fp32} outputs of block l (same hook point as scripts/t6/t6_readout.py)."""
    rec = {}

    def mk(l):
        def hook(mod, inp, oo):
            rec[l] = (oo if torch.is_tensor(oo) else oo[0])[0].float()
        return hook
    hk = [model.layers[l].register_forward_hook(mk(l)) for l in layers]
    try:
        model._hf_model(input_ids=torch.tensor([ids], device=DEV), use_cache=False)
    finally:
        for h in hk:
            h.remove()
    return rec


def earlier_means(T, H, positions):
    """H {l: [S, d]}; positions list of read positions -> dict mJ/mA {l: [P, d]}, n_earlier [P]. Rows with < 2 earlier
    tokens get zeros (left raw downstream)."""
    out = {"mJ": {}, "mA": {}}
    n = torch.tensor([max(0, p - FIRST) for p in positions])
    for l in LAY:
        tJ, tA = T.J(H[l], l), T.A(H[l], l)
        cJ, cA = tJ.cumsum(0), tA.cumsum(0)
        mJ, mA = [], []
        for p in positions:
            k = p - FIRST
            if k < 2:
                mJ.append(torch.zeros_like(tJ[0])); mA.append(torch.zeros_like(tA[0])); continue
            sJ = cJ[p - 1] - (cJ[FIRST - 1] if FIRST > 0 else 0)
            sA = cA[p - 1] - (cA[FIRST - 1] if FIRST > 0 else 0)
            mJ.append(sJ / k); mA.append(sA / k)
        out["mJ"][l], out["mA"][l] = torch.stack(mJ), torch.stack(mA)
    out["n"] = n
    return out


def rand_dirs(d, seed=0):
    g = torch.Generator().manual_seed(seed)
    out = {}
    for l in LAY:
        for t in ("J", "A"):
            v = torch.randn(d, generator=g)
            out[(t, l)] = v / v.norm()
    return out


def derangement(ok, seed=0):
    """ok [N] bool -> list other[i] (index of another ok row), fixed random derangement among ok rows; -1 if not ok."""
    import random
    idx = [i for i in range(len(ok)) if ok[i]]
    rng = random.Random(seed)
    while True:
        perm = idx[:]
        rng.shuffle(perm)
        if all(a != b for a, b in zip(idx, perm)):
            break
    o = [-1] * len(ok)
    for a, b in zip(idx, perm):
        o[a] = b
    return o


def apply_arm(arm, alpha, ctrl, hJ, hA, mJ, mA, ok, other=None, ds=None, rdir=None, layer=None):
    """hJ, hA [N, d] terms at the read position; mJ, mA [N, d] EARLIER means; ok [N] bool (>= 2 earlier tokens).
    ctrl none | other | dsmean | random. Rows not ok are left raw. -> [N, d]."""
    def M(t, m):
        if ctrl == "none":
            x = m
        elif ctrl == "other":
            x = m[torch.as_tensor([o if o >= 0 else i for i, o in enumerate(other)], device=m.device)]
        elif ctrl == "dsmean":
            x = ds[(t, layer)].to(m)[None].expand_as(m)
        elif ctrl == "random":
            x = rdir[(t, layer)].to(m)[None] * m.norm(dim=-1, keepdim=True)
        else:
            raise ValueError(ctrl)
        return x * ok[:, None].to(m)

    cJ = hJ - alpha * M("J", mJ)
    cA = hA - alpha * M("A", mA)
    if arm == 1:
        return cJ
    if arm == 2:
        return cA
    if arm == 3:
        return hJ + cA
    if arm == 4:
        return cJ + cA
    raise ValueError(arm)
