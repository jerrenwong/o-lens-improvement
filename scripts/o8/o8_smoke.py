"""o8 step 1 smoke test: lens on cuda:1, AR on cuda:2; 3 reads (n=16, template ban on); timings, memory,
batched AR == olens.ar_direction. -> runs/o8/smoke.json"""
import json, sys, time
import torch
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8"); sys.path.insert(0, "/workspace/o-lens-improvement/src")
import o8_lib
from o8_lib import olens, SNAP
from olens.readout import Bench

R = "/workspace/o-lens-improvement"
out = {}
t = time.time(); lens = olens.load_lens(f"{SNAP}/lens_rl_step600/model.safetensors", device="cuda:1")
out["load_lens_s"] = time.time() - t; out["mem_lens_gb"] = torch.cuda.memory_allocated(1) / 1e9
t = time.time(); ar = olens.load_ar(f"{SNAP}/ar/model.safetensors", device="cuda:2")
out["load_ar_s"] = time.time() - t; out["mem_ar_gb"] = torch.cuda.memory_allocated(2) / 1e9
print(out, flush=True)
b = Bench.load(f"{R}/artifacts/bench/qwen3.6-27b.pt")
key = {(e, n): i for i, (e, n) in enumerate(zip(b.eval_slugs, b.item_names))}
cases = [("chat: Who wrote the opera Carmen?", 44, olens.residual(lens, "Who wrote the opera Carmen?", layer=44).cpu())]
for e, n in [("multihop", "mars-color"), ("association", "underwater")]:
    i = key.get((e, n))
    if i is None:
        i = [j for j in b.index("held-out") if b.eval_slugs[j] == e][0]
    cases.append((f"bench {b.eval_slugs[i]}/{b.item_names[i]} {list(b.candidates[i])}", 44, b.resid[44][i]))
res = []
for name, L, h in cases:
    torch.manual_seed(0)
    torch.cuda.synchronize(1); t = time.time()
    spans = o8_lib.read_many(lens, h[None], L, n=16)[0]
    torch.cuda.synchronize(1); tr = time.time() - t
    t = time.time(); D = o8_lib.ar_many(ar, spans, L); sc = o8_lib.cos_scores(D, h).tolist(); ta = time.time() - t
    single = [float(torch.cosine_similarity(olens.ar_direction(ar, s, L), h.float().to(D.device), dim=0)) for s in spans[:4]]
    order = sorted(range(16), key=lambda j: -sc[j])
    res.append(dict(case=name, layer=L, read_s=tr, ar_s=ta, max_abs_batched_vs_single=max(abs(a - b_) for a, b_ in zip(sc[:4], single)),
                    spans=[dict(score=sc[j], text=spans[j]) for j in order]))
    print(f"== {name} L{L} read {tr:.1f}s ar {ta:.2f}s diff {res[-1]['max_abs_batched_vs_single']:.2e}", flush=True)
    for j in order[:4]:
        print(f"  {sc[j]:.3f} | {spans[j][:300]!r}", flush=True)
# throughput of a 4-vector batch (64 rows)
for m in (4, 8):
    H = torch.stack([cases[j % 3][2] for j in range(m)])
    torch.cuda.synchronize(1); t = time.time(); o8_lib.read_many(lens, H, 44, n=16); torch.cuda.synchronize(1)
    out[f"read_{m}x16_s"] = time.time() - t; print(m, out[f"read_{m}x16_s"], flush=True)
out["peak_lens_gb"] = torch.cuda.max_memory_allocated(1) / 1e9; out["peak_ar_gb"] = torch.cuda.max_memory_allocated(2) / 1e9
out["cases"] = res
print({k: v for k, v in out.items() if k != "cases"}, flush=True)
json.dump(out, open(f"{R}/runs/o8/smoke.json", "w"), indent=1, ensure_ascii=False)
print("SMOKE DONE")
