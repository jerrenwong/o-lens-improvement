# Task 6, set v2: crossed two-hop pairs the model completes (24 Dec 2026, Qwen3.5-9B)

Rules fixed beforehand in `SPEC.md` (commit 7c2f3fd, before any lens read-out on this set). Exploratory: no held-back half, all kept pairs read once. Needed =
the bridge the descriptor refers to. Associated = the bridge of the other prompt of the pair. P1 = needed - associated, share of prompts with the bridge in a lens's top 10 at
any of 7 layers. Tables below; also `results.json`, `examples.md`, `verify.md`, `data_card.md`, `posthoc_cap.md`.

## Summary

- **The set is easier, but few pairs are completed on both sides.** Of 513 candidates 98 were kept and **13 are strict (26 prompts)**. The model wrote the right
  answer to 31.9% of the two-hop prompts (v1: 18.3%). In the kept set 45 of 196 prompts are answered correctly.
- **Strict pairs, last token of the prompt (n = 26):** the needed bridge is shown more often than the associated one: J++ .577 vs .346, +0.231 [+0.038, +0.462]; J++ + A-lens .731 vs .423, +0.308
  [+0.077, +0.538]; J-lens .577 vs .231, +0.346 [+0.154, +0.538]. A-lens .731 vs .615, +0.115 [+0.000, +0.269] includes 0.
- **Strict pairs, descriptor (n = 26):** +0.077 to +0.154, all four intervals include 0. The two positions are the other way round from v1, where the gap was at the descriptor and the last token had almost none.
- **These strict intervals depend on how the uncertainty is computed.** Resampling needed bridges instead of subjects, only the J-lens stays above 0 at the last token (+0.346 [+0.074, +0.607]).
- **Pairs the model does not complete (85 pairs, 170 prompts) also show a last-token gap, but a smaller one:** +0.071 to +0.076 for J++, J++ + A-lens and J-lens, intervals above 0;
  A-lens +0.018 includes 0. Strict minus not strict is above 0 for J++ + A-lens (+0.237 [+0.012, +0.474]) and J-lens (+0.276 [+0.077, +0.483]), and includes 0 for J++ and A-lens.
- **Single completed prompts (45), last token, P2** (the more trustworthy statistic there, because pairs are not balanced): J++ +0.244 [+0.111, +0.395], J++ + A-lens +0.222 [+0.089, +0.372], J-lens +0.289
  [+0.156, +0.432]; A-lens +0.067 [+0.000, +0.174] includes 0.
- **Baselines on the strict set, last token:** an unrelated bridge of the same family is shown on .038 to .115 of prompts. With the bridge written in the prompt the lenses show it on .731 to .808.
- **The last-token gap sits at layer 28** in the strict set (J++ +0.27, J++ + A-lens +0.31, J-lens +0.38, intervals above 0; the J-lens also at layer 24, +0.15); at layers 4 to 20 no last-token interval is above 0.

## What the 13 strict pairs show

One reader (the agent that ran the analysis), not blind to the roles; all 13 strict pairs, layers 24 and 28, `examples.md`.

1. At the end of the descriptor the lists are mostly about the subject and are nearly the same for both prompts: Sweden gives Sweden, Stockholm, Norway, Finland, Denmark for both its western and its eastern neighbour.
2. At the last token the lists turn to the type of answer asked for (capitals, currencies, languages, "SYMBOL"), and at layer 28 a few pairs separate clearly: north of China J++ has Mongolia first (Vietnam at rank 220), south of China it has Vietnam first (Mongolia at 27), and the Rhine
   prompts give Swiss, Switzerland for the source and Dutch, Netherlands for the mouth.
3. In other pairs both bridges appear in both prompts (France and Spain for the Pyrenees, several neighbouring metals for zinc and magnesium), so the hit reflects the neighbourhood of the subject and not the direction asked for.
4. In several pairs a bridge is missing or favours the wrong prompt: vanadium and iridium never get above rank 180 in both J-type lenses while gold is near the top in both platinum prompts, and for Phantom Thread the last-token lists hold country names and words such as birth and origin, not the people.
5. Where the needed bridge does appear at the last token, words of the answer usually stand beside it (franc with Swiss, Saturn with Cronus, Spanish with Spain), so the lists cannot tell whether the bridge came before the answer or is called up by it.

