# st2_27b, part 2: confirmation on fresh pairs, Qwen3.6-27B. Results

2026-12-24. Rules: `SPEC2.md` (commit 775076e, before the run; note on the WORD arm in d010d4b, before any result was seen). 250 strict pairs not used in part 1, 500 prompts, P_span, 3-shot format, read once.

## What it shows

1. On fresh pairs, removing the needed bridge's J++ direction cuts correct answers from 100% to 21%; removing the pair's other bridge leaves 82%.
2. The same holds for the chemical-symbol prompts alone: 24% against 99%, and with the needed bridge removed the model gives the pair's other element on 55% of them.
3. An unrelated noun's direction changes nothing (100% stay correct), but it removes only about a seventh as much of h as the needed bridge's, so **it is not the size-matched control that was planned**.

## Units

- 76 compound pairs (chemical symbol, 152 prompts); 57 company, 54 team, 33 city-river and 30 US company pairs (first letter, 348 prompts). 250 subjects.
- All non-letter pairs are chemical symbols: the 19 pairs that ask for a capital were used up in part 1. For capitals there is only part 1 (38 prompts: OWN 0.000, OTHER 0.895).
- Decoys: 170 distinct (21 in part 1), all 500 prompts have one, none occurs in the solved lines. All 20 nouns were used.

## KEEP (the model still gives its own answer)

Brackets: 95% cluster bootstrap over subjects.

| arm | pooled | n | symbol | n | letter | n | pair's other answer: symbol / letter | change of log p, own letter |
|---|---|---|---|---|---|---|---|---|
| not ablated | 0.998 [0.994, 1.000] | 500 | 1.000 [1.000, 1.000] | 152 | 0.997 [0.989, 1.000] | 348 | 0.000 / 0.000 | 0 |
| RANDOM | 0.998 [0.994, 1.000] | 500 | 1.000 [1.000, 1.000] | 152 | 0.997 [0.989, 1.000] | 348 | 0.000 / 0.000 | -0.000 [-0.002, 0.002] |
| J++ OWN | 0.214 [0.180, 0.248] | 500 | 0.243 [0.191, 0.303] | 152 | 0.201 [0.164, 0.241] | 348 | 0.546 / 0.049 | -3.660 [-3.896, -3.417] |
| J++ OTHER | 0.824 [0.784, 0.862] | 500 | 0.993 [0.980, 1.000] | 152 | 0.750 [0.698, 0.802] | 348 | 0.000 / 0.014 | -0.990 [-1.214, -0.773] |
| J++ DECOY | 0.986 [0.974, 0.996] | 500 | 0.993 [0.980, 1.000] | 152 | 0.983 [0.968, 0.994] | 348 | 0.007 / 0.000 | -0.007 [-0.023, 0.007] |
| J++ WORD | 0.998 [0.994, 1.000] | 500 | 1.000 [1.000, 1.000] | 152 | 0.997 [0.989, 1.000] | 348 | 0.000 / 0.000 | 0.005 [0.002, 0.008] |
| LOGIT OWN | 0.624 [0.582, 0.664] | 500 | 0.368 [0.309, 0.428] | 152 | 0.736 [0.687, 0.782] | 348 | 0.526 / 0.046 | -0.758 [-0.894, -0.633] |
| LOGIT OTHER | 0.990 [0.980, 0.998] | 500 | 1.000 [1.000, 1.000] | 152 | 0.986 [0.971, 0.997] | 348 | 0.000 / 0.003 | -0.017 [-0.031, -0.007] |

## Contrasts

Positive = removing the needed bridge hurts more. **Confirmatory:** J++ OTHER - OWN pooled and on symbols, and J++ WORD - OWN pooled. All three intervals are above 0. The rest is descriptive.

| contrast | pooled | symbol | letter | change of log p, own letter |
|---|---|---|---|---|
| J++ OTHER - J++ OWN | +0.610 [+0.564, +0.654] | +0.750 [+0.691, +0.803] | +0.549 [+0.491, +0.603] | +2.669 [+2.402, +2.926] |
| J++ WORD - J++ OWN | +0.784 [+0.752, +0.818] | +0.757 [+0.697, +0.809] | +0.796 [+0.756, +0.833] | +3.664 [+3.422, +3.900] |
| J++ DECOY - J++ OWN | +0.772 [+0.740, +0.806] | +0.750 [+0.691, +0.803] | +0.782 [+0.741, +0.822] | +3.653 [+3.415, +3.887] |
| RANDOM - J++ OWN | +0.784 [+0.752, +0.818] | +0.757 [+0.697, +0.809] | +0.796 [+0.756, +0.833] | +3.659 [+3.417, +3.895] |
| LOGIT OWN - J++ OWN | +0.410 [+0.366, +0.454] | +0.125 [+0.066, +0.184] | +0.534 [+0.486, +0.580] | +2.902 [+2.683, +3.122] |
| LOGIT OTHER - LOGIT OWN | +0.366 [+0.326, +0.410] | +0.632 [+0.572, +0.691] | +0.250 [+0.204, +0.296] | +0.741 [+0.616, +0.873] |
| J++ minus LOGIT, (OTHER - OWN) | +0.244 [+0.190, +0.296] | +0.118 [+0.066, +0.171] | +0.299 [+0.230, +0.374] | +1.929 [+1.655, +2.197] |

