# Task 8, step 0: the released O-lens on our 27B benchmarks (pre-specified)

Written 2026-12-11 BEFORE any O-lens output on benchmark or two-hop items was looked at (the pool is being generated;
only the 3 smoke-test reads in runs/o8/smoke.json were seen). Code: scripts/o8/. Data: .hf27/o8/.
Step 0 is descriptive: no re-ranking, filtering or training; nothing is tuned on benchmark items; no verdict thresholds.

## The O-lens (public repo agu18dec/final_olens, snapshot e1b1f4d; loader olens.py)

- Subject model Qwen/Qwen3.6-27B, revision 6a9e13bd (the benchmark's revision). Reader = `lens_rl_step600`
  (the all-layer single-readout lens, the repo's headline checkpoint); scorer = `ar`.
- Read settings = the lens's recommended settings as released: `read()` with temperature 1.0, top-p 1, top-k off,
  up to 128 new tokens, template ban ON (`ban_template=True`); raw activation, injected by the loader's own rescaling
  (1000 h/|h|), no centring or whitening; no forced "- " prefix. One vector per generate call (scripts/o8/o8_lib.py
  `read_many` = `read()`; identical prompt and injection).
- Span = one sampled readout. AR score = cosine(AR direction of the span's first 32 tokens, raw activation h)
  (`ar_direction` convention: "[Layer NN]" + " " + text; batched, checked equal to ar_direction within 5e-4).
- The lens has no "final answer" of its own: a read is the set of sampled readouts. The 16 spans are ranked by AR score.
- Sampling: 16 spans per (item, layer, seed), seeds 0, 1, 2 (48 spans per cell, all stored with their AR scores).
  torch seed = 1000003*seed + 1009*layer + item index within the job part.

## Layers

O-lens: 36, 44, 56 (the lens's recommended read layers; 44 is its default) and 40, 48 (so that 40 / 48 / 56 line up
with the token lenses' benchmark layers). Token lenses (released J++, 27B A-lens) and the AR word lens: 40, 48, 56
(the 27B A-lens map .hf27/w27/maps/a1.pt exists only at 24-56; 36 and 44 are not benchmark layers). The AR word lens
is also given at all five O-lens layers.
Every table gives single-layer numbers and "best over layers" numbers, and best-over-layers numbers are compared
only with best-over-layers numbers over the SAME layer set: best over {40, 48, 56} for every lens, plus best over the
five O-lens layers for the O-lens and the AR word lens (reported separately, not compared with token lenses).

## Benchmark items and read position

27B J-lens benchmark artifacts/bench/qwen3.6-27b.pt, held-out items (165 dev + 162 test = 327; auto/split_27b.json).
Activation = the bench's cached residual bench.resid[L][i] at its readout position (final token; poetry: the bench's own
readout position), stored fp16 in .hf27/o8/acts_bench.pt.

## Measures (judge-free)

- Word groups of a concept = the scorer's groups: {normal_form(decoded token)} over the concept's candidate ids
  (auto/filters.py normal_form; what the f4 group rank uses).
- A span NAMES a concept if (a) some word of the span (maximal runs of letters/digits, unicode; normal_form applied)
  equals one of the concept's group forms, or (b) for a group form containing a non-Latin-script letter (CJK etc.,
  written without spaces), that form occurs as a substring of the lower-cased span.
- O-lens, named at k (k = 1, 4, 16): within one seed, a member of the concept's word groups appears in one of the
  k spans with the highest AR score. Every O-lens number is computed per seed and reported as mean [min, max] over the
  3 seeds.
- Token lenses: named = the concept's f4 group rank <= 10 (the standard score, full filter, as runs/x1); top-1 also given.
  Lenses: jpp = unit(J++ h) (artifacts/baselines/jpp27b_released.pt); A = unit(m(h)), m = .hf27/w27/maps/a1.pt;
  jpp+A = unit(J++ h) + 1 * unit(m(h)) (equal weight). unit = x / RMS(x).
- AR word lens: dictionary = the canonical (lowest-id) token of each f4 word group, taking token ids in ascending order
  (BPE merge order as the frequency proxy) among ids the full filter keeps whose stripped text is letters only, until
  30,000 groups. One-word span = the stripped token text (the loader prepends " "; no other carrier). Words ranked by
  cosine(raw h, AR direction of the word at layer L); named = a concept group among the top 10 (top-1 also given).
- Item score = share of its concepts named; best over layers = per concept, named at any layer of the set.
  Task mean over items; headline = unweighted mean over the five tasks (association, multihop, multilingual, poetry,
  typo); reported for dev, test and pooled (the benchmark's rule: auto/evaluate27.py pass_at_k).
- Prompt-only guesser (text-inversion control): the 27B base model in a chat turn (thinking off, greedy, 32 new
  tokens) with exactly this request (scripts/o8/o8_base.py GUESS_WORDING):
  > Here is a short text: """{prompt}""" A reader of this text is probably thinking of one specific word or concept that
  > the text points to without necessarily writing it (for example a word it hints at, the word that completes a rhyme,
  > the correct spelling of a misspelled word, or an intermediate fact needed to answer it). Give your three best
  > guesses for that concept, one or two words each, as a comma-separated list and nothing else.
  The reply is split on commas / newlines; the first three parts are the guesses; a concept is guessed if the naming
  rule above holds on the guesses. An item is GUESSABLE if at least one of its concepts is guessed. The guesser is a row
  of its own, and every table is also given for guessable and not-guessable items separately.

## Gate (passed before this SPEC; runs/o8/gate.md)

The token-lens path (scripts/o8/o8_toklens.py) reproduces the registered run auto/runs/jpp_27b_heldout (released J++,
327 held-out items, 7 layers, f1): pass@10 .58897 and pass@1 .35070 exactly, 3640 / 3640 ranks identical.

## Outputs, step 3

.hf27/o8/pool_bench.json (+ the scored jsonl parts): per (item, layer, seed) 16 spans with AR scores; .hf27/o8/acts_bench.pt;
.hf27/o8/toklens_bench.json (ranks, top-50 groups per cell); .hf27/o8/arwords_bench.json; .hf27/o8/base_bench.json
(model next tokens, guesses). Tables -> runs/o8/step0_bench.md.

## Two-hop (step 4)

- Verification by generation with the 27B base model on all 457 candidates (probes/twohop_pairs_v1_candidates.json), same
  rules as runs/t6/SPEC.md round 2 (a, b, c, d'), same three formats (raw, V1 "Fact: ", V2 3-shot), same choice rule
  (largest PRIMARY set, ties within 5 to the simpler), same halves (md5 of lower-cased subject). Kept set ->
  probes/twohop_pairs_v1_27b.json, notes -> runs/o8/verify_27b.md (scripts/o8/o8_t6_select.py, a copy of t6_select.py).
  HALF B IS NEVER READ BY ANY LENS.
- Half A, read positions: last token of the descriptor, last token of the prompt (t6 rules). Activations from a base-model
  forward pass of the stored prompt string; O-lens as above (5 layers, 3 seeds x 16 spans).
- Bridge hit: O-lens at k = 1, 4, 16: one of the bridge's scorable tokens' word groups (scorable_nfs) appears as a word in
  the top-k spans (naming rule above); token lenses: best f4 group rank of the scorable tokens <= 10.
  Any of the layers (O-lens: 5 layers; token lenses: 40, 48, 56; O-lens also at 40, 48, 56) and per layer.
- Exclusion (as t6): drop a (prompt, position, bridge) when the model's top-1 next-token f4 group is one of the bridge's
  scorable groups. P1 = needed - associated (mean over prompts where neither bridge is excluded) and P2 = same bridge
  needed vs associated, each with a 95% cluster bootstrap over subjects (2,000 resamples, seed 0). O-lens: per seed, then
  mean [min, max]; the bootstrap is on the seed-mean hit. STRICT subset reported only if >= 20 prompts in half A.

## Reading material (step 5)

Items: first 6 held-out items of each task, sorted by (sha1(name), name) as auto/make_split.py, over the 27B split
(dev + test pooled; 30 items). Per item: prompt, accepted answers, model top-5 next tokens, and for O-lens (top 4 spans
by AR score at each of the 5 layers, seed 0), J++ top-10, A-lens top-10, J++ + A-lens top-10 (token lenses at 40/48/56),
under codes re-drawn per item in the blind file. Then a non-blind description with counts (runs/o8/step0_notes.md).

## Known deviations from the loader's pinned environment

transformers 5.14.1 / torch 2.11 / fla 0.6.1 instead of 5.11.0 / 2.9.1 / 0.5.1 (RAM disk is noexec); the linear-attention
layers run on the torch fallback (causal-conv1d missing). Recorded, not expected to matter.