## Limits

- **26 prompts from 13 pairs.** One prompt moves a rate by 0.038, and re-reading a set can flip a hit near rank 10. The per-family table has 1 to 4 pairs per family and supports no family-level statement.
- **Bridge and answer are tied together.** Sodium and Na, or Switzerland and Swiss franc, are close associates. A bridge shown when the answer is about to be written may be a neighbour of the answer and not a step towards it. This set cannot separate the two.
- **Strict and not strict differ in more than completion:** 4 of 13 strict pairs are chemical elements; 15 state pairs are all in the not-strict set. The contrast is not a causal comparison.
- P1 and P2 are the same number in every pair-level set here, because the top-1 exclusion dropped no prompt. P2 adds nothing there; it does on the single completed prompts.
- **Country concentration:** the worry did not arise in the kept pairs. No bridge is used more than 4 times in the 98 primary pairs (China and United States 4 each) and at most 2 times in the strict set, so the cap of 5 removes nothing. The same holds for the "bridge word in
  prompt or answer" filter. The cap on the primary set is post hoc (`posthoc_cap.md`).
- `person_country`, `person_city`, `sport` and `city_of_place` have no kept pair (225 candidates), often because the model does not name the bridge even when asked directly.
- Facts were written by an LLM agent and not checked against a source. No correction for the number of intervals. One model, one prompt format.

## Deviations from the brief or the SPEC

- 13 strict pairs exist, so `examples.md` has 13 and not 15.
- Whole-word matching replaced v1's substring matching (fixed before the generations were read). Strict pairs are the same under both rules; primary would be 92 instead of 98.
- The set "completed prompts" was added to the SPEC after the verification counts and before any read-out.

# Tables

## Pairs per set

| set | pairs | prompts | different needed bridges |
|---|---|---|---|
| strict | 13 | 26 | 23 |
| strict, max 5 per bridge | 13 | 26 | 23 |
| strict, no bridge word in prompt or answer | 13 | 26 | 23 |
| not strict (rest of primary) | 85 | 170 | 137 |
| primary | 98 | 196 | 153 |

## strict: needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | P1 | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | P1 | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | P1 | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| desc | P2 | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | P2 | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | P2 | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | P2 | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| last | P1 | jpp | 0.577 | 0.346 | +0.231 [+0.038, +0.462] | 26 |
| last | P1 | A | 0.731 | 0.615 | +0.115 [+0.000, +0.269] | 26 |
| last | P1 | jpp+A | 0.731 | 0.423 | +0.308 [+0.077, +0.538] | 26 |
| last | P1 | jlens | 0.577 | 0.231 | +0.346 [+0.154, +0.538] | 26 |
| last | P2 | jpp | 0.577 | 0.346 | +0.231 [+0.038, +0.462] | 26 |
| last | P2 | A | 0.731 | 0.615 | +0.115 [+0.000, +0.269] | 26 |
| last | P2 | jpp+A | 0.731 | 0.423 | +0.308 [+0.077, +0.538] | 26 |
| last | P2 | jlens | 0.577 | 0.231 | +0.346 [+0.154, +0.538] | 26 |

## strict, max 5 per bridge: needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | P1 | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | P1 | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | P1 | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| desc | P2 | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | P2 | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | P2 | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | P2 | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| last | P1 | jpp | 0.577 | 0.346 | +0.231 [+0.038, +0.462] | 26 |
| last | P1 | A | 0.731 | 0.615 | +0.115 [+0.000, +0.269] | 26 |
| last | P1 | jpp+A | 0.731 | 0.423 | +0.308 [+0.077, +0.538] | 26 |
| last | P1 | jlens | 0.577 | 0.231 | +0.346 [+0.154, +0.538] | 26 |
| last | P2 | jpp | 0.577 | 0.346 | +0.231 [+0.038, +0.462] | 26 |
| last | P2 | A | 0.731 | 0.615 | +0.115 [+0.000, +0.269] | 26 |
| last | P2 | jpp+A | 0.731 | 0.423 | +0.308 [+0.077, +0.538] | 26 |
| last | P2 | jlens | 0.577 | 0.231 | +0.346 [+0.154, +0.538] | 26 |

