# Task 6, set v3: do lenses show the needed bridge at the last token of a chain the model completes? Rules fixed before any lens read-out

Written 2026-12-24, before any lens has been run on this set. v2 (`runs/t6v2/`) was exploratory and rests on 45 completed prompts. v3 is a new, larger set that
tests what v2 suggested. It is read once. Everything not named here is as in `runs/t6/SPEC.md` and `runs/t6v2/SPEC.md`.

## Data

- Candidates: `probes/twohop_pairs_v3_candidates.json`, 1,362 new pairs, no subject in v1 or v2. Written by the agent that runs the analysis, from its own knowledge (not checked against a source).
- **Most second hops are of a new kind:** "has a name that starts with the letter". A generation-only pilot (`scripts/t6v3/pilot.py`, no lens) showed that
  9B completes these far more often than "has as its capital". 194 candidates keep a fact as second hop (capital, language, currency, continent, chemical symbol, Spanish name).
  So v3 confirms the v2 pattern on a wider kind of chain, not on a copy of v2. Results are split by kind.
- A first letter is not a close associate of the bridge in meaning (S and Seine), unlike Na and sodium. This weakens, but does not remove, the reading "the lens shows a neighbour of the answer".
- Verification exactly as v2: Qwen3.5-9B, greedy, 12 new tokens, prefix "Fact: ", whole-word matcher; answers of one or two letters are matched whole word, exact case, first line (in v2
  this rule covered the same pairs under the name `element`; the v2 selection is unchanged by it).
- **Counts:** 1,362 candidates, 680 kept pairs, 475 strict pairs, 1,111 completed prompts (636 subjects, 361 different needed bridges; 103 with a fact as second hop), 249 not completed.
  Two-hop answer rate over all candidates 0.706 (v2: 0.319). Details: `verify.md`, `data_card.md`. All kept pairs are read; nothing is cut for time.

## Units

- **Kept pair (primary set):** both one-hop continuations contain their bridge; neither two-hop continuation contains the other prompt's answer; both bridges have scorable tokens and the two token sets are disjoint.
- **PRIMARY unit, completed prompt:** a two-hop prompt of a kept pair whose own two-hop continuation contains its own answer. The other prompt of the pair may be wrong. This is the v2 definition.
- **CO-PRIMARY set, strict pairs:** kept pairs with both two-hop prompts completed.
- **Not completed prompt:** a two-hop prompt of a kept pair whose continuation does not contain its answer. The one-hop facts are known, the chain is not completed.
- Minimum to report a table: 20 prompts.

## Confirmatory statistics

Needed minus associated: share of prompts where the lens has the needed bridge in its top 10, minus the share where it has the other prompt's bridge. A prompt is dropped if either bridge is the model's
own top-1 next token at that position. Lenses `jpp`, `A`, `jpp+A` (weight 1), `jlens`; layers 4, 8, 12, 16, 20, 24, 28.

| | position | layers |
|---|---|---|
| K1 | last token of the prompt | any of 7 |
| K2 | last token of the prompt | 28 alone |
| K3 | last token of the descriptor | any of 7 |

- K3 is the cleaner position for one worry: the second relation has not been stated there, so the answer cannot be what brings the bridge up.
- 3 statistics x 4 lenses x 2 sets = 24 intervals; no correction, all reported.
- 95% cluster bootstrap over subjects (2,000, seed 0). **Required sensitivity row:** the same with needed bridges as clusters.
- **Required next to K1-K3 on completed prompts: the same-bridge version** (the bridge on the prompt that needs it minus the same bridge on the other prompt of its pair). Completed prompts are not balanced between the two sides of a pair
  (for example, more countries than rivers), so K1-K3 there can carry how often a kind of name is shown at all. Strict pairs are balanced by construction.

## Contrast and controls (descriptive)

- K1-K3 on not completed prompts.
- **Unrelated bridge:** a bridge of another pair of the same family on the same prompt.
- **Shortcut prompt:** the needed bridge read at the last token of the bridge-named two-hop prompt of an unrelated bridge from a different pair with the same second relation (seed 0). It asks for the same type of answer, and needs no hop to our bridge.
  This is not the unrelated-bridge baseline (which changes the bridge and keeps the prompt), so it is computed. The cases where the answer happens to be the same are also shown on their own.
- **Named prompt:** the needed bridge is written in the prompt (upper bound).
- **Letter copied from the subject:** completed prompts again without those whose answer letter is also the first letter of the subject ("the" ignored), because there the model could be right without the bridge.
- By kind of second hop (letter / fact); per family with at least 20 completed prompts; without the largest family; per layer.
- v2 and v3 side by side and pooled. v2 is exploratory, v3 is the confirmation; pooled numbers are descriptive.
- 15 strict pairs (seed 0) with lists at layers 24 and 28, one reader who is not blind.

## Known limits, before reading

- The same agent wrote the pairs, chose the kinds of chain by completion rate, and runs the analysis. No lens output was used in any of these choices.
- Many pairs are city / country of one place. The associated bridge is then strongly tied to the needed one, which works against a gap.
- Bridges repeat (Europe, Asia, Italy, Germany up to 60 times each among the candidates).
- A completed chain does not prove that the model went through the bridge.
