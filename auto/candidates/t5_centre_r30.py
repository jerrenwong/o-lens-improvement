"""t5_centre.py restricted to the 30 reading items of runs/x1/reading_items.json (for scripts/x1/x1_reading_dump.py):
rows of h are those items in file order; the EARLIER means are picked by (task, item name). Same env as t5_centre.py.
The other-prompt control is not supported here (its partner rows differ)."""
import json
import sys
from pathlib import Path

import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import t5_centre  # noqa: E402

R = "/workspace/o-lens-improvement"


class Lens(t5_centre.Lens):
    def __init__(self, ctx):
        super().__init__(ctx)
        assert self.ctrl != "other"
        items = json.load(open(f"{R}/runs/x1/reading_items.json"))["items"]
        pos = {tuple(k): i for i, k in enumerate(self.D["keys"])}
        sel = torch.tensor([pos[(it["task"], it["name"])] for it in items])
        D = dict(self.D)
        D["keys"] = [self.D["keys"][i] for i in sel]
        D["mJ"] = {l: v[sel] for l, v in self.D["mJ"].items()}
        D["mA"] = {l: v[sel] for l, v in self.D["mA"].items()}
        D["n"] = self.D["n"][sel]
        self.D, self.ok = D, (D["n"] >= 2).to(ctx.device)


def build(ctx):
    return Lens(ctx)