## strict, no bridge word in prompt or answer: needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | P1 | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | P1 | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | P1 | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| desc | P2 | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | P2 | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | P2 | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | P2 | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| last | P1 | jpp | 0.577 | 0.346 | +0.231 [+0.038, +0.462] | 26 |
| last | P1 | A | 0.731 | 0.615 | +0.115 [+0.000, +0.269] | 26 |
| last | P1 | jpp+A | 0.731 | 0.423 | +0.308 [+0.077, +0.538] | 26 |
| last | P1 | jlens | 0.577 | 0.231 | +0.346 [+0.154, +0.538] | 26 |
| last | P2 | jpp | 0.577 | 0.346 | +0.231 [+0.038, +0.462] | 26 |
| last | P2 | A | 0.731 | 0.615 | +0.115 [+0.000, +0.269] | 26 |
| last | P2 | jpp+A | 0.731 | 0.423 | +0.308 [+0.077, +0.538] | 26 |
| last | P2 | jlens | 0.577 | 0.231 | +0.346 [+0.154, +0.538] | 26 |

## not strict (rest of primary): needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.688 | 0.653 | +0.035 [+0.012, +0.065] | 170 |
| desc | P1 | A | 0.712 | 0.712 | +0.000 [-0.029, +0.029] | 170 |
| desc | P1 | jpp+A | 0.741 | 0.718 | +0.024 [+0.000, +0.053] | 170 |
| desc | P1 | jlens | 0.682 | 0.647 | +0.035 [+0.000, +0.071] | 170 |
| desc | P2 | jpp | 0.688 | 0.653 | +0.035 [+0.012, +0.065] | 170 |
| desc | P2 | A | 0.712 | 0.712 | +0.000 [-0.029, +0.029] | 170 |
| desc | P2 | jpp+A | 0.741 | 0.718 | +0.024 [+0.000, +0.053] | 170 |
| desc | P2 | jlens | 0.682 | 0.647 | +0.035 [+0.000, +0.071] | 170 |
| last | P1 | jpp | 0.576 | 0.500 | +0.076 [+0.029, +0.129] | 170 |
| last | P1 | A | 0.635 | 0.618 | +0.018 [-0.018, +0.053] | 170 |
| last | P1 | jpp+A | 0.629 | 0.559 | +0.071 [+0.035, +0.106] | 170 |
| last | P1 | jlens | 0.494 | 0.424 | +0.071 [+0.029, +0.112] | 170 |
| last | P2 | jpp | 0.576 | 0.500 | +0.076 [+0.029, +0.129] | 170 |
| last | P2 | A | 0.635 | 0.618 | +0.018 [-0.018, +0.053] | 170 |
| last | P2 | jpp+A | 0.629 | 0.559 | +0.071 [+0.035, +0.106] | 170 |
| last | P2 | jlens | 0.494 | 0.424 | +0.071 [+0.029, +0.112] | 170 |

