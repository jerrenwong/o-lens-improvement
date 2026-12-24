# st2, part 3: which lens's direction is needed, and where. Rules fixed before the run on HALF 2

Written 2026-12-24, after a code check on the 40 DEV pairs already used in part 2. Follows `SPEC_ablate.md` where nothing else is said. Qwen3.5-9B.

## Prompts
- **HALF 2** = the DEV strict pairs that were not among those 40: 208 pairs, 416 prompts (368 letter, 48 fact). Read once.
- They are fresh for ablation, not for everything: part 1 used all DEV pairs for its steering grid (SWAP with J++).

## Edit
As in part 2: h <- h - (h . d) d at the outputs of blocks 16, 20, 24 and 28 together, unless a single layer is named. With v = w * mean u (w = final-norm weights, u = unembedding rows of the bridge's scorable tokens):

| lens | d (then scaled to length 1) |
|---|---|
| J++ | J++_L^T v |
| J-lens | J_L^T v |
| A-lens | W v, W the linear part of the map m(h) = (h - mx) W + my |
| LOGIT | v (no map) |
| J++ + A | sum of the unit J++ and unit A directions, one direction. The real sum lens weighs the two by the length of each output, so this is an approximation |

**The A-lens constant (my - mx W) does not enter the direction.** After the edit the linear part of the bridge's score is 0 and the constant part stays, so its A-lens score is the same for every prompt, not 0.

## A. Which lens (P_span: descriptor's last token to the end, and generated tokens)
- Arms per lens: OWN (needed bridge), OTHER (the pair's other bridge), RANDOM. **RANDOM of a lens** = one random vector per prompt and layer (seed 0) put in the place of v and pulled back through the same map, so it carries the map's preferred directions. For LOGIT this is the plain random direction of part 2, also reported on its own.
- Outcomes: KEEP; change of log p of the own letter with ` '` forced (letter prompts); share of |h|^2 removed, mean over the edited prompt tokens, per layer.
- **Confirmatory: KEEP under OTHER minus OWN for J++ above 0 again** (pooled; letter and fact separately).
- Descriptive, with intervals: OTHER minus OWN for each lens; J++ minus LOGIT in KEEP(OWN) and in (OTHER minus OWN). The same for each other lens against J++ is shown for completeness.

## B. Where (J++ direction, OWN and OTHER)
- **P_desc**: the descriptor's last token. **P_mid**: tokens after it, up to and including the prompt's last token. **P_gen**: generated tokens only. **P_span**: all.
- P_prompt = P_desc + P_mid (extra, added by the agent; needed to tell "only at generation" from "several places can stand in for each other").
- On fact prompts the first generated token is usually the answer, and it is chosen before P_gen edits anything. P_gen says little there. In the forced-quote log p the quote token counts as generated.
- P_span with single layers 16, 20, 24, 28.
- All descriptive.

## C. Other facts (exploratory)
J++ P_span OWN / OTHER / RANDOM on the completed two-hop prompts of `probes/twohop_pairs_v2.json`: 45 prompts (own answer in the stored 12-token continuation): 11 chemical symbols and 34 others (capitals 10, country of birth 10, languages 5, currencies 5, Roman names 4). 12 greedy tokens, same matcher. Reported for the 34 and the 11 separately. No confirmatory claim.

## Statistics
95% cluster bootstrap over subjects (2,000, seed 0), no correction; pooled, letter and fact prompts.

## Already seen (40 used DEV pairs, 80 letter prompts, KEEP)
| P_span | OWN | OTHER | RANDOM |
|---|---|---|---|
| J++ | 0.087 | 0.713 | 1.000 |
| J-lens | 0.037 | 0.762 | 1.000 |
| A-lens | 0.575 | 0.950 | 0.988 |
| LOGIT | 0.400 | 0.963 | 1.000 |
| J++ + A | 0.050 | 0.675 | 0.988 |

J++ OWN / OTHER: P_desc 0.775 / 0.800, P_mid 0.900 / 0.988, P_gen 0.412 / 0.950, P_prompt 0.688 / 0.787, layer 16 alone 0.775 / 0.825. Nothing was chosen from these. The J++ rows repeat part 2's generations on 78 and 79 of 80 prompts (rounding).
