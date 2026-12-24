# Task 6, set v2: crossed two-hop pairs the model completes. Analysis fixed before any lens read-out

Written 2026-12-24, before any lens has been run on this set. Exploratory, but specified in advance. Everything not named here is as in `runs/t6/SPEC.md`.

**Question.** On v1 the 9B model wrote the right answer to only 18% of the two-hop prompts, so v1 tests which entity a descriptor
refers to. Here the main analysis uses only pairs where the model completes both chains.

## Data

- Candidates: `probes/twohop_pairs_v2_candidates.json` (513 pairs, 513 subjects, none shared with v1). Prefix "Fact: " as chosen on v1; not chosen again.
- Verification: Qwen3.5-9B, greedy, 12 new tokens, no chat template (`t6_verify.py`, `t6_select.py`). Rules a, b, c, d' as in v1.
- Two changes to the matcher, both made before the generations were looked at:
  - whole words instead of substrings (v1's rule finds "UK" in "Ukraine" and "Niger" in "Nigeria");
  - chemical symbols (`element` family): whole word, exact case, first line of the continuation only. With this the family is kept, not dropped.
  - `verify.md` also gives the counts under v1's substring rule.
- **STRICT** = a and b and c and d': both one-hop continuations give the bridge, both two-hop continuations give the answer, neither gives
  the other prompt's answer (so the answers differ), both bridges scorable with disjoint token sets.
- **Counts** (`verify.md`): 513 candidates, 98 primary, 13 strict (26 prompts, 23 different needed bridges). The model wrote the right
  answer to 327 of 1,026 two-hop prompts (0.319; v1 0.183). v1's substring rule also gives 13 strict pairs, the same ones. `person_country`, `person_city` and `sport` have no primary pair.
- **No held-back half:** all kept pairs are read once. A later confirmation would need new pairs.

## Read-out

Same as v1: lenses `jpp`, `A`, `jpp+A` (weight 1), `jlens`; layers 4, 8, 12, 16, 20, 24, 28; the descriptor's last token and the prompt's last
token; hit = a scorable token group of the bridge in the top 10; a bridge is dropped where it is the model's own top-1 next token. Nothing is tuned.
In the families `person_country`, `person_city` and `element` the descriptor ends on a verb or on "table", not on the subject. The v1 definition of the
position is kept.

## Analysis sets

| set | role |
|---|---|
| strict | PRIMARY; reported only with at least 20 prompts |
| completed prompts | secondary: single prompts of the primary set whose own two-hop answer is right, whatever the other prompt does (45 prompts in 32 pairs, 26 of them strict). Added after seeing these counts, before any read-out, because 26 prompts is little data |
| not completed prompts | the other 151 prompts of the primary set |
| not strict (rest of the v1-style primary set) | contrast: chains the model does not complete in both prompts |
| primary (a, c, d') | secondary, the v1 definition |
| strict, at most 5 pairs per bridge | sensitivity: pairs taken by ascending id while both bridges have been used fewer than 5 times |
| strict, no bridge word in prompt or answer | sensitivity: drops pairs where a scorable token of either bridge is a word of a two-hop prompt or of an answer (e.g. Mexico / Mexico City) |

## Statistics

- **P1** needed - associated within a prompt, and **P2** same bridge, needed on its own prompt - associated on the other. Any of the 7 layers, per lens,
  at both positions, 95% cluster bootstrap over subjects (2,000, seed 0). Descriptor and last token are both reported; the last token is where a
  bridge used to compute the answer could show, the descriptor is where v1 showed its gap.
- P1 already compares each bridge with itself across the two prompts of a pair once both prompts are pooled. P1 and P2 differ only where the top-1 exclusion drops something, so
  P2 is not extra evidence against the "frequent country name" worry; the per-bridge cap and the bridge bootstrap below are.
- On the completed prompts the pairs are no longer balanced, so there P1 can carry bridge frequency and P2 is the more trustworthy of the two (unit: bridges whose own prompt is completed).
- Descriptive: per layer; per family (strict); strict minus not strict; intervals from resampling needed bridges instead of subjects; top-5 exclusion;
  distinctive tokens only (first names removed, matters for `film` and `book_film` only); unrelated bridge of the same family; mention
  prompt; bridge-named prompt (upper bound).
- 15 strict pairs (seed 0) with top-10 lists at layers 24 and 28, read by one reader who is not blind to the roles.
- No correction for the number of intervals; no thresholds.

## Known limits, before reading

- 26 strict prompts give wide intervals: an interval that includes 0 here does not show that there is no gap. The per-family table has 1 to 4 pairs per family.
- Bridges are mostly countries and repeat (United States 74 times, France 61 times among the candidates).
- Strict pairs are selected on the model's behaviour, so strict and not strict differ in family, fame and bridge type, not only in whether the chain completes.
- A right answer does not prove that the model went through the bridge: subject and answer may be directly associated.
