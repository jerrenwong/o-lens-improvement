"""o8hb: scripts/o8/o8_arscore.py `spans` with several cells of one layer per AR forward (right padding, causal AR).
usage: hb_arscore.py <acts.pt> <out.jsonl> <in.jsonl> [follow]   follow = keep reading the growing input until its
cells file count is reached: pass the expected number of cells."""
import json, os, sys, time
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8")
import o8_lib
from o8_lib import olens, SNAP
torch.set_grad_enabled(False)
acts = torch.load(sys.argv[1], map_location="cpu"); outp, inp = sys.argv[2:4]
want = int(sys.argv[4]) if len(sys.argv) > 4 else 0
ar = olens.load_ar(f"{SNAP}/ar/model.safetensors", device="cuda")
done = set()
if os.path.exists(outp):
    done = {(r["key"], r["layer"], r["seed"]) for r in map(json.loads, open(outp))}
f = open(outp, "a"); t0 = time.time()
while True:
    raw = open(inp).read(); raw = raw[:raw.rfind("\n") + 1]
    rows = [r for r in map(json.loads, raw.split("\n")[:-1]) if (r["key"], r["layer"], r["seed"]) not in done]
    for L in sorted({r["layer"] for r in rows}):
        rl = [r for r in rows if r["layer"] == L]
        for i in range(0, len(rl), 16):
            b = rl[i:i + 16]
            D = o8_lib.ar_many(ar, [s for r in b for s in r["spans"]], L, bs=256)
            for j, r in enumerate(b):
                r["scores"] = o8_lib.cos_scores(D[16 * j:16 * j + 16], acts[r["key"]][L]).tolist()
                f.write(json.dumps(r, ensure_ascii=False) + "\n"); done.add((r["key"], L, r["seed"]))
            f.flush()
    print("scored", len(done), f"{time.time() - t0:.0f}s", flush=True)
    if len(done) >= want:
        break
    time.sleep(15)
print("SPANS DONE", len(done), flush=True)
