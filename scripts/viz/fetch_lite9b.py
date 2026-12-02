"""Fetch only what the --lite scorer needs for Qwen/Qwen3.5-9B onto the CPU hub (no GPU pod, no full download).

    python3 scripts/viz/fetch_lite9b.py [--out .hf27/cpu9b]

Writes <out>/: config.json, tokenizer files, model.safetensors.index.json (both keys -> lite.safetensors) and
lite.safetensors holding ONLY lm_head.weight and model.language_model.norm.weight, read from the pinned revision's
shards with HTTP range requests (about 2 GB instead of 19 GB). Tensors are copied byte for byte (same dtype/shape).
scripts/viz/qual_cpu.py points scripts/perf1/lite_model.py at this folder. Public model: no token, no paid call.
"""
import argparse
import json
import os
import struct
import urllib.request

REPO, REV = "Qwen/Qwen3.5-9B", "c202236235762e1c871ad0ccb60c8ee5ba337b9a"
WANT = ("lm_head.weight", "model.language_model.norm.weight")
FILES = ("config.json", "tokenizer.json", "tokenizer_config.json", "vocab.json", "merges.txt", "chat_template.jinja")
ap = argparse.ArgumentParser()
ap.add_argument("--out", default="/workspace/o-lens-improvement/.hf27/cpu9b")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)


def url(fn):
    return f"https://huggingface.co/{REPO}/resolve/{REV}/{fn}"


def get(fn, lo=None, hi=None):
    req = urllib.request.Request(url(fn), headers={"User-Agent": "lite-fetch"})
    if lo is not None:
        req.add_header("Range", f"bytes={lo}-{hi}")
    return urllib.request.urlopen(req, timeout=120)


for fn in FILES:
    with open(os.path.join(a.out, fn), "wb") as f:
        f.write(get(fn).read())
index = json.loads(get("model.safetensors.index.json").read())["weight_map"]
hdrs, plan = {}, []
for key in WANT:
    shard = index[key]
    if shard not in hdrs:
        n = struct.unpack("<Q", get(shard, 0, 7).read())[0]
        hdrs[shard] = (n, json.loads(get(shard, 8, 8 + n - 1).read()))
    n, h = hdrs[shard]
    s, e = h[key]["data_offsets"]
    plan.append((key, shard, 8 + n + s, 8 + n + e, h[key]))
meta, off = {}, 0
for key, _shard, lo, hi, info in plan:
    meta[key] = dict(dtype=info["dtype"], shape=info["shape"], data_offsets=[off, off + hi - lo])
    off += hi - lo
hb = json.dumps(meta, separators=(",", ":")).encode()
hb += b" " * (-len(hb) % 8)
dst = os.path.join(a.out, "lite.safetensors")
with open(dst, "wb") as f:  # in place (network fs)
    f.write(struct.pack("<Q", len(hb)) + hb)
    for key, shard, lo, hi, _ in plan:
        r, got = get(shard, lo, hi - 1), 0
        while True:
            b = r.read(1 << 24)
            if not b:
                break
            f.write(b)
            got += len(b)
        assert got == hi - lo, (key, got, hi - lo)
        print(key, got, "bytes", flush=True)
with open(os.path.join(a.out, "model.safetensors.index.json"), "w") as f:
    json.dump({"metadata": {"source": f"{REPO}@{REV}, two tensors only"}, "weight_map": {k: "lite.safetensors" for k in WANT}}, f)
print("wrote", a.out)
