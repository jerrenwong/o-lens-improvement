# One-time confirmation: half B of the 27B two-hop pairs (written before any half-B output)

Half B of probes/twohop_pairs_v1_27b.json (139 pairs, 278 prompts, format v2) has not been read by any lens or reader.
It is read once, with the settings below. Code: scripts/o8hb/. No setting, layer, k, span count or hit rule is chosen on half B.

## Same as half A (runs/o8/SPEC.md, two-hop part; scripts/o8)

Released O-lens (agu18dec/final_olens, lens_rl_step600; scorer = its AR), Qwen/Qwen3.6-27B at 6a9e13bd; read() settings as
released, template ban on; 16 spans per (prompt, position, layer, seed), ranked by AR score; read positions = last token of the
descriptor and last token of the prompt; hit = a bridge's scorable word group named in a span (o8_name.py); a prompt is dropped
at a position when the model's top-1 next token is in the word group of either bridge; gap (P1) = needed - associated,
mean over prompts; 95% interval = bootstrap over subjects, 2,000 resamples, seed 0. Seeds 0, 1, 2 for both samplers.

## Confirmatory statistics (fixed)

- C1. O-lens, top span (k = 1), any of layers 40/48/56, end of descriptor: needed, associated, gap.
- C2. The same at the last token.
- C3. Text-only control (plain 27B continues the prompt cut at the read position, 16 samples x 3 seeds): needed, associated and gap
  per span (hits / 16) and pooled over the 16 spans, both positions; and O-lens minus text-only on the per-span rate of naming
  the needed person. O-lens per-span rate = hits / 16 of the unranked spans, averaged over the three layers and seeds
  (one read at a time, no choice of layer); paired by prompt, same bootstrap.
- C4. Token lenses, top-10, any of 40/48/56, both positions: J++, A-lens, J++ + A-lens: needed, associated, gap.

Everything else (other k, single layers, O-lens minus text-only on the gap, pooled A + B, strict pairs) is descriptive.
Wording: "interval above 0" / "interval includes 0", no other verdict.

## What differs from half A

- Layers 36 and 44 are not read (every statistic above uses 40/48/56; half A's 5-layer rows have no half-B counterpart).
- Batching: O-lens 24 activations per generate call (half A: 1), so torch seeds are the same formula but the random draws are laid
  out differently. Text-only: prompts of exactly equal length share a call and the 3 seeds are 3 x 16 independent rows
  of that call (half A: one call per prompt and seed). AR scoring: 16 cells per call. No padding in either sampler.
- Hardware 2x H200 instead of H100.

## Gate on half A (before this file was committed)

- scripts/o8hb/hb_tables.py on the stored half-A files returns the published half-A numbers exactly (12 of 12 rows, n and intervals).
- Base-model pass redone on all of half A: next-token groups equal in 510 / 516; activations cosine > .99 in 512 / 516 cells (one at
  .57, tp-0369 A, last token); token-lens ranks identical in 2,170 / 9,288, median change 1.3%, top-10 membership equal in
  9,262 / 9,288 (bf16 numerics on another GPU). Re-run gaps stay within .008 of the stored ones, but J++ at the
  descriptor moves from +.012 [-.004, +.027] to +.016 [+.004, +.031]: that interval sits on the edge of 0.
- O-lens replay, layer 40, seed 0, first 20 cells, batch 1: 218 / 320 spans identical, 288 / 320 share their first 40 characters; no
  empty spans, no template tokens; per-span naming at the descriptor .806 / .169, as stored (.806 / .169).
- O-lens batched path (20 activations per call), 10 half-A pairs (20 prompts, 40 cells per layer), seed 0, layers 40/48/56: per-span naming
  needed / associated against the range of the three stored seeds: descriptor L40 .766 / .087 (stored .756-.797 / .062-.097),
  L48 .766 / .084 (.744-.756 / .100-.113), L56 .816 / .050 (.825-.828 / .059-.069); last token L40 .047 / .003 (.031-.041 / .003-.009),
  L48 .144 / .013 (.144-.175 / .000-.013), L56 .388 / .006 (.394-.416 / .000-.009). The largest distance outside the stored range is .016 (L48 descriptor, associated).
- Speed: about 13 s per 20 cells, so the half-B pool (5,004 cells) is estimated at 50-55 minutes: 3 seeds are kept.
- The text-only batching is checked on the first 20 half-A pairs before the half-B text pool is generated (reported with the results).
