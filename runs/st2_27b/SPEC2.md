# st2_27b, part 2: confirmation on fresh pairs, Qwen3.6-27B. Rules fixed before the run

Written 2026-12-24, after part 1 (`results.md`) and before any direction was removed on these pairs. Units, arms and contrasts were set by the orchestrator. Part 1 left two gaps: nearly all units were landmark questions with a letter answer, and there were few decoys and no control direction that removes as much of h as J++ OWN.

## Units
- 3-shot format, strict pairs of `probes/twohop_pairs_v3_27b.json`, without the 250 units and the 10 code-check pairs of part 1. 596 are left.
- **250 pairs, 500 prompts, 250 subjects:** all 76 whose second hop is not a first letter, and the 174 lowest-id letter pairs from families other than landmarks (last one tp3-0658).
- Mix: 76 compounds (chemical symbol); 57 companies, 54 teams, 33 cities on rivers, 30 US companies (first letter).
- **All 76 non-letter pairs are chemical symbols.** The 19 strict pairs that ask for a capital were all units of part 1, so there is no capital group here (about 95 non-letter pairs were expected).
- Read once. Nothing is tuned.

## Intervention
As in part 1: h <- h - (h . d) d at the outputs of blocks 32, 40, 48 and 56 together, P_span, d = unit(M^T (w * mean u)); same matcher, 6 greedy tokens. P_last is not run.

## Arms
- **J++ OWN, J++ OTHER, LOGIT OWN, LOGIT OTHER, RANDOM**: as in part 1.
- **J++ DECOY**: an unrelated bridge that fits the part 1 rule (same family, descriptor type and second hop; other name, tokens, answer and initial), now entry (pair index mod pool size) of all distinct bridges that fit, sorted by name. Prompts with an empty pool are left out of this arm.
- **J++ WORD**: the J++ direction of an ordinary noun from the 20-word list of st2 (pair index mod 20; words that share a token or the initial with either bridge or answer are skipped). It is meant to remove about as much of h as J++ OWN. Whether it does is measured, not assumed.
- **Removed amount**, every arm and layer: share of |h|^2 removed, mean over the edited prompt tokens (generated tokens not counted). Part 1 showed |h . d| / |h| at the last prompt token instead.

## Contrasts (KEEP, 95% cluster bootstrap over subjects, 2,000, seed 0, no correction)
- **Confirmatory:** (1) J++ OTHER - OWN, pooled; (2) J++ OTHER - OWN, non-letter prompts alone; (3) J++ WORD - OWN, pooled.
- Descriptive: DECOY and RANDOM minus OWN; LOGIT OTHER - OWN; J++ minus LOGIT in OTHER - OWN; everything by kind of second hop (symbol, letter).
- 6 examples: `random.Random(0).sample` of the 152 non-letter prompts.

## Gates
Code check of all arms on the 10 pairs already used for that in part 1. On the units, without a lens direction: KEEP unablated about 100%, a zero direction leaves the generations identical, |cos(h, d)| below 0.01 after a random direction is removed.

## Note added at 20:32Z, before any result on the units was seen
The code check (10 used pairs) shows that **WORD is not size-matched**: it removes 0.04 / 0.04 / 0.01 / 0.01% of |h|^2 at the four layers, J++ OWN 0.26 / 0.35 / 0.02 / 0.32%. The arm and contrast (3) stay as fixed, but WORD minus OWN then only controls for "some J++ word direction", not for the amount removed.
