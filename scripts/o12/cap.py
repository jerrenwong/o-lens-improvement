"""True residuals. cap.py <shard> <n>: one forward per reply (its cuts are prefixes of one another), 4 layers per cut -> /dev/shm/o10/vec_<shard>.pt"""
import sys, time
import torch
from common import *  # noqa
sh, n = int(sys.argv[1]), int(sys.argv[2]); S = "/dev/shm/o12"; torch.set_grad_enabled(False)
rows = torch.load(f"{S}/rows.pt"); G = {}
for i, r in enumerate(rows):
    G.setdefault(r["h"], []).append(i)
gs = [v for k, v in sorted(G.items())][sh::n]; gs.sort(key=lambda v: max(len(rows[i]["ids"]) for i in v))
lm = olens._base("cuda").eval(); bl = olens._blocks(lm); cur = {}; t0 = time.time()
def hook(L):
    def f(m, i, o):
        h = o[0] if isinstance(o, tuple) else o
        q = cur["need"].get(L)
        if q:
            bb, pp, ro, jj = map(list, zip(*q)); V[ro, jj] = h[bb, pp].half().cpu()
    return f
for L in range(64):
    bl[L].register_forward_hook(hook(L))
mine = [i for v in gs for i in v]; pos = {i: k for k, i in enumerate(mine)}; NL = 12; V = torch.zeros(len(mine), NL, 5120, dtype=torch.float16)   # unused layer slots (non-AR rows) stay zero
s = 0
while s < len(gs):
    e = s; m = 0
    while e < len(gs) and e - s < 64:
        l = max(len(rows[i]["ids"]) for i in gs[e])
        if (e - s + 1) * max(m, l) > 24000: break
        m = max(m, l); e += 1
    b = gs[s:e]; x = torch.full((len(b), m), 0); need = {}
    for k, v in enumerate(b):
        long = max(v, key=lambda i: len(rows[i]["ids"])); ids = rows[long]["ids"]; x[k, :len(ids)] = torch.tensor(ids)
        for i in v:
            q = rows[i]["ids"]; assert ids[:len(q)] == q
            for j, L in enumerate(rows[i]["layers"]):
                need.setdefault(L, []).append((k, len(q) - 1, pos[i], j))
    cur["need"] = need; lm.model(input_ids=x.cuda(), use_cache=False); s = e
    if s % 640 < 64: print(s, len(gs), f"{time.time() - t0:.0f}s", flush=True)
used = torch.tensor([[j < len(rows[i]["layers"]) for j in range(NL)] for i in mine]); assert all(bool(((V[a:a+4096].float().norm(dim=-1) > 0) == used[a:a+4096]).all()) and bool(torch.isfinite(V[a:a+4096]).all()) for a in range(0, len(V), 4096))
torch.save(dict(rows=mine, vec=V), f"{S}/vec_{sh}.pt"); print("CAP DONE", len(mine), time.time() - t0, flush=True)
