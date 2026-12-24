"""o8hb: scripts/o8/o8_pool.py for several cells files in one process (same read_many, same seed formula per file). A last batch
that is not full is filled with repeated keys whose spans are thrown away, so every call has one shape (no recompilation).
usage: hb_pool.py <out jsonl> <items per call> <cells json> [cells json ...]"""
import json, os, sys, time
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
import o8_lib
from o8_lib import olens, SNAP
out_p, B = sys.argv[1], int(sys.argv[2])
done = set()
if os.path.exists(out_p):
    done = {(r["key"], r["layer"], r["seed"]) for r in map(json.loads, open(out_p))}
lens = olens.load_lens(f"{SNAP}/lens_rl_step600/model.safetensors", device="cuda")
t0 = time.time()
for cp in sys.argv[3:]:
    C = json.load(open(cp)); acts = torch.load(C["acts"], map_location="cpu"); keys = C["keys"]
    f = open(out_p, "a")
    for seed in C["seeds"]:
        for layer in C["layers"]:
            for bi in range(0, len(keys), B):
                batch = keys[bi:bi + B]
                if all((k, layer, seed) in done for k in batch):
                    continue
                torch.manual_seed(1000003 * seed + 1009 * layer + bi // B)
                full = batch + keys[:B - len(batch)]
                spans = o8_lib.read_many(lens, torch.stack([acts[k][layer].float() for k in full]), layer, n=16)
                for k, sp in zip(batch, spans):
                    f.write(json.dumps({"key": k, "layer": layer, "seed": seed, "spans": sp}, ensure_ascii=False) + "\n")
                f.flush()
                print(f"{cp.rsplit('/', 1)[1]} seed {seed} L{layer} batch {bi // B} ({len(batch)}) {time.time() - t0:.0f}s", flush=True)
    f.close(); print("DONE", cp, flush=True)
print("POOL DONE", flush=True)
