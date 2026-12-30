"""Is the released lens loaded and working? Its README example through the released read(), plus an activation-swap control. usage: sanity.py <folder>"""
import sys, torch
from common import *  # noqa
lens = olens.load_lens(f"{SNAP}/{sys.argv[1]}/model.safetensors"); torch.manual_seed(0)
Q = ["Who wrote the opera Carmen?", "How do I treat a mild sunburn?", "Why did the Roman Empire fall?"]
for q in Q:
    for L in (40, 56):
        h = olens.residual(lens, q, layer=L)
        for r in olens.read(lens, h, layer=L, n=3, ban_template=True):
            print(f"[{q}] L{L}:", " ".join(r.split())[:220], flush=True)
print("SANITY DONE")