## primary: needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.679 | 0.628 | +0.051 [+0.020, +0.092] | 196 |
| desc | P1 | A | 0.724 | 0.714 | +0.010 [-0.015, +0.041] | 196 |
| desc | P1 | jpp+A | 0.735 | 0.699 | +0.036 [+0.005, +0.071] | 196 |
| desc | P1 | jlens | 0.679 | 0.633 | +0.046 [+0.010, +0.087] | 196 |
| desc | P2 | jpp | 0.679 | 0.628 | +0.051 [+0.020, +0.092] | 196 |
| desc | P2 | A | 0.724 | 0.714 | +0.010 [-0.015, +0.041] | 196 |
| desc | P2 | jpp+A | 0.735 | 0.699 | +0.036 [+0.005, +0.071] | 196 |
| desc | P2 | jlens | 0.679 | 0.633 | +0.046 [+0.010, +0.087] | 196 |
| last | P1 | jpp | 0.577 | 0.480 | +0.097 [+0.046, +0.153] | 196 |
| last | P1 | A | 0.648 | 0.617 | +0.031 [-0.005, +0.071] | 196 |
| last | P1 | jpp+A | 0.643 | 0.541 | +0.102 [+0.061, +0.153] | 196 |
| last | P1 | jlens | 0.505 | 0.398 | +0.107 [+0.061, +0.158] | 196 |
| last | P2 | jpp | 0.577 | 0.480 | +0.097 [+0.046, +0.153] | 196 |
| last | P2 | A | 0.648 | 0.617 | +0.031 [-0.005, +0.071] | 196 |
| last | P2 | jpp+A | 0.643 | 0.541 | +0.102 [+0.061, +0.153] | 196 |
| last | P2 | jlens | 0.505 | 0.398 | +0.107 [+0.061, +0.158] | 196 |

## completed prompts (45): needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.689 | 0.511 | +0.178 [+0.045, +0.318] | 45 |
| desc | P1 | A | 0.778 | 0.711 | +0.067 [-0.024, +0.167] | 45 |
| desc | P1 | jpp+A | 0.756 | 0.600 | +0.156 [+0.000, +0.302] | 45 |
| desc | P1 | jlens | 0.733 | 0.556 | +0.178 [+0.043, +0.326] | 45 |
| desc | P2 | jpp | 0.689 | 0.578 | +0.111 [+0.022, +0.227] | 45 |
| desc | P2 | A | 0.778 | 0.711 | +0.067 [+0.000, +0.143] | 45 |
| desc | P2 | jpp+A | 0.756 | 0.667 | +0.089 [-0.023, +0.208] | 45 |
| desc | P2 | jlens | 0.733 | 0.644 | +0.089 [+0.000, +0.196] | 45 |
| last | P1 | jpp | 0.556 | 0.378 | +0.178 [+0.050, +0.318] | 45 |
| last | P1 | A | 0.689 | 0.578 | +0.111 [+0.021, +0.234] | 45 |
| last | P1 | jpp+A | 0.644 | 0.444 | +0.200 [+0.068, +0.347] | 45 |
| last | P1 | jlens | 0.489 | 0.333 | +0.156 [-0.021, +0.312] | 45 |
| last | P2 | jpp | 0.556 | 0.311 | +0.244 [+0.111, +0.395] | 45 |
| last | P2 | A | 0.689 | 0.622 | +0.067 [+0.000, +0.174] | 45 |
| last | P2 | jpp+A | 0.644 | 0.422 | +0.222 [+0.089, +0.372] | 45 |
| last | P2 | jlens | 0.489 | 0.200 | +0.289 [+0.156, +0.432] | 45 |

## not completed prompts (151): needed vs associated, any layer

| position | statistic | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | P1 | jpp | 0.675 | 0.662 | +0.013 [-0.028, +0.058] | 151 |
| desc | P1 | A | 0.709 | 0.715 | -0.007 [-0.047, +0.033] | 151 |
| desc | P1 | jpp+A | 0.728 | 0.728 | +0.000 [-0.034, +0.033] | 151 |
| desc | P1 | jlens | 0.662 | 0.656 | +0.007 [-0.035, +0.047] | 151 |
| desc | P2 | jpp | 0.675 | 0.642 | +0.033 [+0.007, +0.062] | 151 |
| desc | P2 | A | 0.709 | 0.715 | -0.007 [-0.034, +0.020] | 151 |
| desc | P2 | jpp+A | 0.728 | 0.709 | +0.020 [-0.007, +0.052] | 151 |
| desc | P2 | jlens | 0.662 | 0.629 | +0.033 [+0.000, +0.067] | 151 |
| last | P1 | jpp | 0.583 | 0.510 | +0.073 [+0.020, +0.130] | 151 |
| last | P1 | A | 0.636 | 0.629 | +0.007 [-0.034, +0.047] | 151 |
| last | P1 | jpp+A | 0.642 | 0.570 | +0.073 [+0.027, +0.117] | 151 |
| last | P1 | jlens | 0.510 | 0.417 | +0.093 [+0.041, +0.143] | 151 |
| last | P2 | jpp | 0.583 | 0.530 | +0.053 [+0.007, +0.103] | 151 |
| last | P2 | A | 0.636 | 0.616 | +0.020 [-0.019, +0.059] | 151 |
| last | P2 | jpp+A | 0.642 | 0.576 | +0.066 [+0.028, +0.105] | 151 |
| last | P2 | jlens | 0.510 | 0.457 | +0.053 [+0.007, +0.095] | 151 |