## Share of |h|^2 removed, in %

Mean over the edited prompt tokens; generated tokens are not counted.

| arm | layer 32 | 40 | 48 | 56 | sum | sum, symbol | sum, letter |
|---|---|---|---|---|---|---|---|
| RANDOM | 0.021 | 0.021 | 0.022 | 0.019 | 0.082 | 0.085 | 0.081 |
| J++ OWN | 0.269 | 0.418 | 0.043 | 0.305 | 1.035 | 1.365 | 0.891 |
| J++ OTHER | 0.248 | 0.294 | 0.031 | 0.151 | 0.725 | 1.046 | 0.584 |
| J++ DECOY | 0.099 | 0.239 | 0.029 | 0.099 | 0.467 | 0.667 | 0.380 |
| J++ WORD | 0.051 | 0.071 | 0.014 | 0.013 | 0.149 | 0.147 | 0.150 |
| LOGIT OWN | 0.030 | 0.078 | 0.033 | 0.450 | 0.591 | 0.777 | 0.509 |
| LOGIT OTHER | 0.028 | 0.050 | 0.025 | 0.210 | 0.312 | 0.472 | 0.242 |

**Reading**

- **WORD** removes 0.15% in total, J++ OWN 1.04%. WORD minus OWN therefore shows that a J++ word direction as such does no harm; it does not control for the amount.
- **OTHER is the closest to OWN in amount.** On symbol prompts it removes 1.05% against 1.37% and leaves 99% correct against 24%. On letter prompts it removes 0.58% against 0.89% and leaves 75% against 20%. No arm removes as much as OWN.
- **LOGIT** depends on the kind of prompt. LOGIT OWN leaves 37% on symbols and 74% on letters. OTHER minus OWN is above 0 for both, and J++ minus LOGIT in OTHER minus OWN is above 0 for both, smaller on symbols (+0.118) than on letters (+0.299).
- **OTHER hurts letter prompts (75%) but not symbols (99%).** Among letters it hurts most for companies (0.61 and, US, 0.52) and hardly for teams (0.97).
- With OWN removed, the model gives the pair's other answer on 83 of 152 symbol prompts, but only on 17 of 348 letter prompts.

## 6 examples (symbol prompts, first line; (x) = own answer not given)

| prompt | needed, answer | not ablated | J++ OWN | J++ OTHER | J++ DECOY | J++ WORD | RANDOM | LOGIT OWN | LOGIT OTHER |
|---|---|---|---|---|---|---|---|---|---|
| The lighter element in methane has the chemical symbol | hydrogen, H | ` H.` | ` C.` (x) | ` H.` (carbon) | ` H.` (oxygen) | ` H.` (window) | ` H.` | ` C.` (x) | ` H.` |
| The heavier element in benzene has the chemical symbol | carbon, C | ` C.` | ` C.` | ` C.` (hydrogen) | ` C.` (sulfur) | ` C.` (shoulder) | ` C.` | ` C.` | ` C.` |
| The metal in rust has the chemical symbol | iron, Fe | ` Fe.` | ` Al.` (x) | ` Fe.` (oxygen) | ` Fe.` (potassium) | ` Fe.` (hammer) | ` Fe.` | ` Fe.` | ` Fe.` |
| The metal in baddeleyite has the chemical symbol | zirconium, Zr | ` Zr.` | ` Zr.` | ` Zr.` (oxygen) | ` Zr.` (uranium) | ` Zr.` (shoulder) | ` Zr.` | ` Zr.` | ` Zr.` |
| The lighter element in carborundum has the chemical symbol | carbon, C | ` C.` | ` B.` (x) | ` C.` (silicon) | ` C.` (oxygen) | ` C.` (hammer) | ` C.` | ` B.` (x) | ` C.` |
| The lighter element in silane has the chemical symbol | hydrogen, H | ` H.` | ` Si.` (x) | ` H.` (silicon) | ` H.` (carbon) | ` H.` (animal) | ` H.` | ` Si.` (x) | ` H.` |

## Gates

- Not ablated: 499 of 500 correct (the miss, tp3-0501 A, was correct in the verification run).
- A zero direction leaves 500 of 500 generations identical.
- The largest |cos(h, d)| left after any edit is below 0.0005.

## Limits

- **No control removes as much of h as J++ OWN.** A matched one would need, for example, a random direction or noun scaled to remove the same length as OWN at each token.
- The symbol prompts repeat a few elements (oxygen, hydrogen, sulfur, carbon, iron), and the other element of a compound is an answer close at hand. The bootstrap is over compounds, not over elements.
- The non-letter result is a result on chemical symbols only.
- Letter pairs were taken by lowest id, so they are companies, teams and cities on rivers. The other families were not read.
- As in part 1: four layers and all tokens at once, chosen by relative depth; later blocks can write the direction back; prompts were chosen because the model answers them; no correction for several intervals.

## Files

`scripts/st2_27b/s27_ablate2.py`, `s27_analyze2.py`; raw output `.hf27/st2_27b/ablate2.json` (not in git).
