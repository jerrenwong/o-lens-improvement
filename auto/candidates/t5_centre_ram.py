"""t5 (RAM fast-path copy of t5_centre.py: env T5_AMAP overrides the A-lens map path) (runs/t5/SPEC.md): read-time centring on the held-out split. Rows of h are bench.index("held-out") in order;
EARLIER means precomputed by scripts/t5/t5_prepA.py (.hf27/t5/meansA.pt, same row order).
env T5_ARM 1|2|3|4, T5_ALPHA (float), T5_CTRL none|other|dsmean|random, T5_MEANS (default .hf27/t5/meansA.pt)."""
import os
import sys

import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/t5")
from t5_lib import AMAP, LAY, apply_arm, derangement, rand_dirs  # noqa: E402

sys.path.insert(0, f"{R}/scripts/ph1")
from ph1_common import emap, load_map, unit  # noqa: E402


class Lens:
    def __init__(self, ctx):
        self.arm = int(os.environ["T5_ARM"]); self.alpha = float(os.environ["T5_ALPHA"])
        self.ctrl = os.environ.get("T5_CTRL", "none")
        D = torch.load(os.environ.get("T5_MEANS", f"{R}/.hf27/t5/meansA.pt"), weights_only=False)
        self.D, self.dev, self.JPP = D, ctx.device, ctx.JPP
        self.mp = load_map(os.environ.get("T5_AMAP", AMAP), LAY)
        self.ok = (D["n"] >= 2).to(ctx.device)
        self.other = derangement(self.ok.tolist(), 0)
        self.ds = {**{("J", l): v for l, v in D["dsJ"].items()}, **{("A", l): v for l, v in D["dsA"].items()}}
        self.rd = rand_dirs(self.JPP[LAY[0]].shape[0], 0)
        print(f"[t5] arm {self.arm} alpha {self.alpha} ctrl {self.ctrl}; rows {len(D['keys'])}; "
              f"not centred (< 2 earlier tokens) {int((~self.ok).sum())}; min check cos {min(D['check_cos']):.5f}", flush=True)

    def transport(self, h, layer, resid_all=None):
        D = self.D
        assert h.shape[0] == len(D["keys"]), (h.shape, len(D["keys"]))
        hJ = unit(h @ self.JPP[layer].T)
        m = emap(self.mp, h, layer)
        hA = unit(unit(m) + unit(m))
        return apply_arm(self.arm, self.alpha, self.ctrl, hJ, hA, D["mJ"][layer].to(h), D["mA"][layer].to(h), self.ok,
                         other=self.other, ds=self.ds, rdir=self.rd, layer=layer)


def build(ctx):
    return Lens(ctx)