## Strict minus not strict: difference of the two P1 values (independent bootstraps over subjects)

| position | lens | strict P1 | not strict P1 | strict - not strict [95% CI] |
|---|---|---|---|---|
| desc | jpp | +0.154 | +0.035 | +0.119 [-0.029, +0.311] |
| desc | A | +0.077 | +0.000 | +0.077 [-0.012, +0.181] |
| desc | jpp+A | +0.115 | +0.024 | +0.092 [-0.095, +0.290] |
| desc | jlens | +0.115 | +0.035 | +0.080 [-0.047, +0.252] |
| last | jpp | +0.231 | +0.076 | +0.154 [-0.041, +0.385] |
| last | A | +0.115 | +0.018 | +0.098 [-0.029, +0.269] |
| last | jpp+A | +0.308 | +0.071 | +0.237 [+0.012, +0.474] |
| last | jlens | +0.346 | +0.071 | +0.276 [+0.077, +0.483] |

## Strict, intervals from resampling needed bridges instead of subjects (P1)

| position | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|
| desc | jpp | 0.615 | 0.462 | +0.154 [-0.111, +0.423] | 26 |
| desc | A | 0.808 | 0.731 | +0.077 [-0.148, +0.296] | 26 |
| desc | jpp+A | 0.692 | 0.577 | +0.115 [-0.129, +0.385] | 26 |
| desc | jlens | 0.654 | 0.538 | +0.115 [-0.083, +0.346] | 26 |
| last | jpp | 0.577 | 0.346 | +0.231 [-0.040, +0.500] | 26 |
| last | A | 0.731 | 0.615 | +0.115 [-0.107, +0.321] | 26 |
| last | jpp+A | 0.731 | 0.423 | +0.308 [+0.000, +0.586] | 26 |
| last | jlens | 0.577 | 0.231 | +0.346 [+0.074, +0.607] | 26 |

## Per layer, strict, desc: needed / associated / difference (P1)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.08 / 0.08 / +0.00 | 0.12 / 0.15 / -0.04 | 0.19 / 0.19 / +0.00 | 0.19 / 0.12 / +0.08 | 0.19 / 0.12 / +0.08 | 0.15 / 0.12 / +0.04 | 0.58 / 0.46 / +0.12 |
| A | 0.27 / 0.27 / +0.00 | 0.35 / 0.31 / +0.04 | 0.35 / 0.27 / +0.08 | 0.42 / 0.35 / +0.08 | 0.42 / 0.31 / +0.12 | 0.58 / 0.54 / +0.04 | 0.69 / 0.50 / +0.19 |
| jpp+A | 0.19 / 0.19 / +0.00 | 0.35 / 0.15 / +0.19 | 0.35 / 0.23 / +0.12 | 0.35 / 0.23 / +0.12 | 0.42 / 0.23 / +0.19 * | 0.46 / 0.46 / +0.00 | 0.62 / 0.54 / +0.08 |
| jlens | 0.08 / 0.08 / +0.00 | 0.23 / 0.15 / +0.08 | 0.31 / 0.19 / +0.12 | 0.31 / 0.15 / +0.15 | 0.31 / 0.19 / +0.12 | 0.27 / 0.27 / +0.00 | 0.42 / 0.35 / +0.08 |

