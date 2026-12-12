# Task 8, step 3: pool size and sampling variety for read-time selection by a token lens (pre-specified)

Written 2026-12-12 BEFORE any step 3 result was computed. Code: scripts/o8d/. Data: .hf27/o8d/. Builds on runs/o8/SPEC.md and
SPEC2.md: items, concepts, naming rule, words, stop list, M1, M2, S0/S1/S4/S6, guessable flags, paired bootstrap all unchanged.
Nothing is tuned on benchmark items; dev and test both reported. No verdict thresholds.

## Common
- Rules: S0 random order; S1 AR score (released); S4 support with J++ + A-lens (jpp+A); S6 oracle (upper bound, not a recipe).
  Ties broken by AR score, then span index (SPEC2).
- Measures: M1 (first 10 content words, PRIMARY) and M2 k = 4 (named in the top 4 spans).
- Layer sets: best of 40/48/56 (per concept, any layer; each layer its own read) and layer 56 alone.
- Subsets: all items, dev, test, not guessable, primary = not guessable AND task in {association, multilingual} (mean of the two tasks).
- Aggregation: item score = share of concepts named; mean within task; unweighted mean over tasks (SPEC2).
- Support ranks: o8b_formranks.py (unchanged code, CPU fp32) for every word form of every pool.

## A. Pool size (no GPU; existing pool .hf27/o8/pool_bench_scored.jsonl, 3 seeds x 16 = 48 spans per item x layer)
- n in {4, 8, 16, 32, 48}. Per item and layer, 50 draws: draw d takes a random n-subset of the 48 spans
  (numpy default_rng(0), one draw sequence over items x layers x draws in a fixed order); for S0 a random order of the subset from
  the same generator. Each rule orders the subset; measures computed; best-of-layers per draw (layers drawn independently);
  item score = mean over the 50 draws. n = 48: the subset is the whole pool.
- Rows: rule x n; columns M1 and M2 k=4 on all / dev / test / not guessable / primary, best of 40/48/56 and L56.
- Paired bootstrap (SPEC2 scheme: items resampled within task, 5,000 draws, default_rng(0)): S4 n=48 minus S4 n=16, S6 n=48
  minus S6 n=16, S4 n=48 minus S1 n=16, on M1, all items and primary subset.

## B. Sampling variety (GPU; new pools)
- 327 held-out items x layers 40, 48, 56 x seeds 0, 1 x 16 spans; released reader (lens_rl_step600) and reconstructor (AR);
  same raw activation (.hf27/o8/acts_bench.pt), same template ban, 128 new tokens, top-p 1, top-k off.
  - b1 temperature 1.3; b2 temperature 0.7;
  - b3 temperature 1.0, repetition-free: the 16 spans of a read are sampled one after the other; while span j is within its
    first 8 tokens, any token that would make its prefix equal to the first t+1 tokens of an earlier span j' < j of the same read
    is banned (so no two spans share their first 8 tokens unless an earlier span is shorter). Cheap: each round is one generate
    call over 128 reads x 1 sample (same rows per call as 8 reads x 16 samples), with a per-row logits processor.
  - torch seed per call = 1000003*seed + 1009*layer + call index + 7919*condition (b1 1, b2 2, b3 3). Partial batches padded
    with copies (dropped from output).
- AR score of each span as o8_arscore.py (first 32 tokens, cosine to the raw activation).
- Rows as A at n = 16 (per seed, seed mean) and n = 32 (the two seeds' spans pooled, one read; S0 = mean over 50 random orders),
  for b1, b2, b3 and the reference T 1.0 = existing pool seeds 0, 1 (n = 32 = its seeds 0 and 1 pooled).
- Diversity per read (16 spans): mean over span pairs of the Jaccard overlap of their first-10-content-word sets; mean over reads.
- Junk (share of spans): CJK = contains a character in U+3040-30FF or U+3400-9FFF, over items whose prompt has none;
  quiz scaffolding = regex `Options?:|Which of the following|_{3,}|(^|\s)[A-D]\)\s`. Both over all spans of 40/48/56.
- Paired bootstrap vs the reference T 1.0 for the same rule and n, M1, all items and primary.

## C. Practical recipe
- Candidates: temperature/condition in {T1.0, b1, b2, b3} x n in {16, 32} (T1.0 also 48) x rule in {S0, S1, S4 jpp+A}
  (S6 excluded). Pick the one with the highest M1, best of 40/48/56, on the DEV half only (ties: smaller n, then the earlier
  listed). Report it on TEST, all items and the primary subset (test and pooled), against the released default
  (T 1.0, n 16, S1, 3-seed mean) with the paired bootstrap.
- Two-hop half A: only if the recipe needs no new sampling (T 1.0 and n <= 48 from the existing two-hop pool); then
  needed - associated as step 1 (o8b_twohop.py conventions). Otherwise skipped and said so. Half B is never loaded.

## Reading
- The 30 reading items (runs/o8/reading), layer 56: top span of the released default (T 1.0 seed 0, S1) and of the recipe from C
  side by side, open markdown runs/o8/reading/step3_open.md, plus 10 lines on what changes.
