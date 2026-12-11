# Task 8, step 1: read-time selection and fusion on already-sampled O-lens spans (pre-specified)

Written 2026-12-11 BEFORE any selection result was computed. Code: scripts/o8b/. Data: .hf27/o8b/. Builds on runs/o8/SPEC.md
(pool, naming rule, token lenses, guesser: all unchanged). Nothing below is tuned on benchmark items; there are no free
parameters; dev and test are both reported. No verdict thresholds.

## Inputs
- Pool: .hf27/o8/pool_bench_scored.jsonl: 327 held-out items x layers 36/40/44/48/56 x seeds 0/1/2 x 16 spans + AR scores.
- Token lenses (as runs/o8/SPEC.md): J++ (jpp), A-lens (A), J++ + A-lens (jpp+A) at 40/48/56; ranks of concepts and top-50 lists
  from .hf27/o8/toklens_bench.json; full f4 group ranks of the pool's span words recomputed by scripts/o8b/o8b_formranks.py
  (same lens code as o8_toklens.py, CPU fp32; self-check: concept ranks must reproduce toklens_bench.json).
- Guessable flags: the step 0 guesser (.hf27/o8/base_bench.json, rule of o8_bench_tables.py).

## Words
- Words of a span = maximal runs of letters/digits, in order of occurrence, normal_form applied (runs/o8/SPEC.md rule);
  a "word group" = its normal form.
- Stop list = the Task 7 list: the 300 most frequent f4 word groups of the 9B pool's prefix tokens (training ids),
  .hf27/t7/words_9b.pt stop_groups (scripts/t7/t7_words.py), converted to normal forms (normal_form of each group's
  lowest-id kept token text). Same tokenizer family as the 27B. Saved as .hf27/o8b/stop_forms.json.
- Content word group = a word group not in the stop list. Prompt forms = word groups of the item's prompt.
- Content list of an ordered list of spans = walk the spans in order, each span's words in order, keep the first
  occurrence of each distinct content group.

## Measures (per cell = item x layer x seed, given an ordering of its 16 spans)
- M1 (PRIMARY) first 10 content words: a concept is named if one of its word-group forms equals one of the first 10
  content groups of the ordered spans (for a form with a non-Latin-script letter: is a substring of one of them).
  Secondary: M1-novel (prompt forms removed from the content list before taking 10) and M1-30 (first 30).
- M2 named in the top-k spans, k = 1 and 4 (step 0's rule; o8_name.names on the span text).
- Token-lens comparison rows: top-10 = f4 group rank <= 10 (step 0's numbers); top-30 = rank <= 30; novel = the top-50 list
  with groups whose form is a prompt form removed, first 10 (named by form match).
- Aggregation (standard): item score = share of its concepts named; mean within task; unweighted mean over the five
  tasks. Best over layers 40/48/56 = per concept named at any of the three layers (each layer its own 10 words);
  single layers also reported. Subsets: pooled, dev, test, guessable, not guessable; per task.
- Note: the not-guessable subset has only 4 multihop and 2 poetry items, so for that subset association and multilingual
  are also reported alone (mean of the two tasks).

## Selection rules (each orders the 16 spans of a cell; ties always broken by AR score, then span index)
- S0 random: expected value over 200 random orders per cell (numpy default_rng(0), one draw sequence over all cells).
- S1 AR score descending (released). GATE: S1 M2 k=1 and k=4 must reproduce step 0's numbers exactly (all cells / subsets).
- S2 length control: number of distinct content groups in the span, descending.
- S3 content: spans with >= 2 distinct content groups not among the prompt forms first (by AR score), the rest after (by AR).
- S4 token-lens support: support = mean over the span's first 10 distinct content groups of 1 / rank, rank = the group's f4
  group rank under the token lens at the same layer (groups that are no single-token f4 group contribute 0; a span with
  no content group has support 0). Versions jpp, A, jpp+A. Layers 40/48/56 only.
- S5 fusion: z(AR score) + z(support), z-scored over the cell's 16 spans (population sd; sd 0 -> z 0). Versions as S4.
- S6 oracle: spans naming at least one concept first (by number of concepts named, then AR). Upper bound.
- UNION (no selection): O-lens S1 first a content groups + the jpp+A top groups (f4 rank order, from the top-50 list,
  forms already present skipped) until 10 distinct groups, a/b = 5/5, 3/7, 7/3; same layer for both readers; best over 40/48/56.
- All rules computed per seed; O-lens rows show mean [min, max] over the 3 seeds.

## Statistics
- For every rule vs S1, on M1 and M2 (k = 4), best of 40/48/56: item score averaged over seeds (S0: its expectation),
  paired bootstrap, items resampled within task, 5,000 draws, numpy default_rng(0), macro over tasks; on pooled and on the
  test half; all items, guessable, not guessable; per task. Also the per-seed difference range [min, max].
- Oracle headroom recovered = (rule - S1) / (S6 - S1), on the seed means.
- "Beyond the seed spread": the bootstrap 95% interval excludes 0 AND the per-seed differences all have the same sign.

## Two-hop (PART C; after runs/o8/step0_twohop.md exists; HALF A ONLY)
- Same rules and orders on .hf27/o8/pool_twohop_*.jsonl (half A keys only). Hit = a bridge scorable_nfs form among the
  first 10 content groups (M1) or named in the top 4 spans (M2), any of layers 40/48/56, seed-mean.
- Per read position (desc, last): needed hit, associated hit, P1 = needed - associated with step 0's exclusion and
  cluster bootstrap over subjects (2,000, seed 0); and P1(rule) - P1(S1) with the same cluster bootstrap.
  Support ranks recomputed on the two-hop activations by o8b_formranks.py.

## Reading (PART D)
- runs/o8/reading items (30), layers 44 and 56, seed 0: top span under S1, S3, best S4 version and best S5 version (by PART B
  M1 pooled all-items seed mean; at layer 44 S4/S5 are not defined (no token lens): their column reads "n/a" there).
  Open and blind files (codes re-drawn per item, sha1 seed), plus a short non-blind description.

## Side job E (9B guessable split)
- 9B model Qwen/Qwen3.5-9B, chat turn, thinking off, greedy, 32 new tokens, EXACT wording and parsing of runs/o8/SPEC.md
  (o8_base.py GUESS_WORDING), on the 309 held-out 9B items (auto/split_9b.json); concept groups and naming rule as o8.
- Re-cut existing 9B run folders (auto/runs/x1_9b_*, t7_9b_*; f4) into all / guessable / not guessable, top-10 and top-1,
  per task; paired bootstrap (r2_boot scheme) for trained A-lens minus released J++ and minus J++ 8 experts own horizon.
