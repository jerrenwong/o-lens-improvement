"""d2 (I1): A-lens correction trained ON TOP OF frozen J++ (scripts/d2/d2_fit.py --mode onjpp):
    transport(h) = unit(J++_l h) + (h - mx_l) D_l + c_l          (no lam: the correction is fitted with J++ present)
Env: D2_MAP  map file (.hf27/d2/maps/<tag>_<name>.pt, or a bare stem looked up there; "<tag>" -> model tag).
     D2_PART full (default) | corr (the correction alone: (h - mx) D + c) | jpp (J++ alone, same code path).
"""
import os
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fm27_lib import unit  # noqa: E402

R = "/workspace/o-lens-improvement"
TAG = {2048: "2b", 4096: "9b", 5120: "27b"}


class D2:
    def __init__(self, base, maps, part):
        self.base, self.maps, self.part = base, maps, part

    def transport(self, h, layer, resid_all=None):
        mx, D, c = self.maps[layer]
        corr = (h - mx) @ D + c
        if self.part == "corr":
            return corr
        b = unit(h @ self.base[layer].T.to(h))
        return b if self.part == "jpp" else b + corr


def build(ctx):
    tag = TAG.get(ctx.model.d_model)
    name = os.environ["D2_MAP"].replace("<tag>", tag)
    if not os.path.exists(name):
        name = f"{R}/.hf27/d2/maps/{name}" + ("" if name.endswith(".pt") else ".pt")
    m = torch.load(name, map_location="cpu")
    maps = {l: (v["mx"].to(ctx.device).float(), v["D"].to(ctx.device).float() * v["scale"], v["c"].to(ctx.device).float())
            for l, v in m.items() if l != "_meta"}
    part = os.environ.get("D2_PART", "full")
    print(f"[d2_alens] {name} part={part} meta={m.get('_meta')}", flush=True)
    return D2(ctx.JPP, maps, part)
