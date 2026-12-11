"""t5 set A prep (GPU pod, full 9B model). For every held-out benchmark row (order = Bench.index("held-out")):
forward the item prompt (jpp_cli tokenisation, as scripts/bench_cache.py), EARLIER means of the J and A terms at its
readout position. Also the dataset mean (pool validation ids 0..1999, prefix tokens index >= 3).
Out .hf27/t5/meansA.pt {keys, mJ, mA, n, check_cos, dsJ, dsA}. Run from /root/jpp_lens (eval data by relative path)."""
import json
import os
import sys

import torch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t5_lib import LAY, M9, R, Terms, earlier_means, fwd_all  # noqa: E402

os.chdir("/root/jpp_lens")
sys.path.insert(0, "/root/jpp_lens/scripts")
from lens_evals.readout_evals import readout_evals as re_mod  # noqa: E402
from lens_evals.readout_evals.readout_eval_items import load_readout_eval_items  # noqa: E402
from olens.readout import Bench  # noqa: E402
from ph1_common import load_model, log  # noqa: E402

torch.set_grad_enabled(False)
model = load_model(M9)
T = Terms()
bd = torch.load(f"{R}/artifacts/bench/qwen3.5-9b.pt", map_location="cpu", weights_only=True)
msl = int(bd.get("max_seq_len", 512))
bench = Bench.load(f"{R}/artifacts/bench/qwen3.5-9b.pt")
idx = bench.index("held-out")
items = {(it.eval_slug, it.name): it for it in load_readout_eval_items()}
keys, mJ, mA, n, cos = [], {l: [] for l in LAY}, {l: [] for l in LAY}, [], []
for k, i in enumerate(idx):
    key = (bench.eval_slugs[i], bench.item_names[i])
    ro = re_mod._item_readout_and_candidates(model, items[key], msl)
    ids = ro.input_ids_Int_1S[0].tolist()
    p = int(ro.readout_position)
    assert bench.readout_positions is None or bench.readout_positions[i] == p
    H = fwd_all(model, ids)
    e = earlier_means(T, H, [p])
    for l in LAY:
        mJ[l].append(e["mJ"][l][0].cpu()); mA[l].append(e["mA"][l][0].cpu())
    n.append(int(e["n"][0]))
    cos.append(min(float(torch.nn.functional.cosine_similarity(H[l][p].cpu(), bench.resid[l][i], dim=0)) for l in LAY))
    keys.append(key)
    if k % 50 == 0:
        log(f"item {k}/{len(idx)} p={p} n_earlier={n[-1]} cos={cos[-1]:.5f}")
log(f"min cos with bench resid {min(cos):.5f}; items with < 2 earlier tokens {sum(x < 2 for x in n)}")

pool = json.load(open(f"{R}/runs/x1/pool_100k.json"))[:2000]
sJ = {l: 0 for l in LAY}; sA = {l: 0 for l in LAY}; cnt = 0
for ex in pool:
    H = fwd_all(model, ex["prefix_ids"])
    for l in LAY:
        sJ[l] = sJ[l] + T.J(H[l][3:], l).sum(0); sA[l] = sA[l] + T.A(H[l][3:], l).sum(0)
    cnt += len(ex["prefix_ids"]) - 3
dsJ = {l: (sJ[l] / cnt).cpu() for l in LAY}; dsA = {l: (sA[l] / cnt).cpu() for l in LAY}
log(f"dataset mean over {cnt} tokens of {len(pool)} validation prefixes")
with open(f"{R}/.hf27/t5/meansA.pt", "wb") as f:
    torch.save(dict(keys=keys, mJ={l: torch.stack(v) for l, v in mJ.items()}, mA={l: torch.stack(v) for l, v in mA.items()},
                    n=torch.tensor(n), check_cos=cos, dsJ=dsJ, dsA=dsA, ds_tokens=cnt), f)
log("saved .hf27/t5/meansA.pt")
