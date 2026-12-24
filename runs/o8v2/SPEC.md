# Two-hop pairs v2 on 27B (easier chains): written before any read-out on v2

Status when written: only the verification generations (greedy continuations of the base model) may have been looked at; no lens,
O-lens or text-only output on a v2 pair exists. Exploratory but pre-specified. No half is held back: all kept pairs are read.

## Pairs

- Candidates probes/twohop_pairs_v2_candidates.json (513 pairs). Verification = scripts/o8 rules (a, b, c, d'), Qwen3.6-27B, greedy, 12
  tokens, format v2 (3-shot prefix), the format v1 chose for 27B, not re-chosen. Kept -> probes/twohop_pairs_v2_27b.json.
- Matching: as v1 (case-insensitive substring), except that aliases of <= 3 characters (chemical symbols, UK, USA) must be a whole word,
  case-sensitive, on the first line of the continuation. With this rule the 40 "element" pairs are kept in the set.
- PRIMARY set = STRICT pairs: both one-hop bridges given, both two-hop answers given, answers differ (neither continuation gives
  the other answer), bridges scorable and disjoint. Minimum 20 strict prompts, otherwise no strict table. Contrast set = kept but not strict.

## Statistics

C1-C4 of runs/o8/SPEC_halfB.md with the same code, layers 40/48/56, positions, hit rule, next-token exclusion and bootstrap over
subjects (2,000, seed 0), on the strict set and on the non-strict remainder. Also:
- Sensitivity: the same rows on at most 5 pairs per bridge (pairs taken in id order, kept while both of their bridges have been used
  fewer than 5 times; applied within each set), because the bridges are mostly countries and repeat (United States 74 times).
- P2 (the same bridge where it is needed minus where it is associated) for every row. Country names are frequent words, so
  a span may name the associated country often; P2 and the text-only rows are the comparisons to rely on. The text-only row is
  always shown next to the O-lens row.
- Without exclusions P2 and P1 are the same number (the two sides of a pair swap roles); they differ only through excluded prompts.

## Sampling

ONE seed (seed 0; 16 spans per prompt, position and layer) for the O-lens and one for the text-only reader, to fit the time. So there is no
seed range, and intervals cover subjects only. If time runs short the strict pairs are read first and the non-strict remainder is cut
(by id order, stated in the results).

## Reading

10 strict prompts drawn with random.Random(0) from the strict (pair, side) list sorted by id: O-lens top span, first text-only span (index 0) and the top-10
of the three token lenses, layer 56, last token and end of descriptor, side by side, with 5 plain sentences by one non-blind reader.
