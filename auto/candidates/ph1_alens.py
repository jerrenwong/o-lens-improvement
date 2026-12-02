"""ph1 (experiment 3): position-specific A-lens = a linear map trained on single uncentred activations h_p with the
passage-CENTRED answer target of position p (scripts/ph1/ph1_fit.py; w9 map format). Same lens family as q2_alens:
    ALENS_BASE none -> a(h) = unit(map(h));   JPP -> unit(J++ h) + lam * a(h);   JPP0 -> unit(J++ h)
Env PH1_MAP   map file path, or a stem looked up in .hf27/ph1/maps ("<tag>" -> 9b / 2b / 27b), e.g. "<tag>_ph1c"
    PH1_LAM   fixed lam (no search). Needed where ctx.fit is None (scripts/w27/w27_make_readouts.py --lens custom,
              WorkspaceBench). Unset -> the frozen lam search of alens.py on the fit split (via q2_alens.build).
.parts(h, l) -> (base, a, lam) so w27_make_readouts.py --center can also centre this lens at read time."""
import os
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
R = "/workspace/o-lens-improvement"
TAG = {2048: "2b", 4096: "9b", 5120: "27b", 64: "tiny"}


def unit(x):
    return x / x.pow(2).mean(-1, keepdim=True).sqrt().clamp_min(1e-8)


def resolve(name, tag):
    name = name.strip().replace("<tag>", tag)
    if os.path.exists(name):
        return name
    p = f"{R}/.hf27/ph1/maps/{name}" + ("" if name.endswith(".pt") else ".pt")
    if os.path.exists(p):
        return p
    raise FileNotFoundError(name)


class PH1:
    def __init__(self, JPP, maps, mode, lam):
        self.JPP, self.maps, self.mode, self.lam = JPP, maps, mode, lam

    def parts(self, h, layer):
        mx, W, my = self.maps[layer]
        a = unit((h - mx) @ W + my)
        if self.mode == "none":
            return torch.zeros_like(a), a, 1.0
        base = unit(h @ self.JPP[layer].T.to(h))
        return base, a, (0.0 if self.mode == "JPP0" else self.lam)

    def transport(self, h, layer, resid_all=None):
        base, a, lam = self.parts(h, layer)
        return base + lam * a


def build(ctx):
    path = resolve(os.environ["PH1_MAP"], TAG.get(ctx.model.d_model, "9b"))
    mode = os.environ.get("ALENS_BASE", "JPP")
    lam = os.environ.get("PH1_LAM")
    if lam is None and getattr(ctx, "fit", None) is not None and mode != "JPP0":
        os.environ["Q2_MAPS"] = path
        import q2_alens
        print(f"[ph1_alens] {path} via q2_alens (ALENS_BASE={mode}, lam search on the fit split)", flush=True)
        return q2_alens.build(ctx)
    m = torch.load(path, map_location="cpu")
    maps = {int(l): (v["mx"].to(ctx.device).float(), v["W"].to(ctx.device).float() * v["scale"],
                     v["my"].to(ctx.device).float()) for l, v in m.items() if l != "_meta"}
    lam = float(lam if lam is not None else 0.5)
    print(f"[ph1_alens] {path} ALENS_BASE={mode} fixed lam={lam} layers={sorted(maps)}", flush=True)
    return PH1(ctx.JPP, maps, mode, lam)