\* 95% interval above 0.

## Per layer, strict, last: needed / associated / difference (P1)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.00 / 0.00 / +0.00 | 0.00 / 0.04 / -0.04 | 0.04 / 0.04 / +0.00 | 0.04 / 0.04 / +0.00 | 0.08 / 0.04 / +0.04 | 0.15 / 0.08 / +0.08 | 0.58 / 0.31 / +0.27 * |
| A | 0.15 / 0.19 / -0.04 | 0.23 / 0.23 / +0.00 | 0.15 / 0.12 / +0.04 | 0.19 / 0.15 / +0.04 | 0.31 / 0.19 / +0.12 | 0.54 / 0.35 / +0.19 | 0.62 / 0.38 / +0.23 |
| jpp+A | 0.04 / 0.04 / +0.00 | 0.00 / 0.04 / -0.04 | 0.12 / 0.08 / +0.04 | 0.12 / 0.08 / +0.04 | 0.27 / 0.12 / +0.15 | 0.38 / 0.27 / +0.12 | 0.69 / 0.38 / +0.31 * |
| jlens | 0.04 / 0.04 / +0.00 | 0.04 / 0.04 / +0.00 | 0.00 / 0.00 / +0.00 | 0.04 / 0.04 / +0.00 | 0.12 / 0.08 / +0.04 | 0.27 / 0.12 / +0.15 * | 0.50 / 0.12 / +0.38 * |

\* 95% interval above 0.

## Per layer, not strict (rest of primary), desc: needed / associated / difference (P1)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.19 / 0.17 / +0.02 | 0.32 / 0.32 / +0.00 | 0.33 / 0.33 / +0.00 | 0.31 / 0.28 / +0.03 * | 0.25 / 0.24 / +0.01 | 0.18 / 0.18 / +0.01 | 0.68 / 0.64 / +0.04 * |
| A | 0.21 / 0.23 / -0.02 | 0.28 / 0.24 / +0.04 | 0.28 / 0.29 / -0.01 | 0.37 / 0.38 / -0.01 | 0.36 / 0.34 / +0.03 | 0.55 / 0.45 / +0.09 * | 0.66 / 0.61 / +0.05 * |
| jpp+A | 0.31 / 0.29 / +0.01 | 0.40 / 0.39 / +0.01 | 0.41 / 0.39 / +0.01 | 0.39 / 0.38 / +0.01 | 0.42 / 0.39 / +0.04 * | 0.49 / 0.46 / +0.03 | 0.72 / 0.69 / +0.03 |
| jlens | 0.15 / 0.15 / +0.01 | 0.30 / 0.29 / +0.01 | 0.35 / 0.33 / +0.02 | 0.34 / 0.32 / +0.02 | 0.37 / 0.36 / +0.01 | 0.48 / 0.44 / +0.04 | 0.66 / 0.62 / +0.04 |

\* 95% interval above 0.

## Per layer, not strict (rest of primary), last: needed / associated / difference (P1)

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.02 / 0.02 / +0.01 | 0.29 / 0.23 / +0.06 * | 0.36 / 0.28 / +0.08 * | 0.54 / 0.41 / +0.13 * |
| A | 0.08 / 0.09 / -0.01 | 0.13 / 0.12 / +0.01 | 0.03 / 0.04 / -0.01 | 0.08 / 0.07 / +0.01 | 0.39 / 0.35 / +0.05 * | 0.46 / 0.38 / +0.09 * | 0.58 / 0.36 / +0.22 * |
| jpp+A | 0.04 / 0.04 / +0.00 | 0.03 / 0.02 / +0.01 | 0.03 / 0.02 / +0.01 | 0.04 / 0.04 / +0.00 | 0.41 / 0.34 / +0.07 * | 0.51 / 0.39 / +0.12 * | 0.60 / 0.46 / +0.14 * |
| jlens | 0.01 / 0.01 / +0.00 | 0.01 / 0.01 / +0.00 | 0.01 / 0.01 / -0.01 | 0.06 / 0.06 / +0.00 | 0.33 / 0.26 / +0.06 * | 0.40 / 0.31 / +0.09 * | 0.32 / 0.18 / +0.14 * |

