"""o10 copy of o9's script (own checkpoints). o9: WorkspaceBench prose readouts (one sample per cell, `prose1`) from the stored activations. Fast subset, layers 40/44/48/56.
wsb_gen.py <arm> <ckpt|inverter|rl600|p3> <max_new> <min_new> [--limit N]  -> .hf27/wsb/readouts/<arm>/<family>.jsonl + sidecar"""
import json, os, sys, time
from types import SimpleNamespace  # noqa: F401
import torch
from safetensors.torch import load_file
from common import *  # noqa
from o8_lib import read_many
W = f"{R}/.hf27/wsb"
sys.path.append(f"{W}/src/workspace-bench-main/src"); sys.path.append(f"{W}/hub_env/site")
from wsbench import fast as fast_mod, readplan, reads as reads_mod  # noqa: E402
from wsbench.produce import store  # noqa: E402
from wsbench.produce.backend import DEFAULT_REVISION  # noqa: E402
from wsbench.readouts import sidecar_path, write_sidecar  # noqa: E402
arm, ck, MX, MN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
FAMS = ["association_hard", "poetry", "buggy_code", "relational_multihop", "role_bound_association", "conjunctive_association", "wrong_intermediate", "multi_concept_directed_modulation", "model_multihop"]
if "--fams" in sys.argv: FAMS = sys.argv[sys.argv.index("--fams") + 1].split(",")
LAY = [40, 44, 48, 56]; B = 96; out = f"{W}/readouts/{arm}"; os.makedirs(out, exist_ok=True)
torch.set_grad_enabled(False)
lens = olens.load_lens(f"{SNAP}/{dict(rl150='lens_rl_step150', rl600='lens_rl_step600', p3='p3_bullets_rl_step150').get(ck, 'inverter')}/model.safetensors")
if ck not in ("inverter", "rl150", "rl600", "p3"):
    sd = load_file(f"{R}/.hf27/o10/ckpt/{ck}.safetensors"); P = dict(lens.named_parameters()); assert set(sd) == {n for n in P if "lora_" in n}
    for n, v in sd.items():
        P[n].data.copy_(v)
olens.BAN_MIN_NEW = MN; tok = lens.tok; t0 = time.time(); n = 0
w = store.Store(f"{W}/store", DEFAULT_REVISION, "fp32")
for fam in FAMS:
    p = f"{out}/{fam}.jsonl"; sc = sidecar_path(p)
    if os.path.exists(sc) and not lim:
        continue
    specs = readplan.plan(fam, reads="full", fast=True); specs = specs[:lim] if lim else specs
    loc = {s.id: store.locate(s, tok) for s in specs}; have = w.has(fam, {i: at.key for i, at in loc.items()}); got = [s for s in specs if s.id in have]
    cells, _ = store.cells_for(w, fam, got, tok, pull=None, backend=None); cells = [c for c in cells if c.layer in LAY]; rows = [None] * len(cells)
    for L in LAY:
        ix = [i for i, c in enumerate(cells) if c.layer == L]
        for s in range(0, len(ix), B):
            b = ix[s:s + B]; torch.manual_seed(1009 * L + s)
            for i, sp in zip(b, read_many(lens, torch.stack([cells[i].h.float() for i in b]), L, n=1, max_new=MX)):
                c = cells[i]; rows[i] = dict(id=c.id, layer=c.layer, pos=c.pos, token=c.token, samples=sp)
            n += len(b)
        print(fam, L, n, f"{time.time() - t0:.0f}s", flush=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    write_sidecar(p, reads="full", sampling="prose1", reader="olens", arm=arm, layers=LAY, fast=fast_mod.VERSION, plan_sha=reads_mod.fast_plan_sha(fam), max_new=MX, min_new=MN, limit=lim or None)
    print(fam, "items", len(got), "of", len(specs), "cells", len(cells), rows[0]["samples"], flush=True)
print("WSB DONE", arm, n, time.time() - t0, flush=True)
