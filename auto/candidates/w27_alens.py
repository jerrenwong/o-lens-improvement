"""w27: Qwen3.6-27B A-lens arms for WorkspaceBench (scripts/wsb/make_readouts.py --lens custom, or
scripts/w27/w27_make_readouts.py which adds the A4 per-item centring).
Map files (scripts/w27/w27_fit.py, w9 format: per layer mx, W/scale, scale, my): map(h) = (h - mx) W + my.
Env W27_MAP   path of the map file
    W27_MODE  add   -> unit(J++ h) + lam * unit(map(h))           (A1, A3: plain J++ + A-lens, U question only)
              delta -> unit(J++ h) + map(h)                       (A2: map = D, c trained on top of frozen J++)
    W27_LAM   lam for "add" (default 0.5)
unit(x) = x / RMS(x). .parts(h, l) -> (base, a) with v = base + lam * a (used by the A4 centring)."""
import os

import torch


def unit(x):
    return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)


class W27:
    def __init__(self, JPP, maps, mode, lam):
        self.JPP, self.maps, self.mode, self.lam = JPP, maps, mode, lam

    def emap(self, h, l):
        mx, W, my = self.maps[l]
        return (h - mx) @ W + my

    def parts(self, h, layer):
        base = unit(h @ self.JPP[layer].T.to(h))
        a = self.emap(h, layer)
        if self.mode == "add":
            return base, unit(a), self.lam
        return base, a, 1.0

    def transport(self, h, layer, resid_all=None):
        base, a, lam = self.parts(h, layer)
        return base + lam * a


def build(ctx):
    path = os.environ["W27_MAP"]
    mode = os.environ.get("W27_MODE", "add")
    lam = float(os.environ.get("W27_LAM", "0.5"))
    m = torch.load(path, map_location="cpu")
    # w9 format (mx, W/scale, scale, my) or the d2 onjpp format (mx, D/scale, scale, c): out = (h - mx) W + my
    maps = {int(l): (v["mx"].to(ctx.device).float(), v["W" if "W" in v else "D"].to(ctx.device).float() * v["scale"],
                     v["my" if "my" in v else "c"].to(ctx.device).float())
            for l, v in m.items() if l != "_meta" and int(l) in ctx.readout_layers}
    assert set(ctx.readout_layers) <= set(maps), f"map {path} lacks layers {set(ctx.readout_layers) - set(maps)}"
    print(f"[w27_alens] {path} mode={mode} lam={lam} layers={sorted(maps)}", flush=True)
    return W27(ctx.JPP, maps, mode, lam)