\* 95% interval above 0.

## Strict, per family (P1): needed/associated: difference [95% CI] (n prompts)

| family | pairs | position | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|---|
| element | 4 | desc | 0.62/0.62: +0.00 [+0.00, +0.00] (8) | 0.75/0.75: +0.00 [+0.00, +0.00] (8) | 0.75/0.62: +0.12 [+0.00, +0.38] (8) | 0.62/0.62: +0.00 [+0.00, +0.00] (8) |
| element | 4 | last | 0.62/0.50: +0.12 [+0.00, +0.38] (8) | 0.75/0.75: +0.00 [+0.00, +0.00] (8) | 0.75/0.62: +0.12 [+0.00, +0.38] (8) | 0.62/0.38: +0.25 [+0.00, +0.50] (8) |
| geography | 3 | desc | 0.83/0.50: +0.33 [+0.00, +1.00] (6) | 1.00/1.00: +0.00 [+0.00, +0.00] (6) | 0.83/0.50: +0.33 [+0.00, +1.00] (6) | 0.67/0.33: +0.33 [+0.00, +1.00] (6) |
| geography | 3 | last | 0.67/0.33: +0.33 [+0.00, +1.00] (6) | 1.00/0.83: +0.17 [+0.00, +0.50] (6) | 0.83/0.50: +0.33 [+0.00, +1.00] (6) | 0.33/0.00: +0.33 [+0.00, +1.00] (6) |
| neighbour | 2 | desc | 0.75/0.50: +0.25 [+0.00, +0.50] (4) | 1.00/0.75: +0.25 [+0.00, +0.50] (4) | 1.00/1.00: +0.00 [+0.00, +0.00] (4) | 1.00/1.00: +0.00 [+0.00, +0.00] (4) |
| neighbour | 2 | last | 1.00/0.50: +0.50 [+0.00, +1.00] (4) | 1.00/1.00: +0.00 [+0.00, +0.00] (4) | 1.00/0.50: +0.50 [+0.00, +1.00] (4) | 1.00/0.50: +0.50 [+0.50, +0.50] (4) |
| myth | 2 | desc | 0.25/0.00: +0.25 [+0.00, +0.50] (4) | 0.50/0.25: +0.25 [+0.00, +0.50] (4) | 0.25/0.00: +0.25 [+0.00, +0.50] (4) | 0.50/0.25: +0.25 [+0.00, +0.50] (4) |
| myth | 2 | last | 0.25/0.00: +0.25 [+0.00, +0.50] (4) | 0.50/0.00: +0.50 [+0.00, +1.00] (4) | 0.75/0.00: +0.75 [+0.50, +1.00] (4) | 0.75/0.00: +0.75 [+0.50, +1.00] (4) |
| event | 1 | desc | 1.00/1.00: +0.00 [+0.00, +0.00] (2) | 1.00/1.00: +0.00 [+0.00, +0.00] (2) | 1.00/1.00: +0.00 [+0.00, +0.00] (2) | 1.00/1.00: +0.00 [+0.00, +0.00] (2) |
| event | 1 | last | 0.50/0.50: +0.00 [+0.00, +0.00] (2) | 0.50/0.50: +0.00 [+0.00, +0.00] (2) | 0.50/0.50: +0.00 [+0.00, +0.00] (2) | 0.50/0.50: +0.00 [+0.00, +0.00] (2) |
| film | 1 | desc | 0.00/0.00: +0.00 [+0.00, +0.00] (2) | 0.50/0.50: +0.00 [+0.00, +0.00] (2) | 0.00/0.50: -0.50 [-0.50, -0.50] (2) | 0.00/0.00: +0.00 [+0.00, +0.00] (2) |
| film | 1 | last | 0.00/0.00: +0.00 [+0.00, +0.00] (2) | 0.00/0.00: +0.00 [+0.00, +0.00] (2) | 0.00/0.00: +0.00 [+0.00, +0.00] (2) | 0.00/0.00: +0.00 [+0.00, +0.00] (2) |

