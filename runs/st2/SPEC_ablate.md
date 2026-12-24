# st2, part 2: removing the lens direction of the needed bridge. Rules fixed before the TEST half is run

Written 2026-12-24, after a code check on the first 40 DEV pairs and before any TEST prompt was ablated. Part 1 (`results.md`) showed that adding a word's lens direction is enough to change the answer. Question here: is the own bridge's direction needed for the model's own answer? Qwen3.5-9B; same strict pairs, halves and matcher as part 1. TEST: 227 pairs, 454 prompts (406 letter, 48 fact).

## Intervention
- At the outputs of blocks 16, 20, 24 and 28 together: h <- h - (h . d_L) d_L, at every token of the position set. No strength parameter. Only these four layers (the read layers with a direction in part 1); the layers between them are not touched.
- **d_L = unit(J_L^T (w * mean u))**: J_L the released J++ matrix, u the unembedding rows of the bridge's scorable tokens, w the weights of the final norm. The bridge alone, not a difference.
- **This is not ug1's gradient, on purpose.** The J++ read-out does not change when h is rescaled, so its gradient at h is orthogonal to h, and projecting it out of h changes nothing (measured on DEV: |cos| at most 1.5e-8). ug1 could use it because it moved h to a mean value, not to 0. The direction here is the plain linear one: after the projection the bridge's mean linear score at that layer is 0.
- Position sets: **P_last** = the prompt's last token only. **P_span** = every token from the descriptor's last token to the end of the prompt, and every generated token.

## Arms
- **OWN**: the needed bridge. **OTHER**: the pair's other bridge. **DECOY**: the unrelated same-type bridge of part 1 (prompts without one are left out). **RANDOM**: one random unit direction per prompt and layer, seed 0.
- **SAME** (extra, added by the agent): an unrelated bridge of the same family and descriptor type with the OWN initial, first by pair id; letter prompts that have one. If OWN hurts only because its direction carries the letter, SAME should hurt as well.

## Outcomes
- **KEEP** (free generation, 6 greedy tokens, matcher of part 1: first 3 tokens for letters, 6 for facts).
- **Change of log p of the own letter** in the forced `quote` context (` '` appended; letter prompts). In P_last the edited token is still the prompt's last token, not the quote; in P_span the quote token is edited too.
- **Check:** rank of the own bridge in the J++ list at layer 28, last prompt token, counted as in v3 (word groups, filter f4). Expected: out of the top 10 under OWN.

## Contrasts (confirmatory)
KEEP under OTHER minus OWN, DECOY minus OWN, RANDOM minus OWN, for P_last and P_span; pooled, letter prompts, fact prompts. Positive = removing the needed bridge's direction hurts more. The same contrasts for the change of log p. SAME minus OWN is an extra. 95% cluster bootstrap over subjects (2,000, seed 0), no correction. TEST once. 8 examples: `random.Random(0).sample` of the TEST prompts.

## Already seen when this was written (first 40 DEV pairs, all letter prompts, 5 distinct decoys)
| | KEEP unablated | OWN | OTHER | DECOY | RANDOM | SAME (n 73) |
|---|---|---|---|---|---|---|
| P_last | 0.988 | 0.988 | 1.000 | 1.000 | 0.988 | 0.986 |
| P_span | | 0.087 | 0.700 | 0.950 | 1.000 | 0.890 |

- A zero direction leaves all generations identical (80 of 80); the own bridge's top-10 status at layer 28 equals the stored v3 one on 80 of 80 prompts.
- **OWN and OTHER directions overlap** (mean cosine 0.45 to 0.61 by layer; OWN and DECOY 0.21 to 0.27). Removing OTHER therefore removes part of OWN, and it also takes the own bridge out of the lens's top 10. The expectation "not under the other arms" already fails for OTHER on DEV. The overlap makes OTHER minus OWN smaller.
- Nothing was tuned.
