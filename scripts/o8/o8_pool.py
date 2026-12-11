"""o8 span generation (pod; lens on the visible GPU). Cells = (key, layer, seed); 16 sampled readouts each.
usage: o8_pool.py <cells json> <out jsonl> <part> <nparts> [items per generate call, default 8]
cells json = {"layers": [...], "seeds": [...], "items": [{"key": str, "layer_vecs": path-free index}], "acts": path to
  a torch file {key: {layer: fp16 [5120]}}}. Resumable: cells already in <out jsonl> are skipped.
Sampling: the released read() settings (temperature 1, top-p 1, up to 128 new tokens) with the template ban on;
torch seed = 1000003*seed + 1009*layer + batch index within (layer, seed) of this part."""
import json, os, sys, time
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
import o8_lib
from o8_lib import olens, SNAP

cells_p, out_p, part, nparts = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
B = int(sys.argv[5]) if len(sys.argv) > 5 else 8
C = json.load(open(cells_p))
acts = torch.load(C["acts"], map_location="cpu")
keys = [k for j, k in enumerate(C["keys"]) if j % nparts == part]
done = set()
if os.path.exists(out_p):
    for line in open(out_p):
        r = json.loads(line); done.add((r["key"], r["layer"], r["seed"]))
lens = olens.load_lens(f"{SNAP}/lens_rl_step600/model.safetensors", device="cuda")
f = open(out_p, "a")
t0 = time.time(); nb = 0
for seed in C["seeds"]:
    for layer in C["layers"]:
        todo = [k for k in keys if (k, layer, seed) not in done]
        for bi in range(0, len(keys), B):
            batch = [k for k in keys[bi:bi + B] if k in set(todo)]
            if not batch:
                continue
            torch.manual_seed(1000003 * seed + 1009 * layer + bi // B)
            H = torch.stack([acts[k][layer].float() for k in batch])
            spans = o8_lib.read_many(lens, H, layer, n=16)
            for k, sp in zip(batch, spans):
                f.write(json.dumps({"key": k, "layer": layer, "seed": seed, "spans": sp}, ensure_ascii=False) + "\n")
            f.flush(); nb += 1
            print(f"seed {seed} L{layer} batch {bi // B} ({len(batch)}) {time.time() - t0:.0f}s", flush=True)
print("POOL DONE", flush=True)