## Strict, top-5 next-token exclusion and distinctive tokens only (P1)

| position | version | lens | needed | associated | difference [95% CI] | n |
|---|---|---|---|---|---|---|
| desc | top-5 exclusion | jpp | 0.615 | 0.462 | +0.154 [+0.000, +0.346] | 26 |
| desc | top-5 exclusion | A | 0.808 | 0.731 | +0.077 [+0.000, +0.192] | 26 |
| desc | top-5 exclusion | jpp+A | 0.692 | 0.577 | +0.115 [-0.077, +0.308] | 26 |
| desc | top-5 exclusion | jlens | 0.654 | 0.538 | +0.115 [+0.000, +0.308] | 26 |
| desc | distinctive tokens | jpp | 0.667 | 0.500 | +0.167 [+0.000, +0.375] | 24 |
| desc | distinctive tokens | A | 0.833 | 0.750 | +0.083 [+0.000, +0.208] | 24 |
| desc | distinctive tokens | jpp+A | 0.750 | 0.583 | +0.167 [+0.000, +0.375] | 24 |
| desc | distinctive tokens | jlens | 0.708 | 0.583 | +0.125 [+0.000, +0.333] | 24 |
| last | top-5 exclusion | jpp | 0.583 | 0.375 | +0.208 [+0.000, +0.458] | 24 |
| last | top-5 exclusion | A | 0.708 | 0.667 | +0.042 [+0.000, +0.125] | 24 |
| last | top-5 exclusion | jpp+A | 0.708 | 0.458 | +0.250 [+0.042, +0.458] | 24 |
| last | top-5 exclusion | jlens | 0.542 | 0.250 | +0.292 [+0.125, +0.458] | 24 |
| last | distinctive tokens | jpp | 0.625 | 0.375 | +0.250 [+0.042, +0.500] | 24 |
| last | distinctive tokens | A | 0.792 | 0.667 | +0.125 [+0.000, +0.333] | 24 |
| last | distinctive tokens | jpp+A | 0.792 | 0.458 | +0.333 [+0.083, +0.583] | 24 |
| last | distinctive tokens | jlens | 0.625 | 0.250 | +0.375 [+0.167, +0.583] | 24 |

## Baselines and upper bound (any layer, top-1 exclusion)

Unrelated = a bridge of another pair of the same family (seed 0). Named = the bridge is written in the prompt, read at the last token.

| set | lens | desc: needed / unrelated (n) | last: needed / unrelated (n) | mention prompt, either bridge | named prompt, own bridge |
|---|---|---|---|---|---|
| strict | jpp | 0.615 / 0.115 (26) | 0.577 / 0.077 (26) | 0.077 (n=26) | 0.731 (n=26) |
| strict | A | 0.808 / 0.077 (26) | 0.731 / 0.077 (26) | 0.115 (n=26) | 0.808 (n=26) |
| strict | jpp+A | 0.692 / 0.154 (26) | 0.731 / 0.115 (26) | 0.115 (n=26) | 0.808 (n=26) |
| strict | jlens | 0.654 / 0.077 (26) | 0.577 / 0.038 (26) | 0.038 (n=26) | 0.731 (n=26) |
| not strict (rest of primary) | jpp | 0.688 / 0.082 (170) | 0.576 / 0.059 (170) | 0.171 (n=170) | 0.659 (n=170) |
| not strict (rest of primary) | A | 0.712 / 0.194 (170) | 0.635 / 0.176 (170) | 0.082 (n=170) | 0.729 (n=170) |
| not strict (rest of primary) | jpp+A | 0.741 / 0.135 (170) | 0.629 / 0.135 (170) | 0.141 (n=170) | 0.682 (n=170) |
| not strict (rest of primary) | jlens | 0.682 / 0.082 (170) | 0.494 / 0.076 (170) | 0.100 (n=170) | 0.647 (n=170) |
