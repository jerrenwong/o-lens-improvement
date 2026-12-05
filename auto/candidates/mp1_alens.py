"""mp1: A-lens with one or more w9-format maps at FIXED weights (no lam search).
    lens(h) = [unit(J++ h) if ALENS_BASE=JPP] + sum_i w_i * unit(map_i(h))
Env MP1_MAPS  comma-separated map paths (absolute or relative to the repo)
    MP1_W     comma-separated weights (default 1 each)
    ALENS_BASE JPP (default) | none
Examples: J++ + V2 at lam 1: MP1_MAPS=.hf27/mp1/maps/9b_mp1v2.pt
          J++ + V2 + V4:     MP1_MAPS=.hf27/mp1/maps/9b_mp1v2.pt,.hf27/mp1/maps/9b_mp1v4.pt"""
import os

import torch

R = "/workspace/o-lens-improvement"


def unit(x):
    return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)


class MP1:
    def __init__(self, JPP, maps, w, mode):
        self.JPP, self.maps, self.w, self.mode = JPP, maps, w, mode
        self.lam = w[0] if len(w) == 1 else w

    def transport(self, h, layer, resid_all=None):
        a = sum(w * unit((h - mx) @ W + my) for w, (mx, W, my) in zip(self.w, (m[layer] for m in self.maps)))
        if self.mode == "none":
            return a
        return unit(h @ self.JPP[layer].T.to(h)) + a


def build(ctx):
    paths = [p if p.startswith("/") else f"{R}/{p}" for p in os.environ["MP1_MAPS"].split(",")]
    w = [float(x) for x in os.environ.get("MP1_W", ",".join("1" for _ in paths)).split(",")]
    mode = os.environ.get("ALENS_BASE", "JPP")
    maps = []
    for p in paths:
        m = torch.load(p, map_location="cpu")
        maps.append({int(l): (v["mx"].to(ctx.device).float(), v["W"].to(ctx.device).float() * v["scale"],
                              v["my"].to(ctx.device).float()) for l, v in m.items() if l != "_meta"})
    print(f"[mp1_alens] {paths} w={w} ALENS_BASE={mode}", flush=True)
    return MP1(ctx.JPP, maps, w, mode)
