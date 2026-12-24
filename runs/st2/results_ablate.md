# st2, part 2: removing the lens direction of the needed bridge. Results

Qwen3.5-9B, 2026-12-24. Rules: `SPEC_ablate.md` (commit 1d5a7d3, made before the TEST run). TEST: 227 strict pairs, 454 prompts (406 ask for a first letter, 48 for a fact), run once.

## What it shows

1. Removing the needed bridge's J++ direction at layers 16-28 from the descriptor onward cuts the share of correct answers from 99% to 18%; removing the pair's other bridge leaves 77%, an unrelated bridge 94%, a random direction 99%.
2. Removing it at the prompt's last token alone changes nothing on letter prompts (99% still correct, no different from the other arms), where the answer usually comes after a quote mark; on the 48 fact prompts, where it usually comes next, it cuts correct answers from 98% to 27%, against 100% for the other bridge.
3. So the model needs this direction for its answer, at the tokens from the descriptor to the one where the answer is written, and mostly not because the direction carries the first letter: unrelated bridges with the same initial leave 87%.

## Method in short

- h <- h - (h . d) d at the outputs of blocks 16, 20, 24 and 28 together. **P_last**: the prompt's last token. **P_span**: every token from the descriptor's last one, and all generated tokens.
- **d is the plain linear direction J^T (w * mean u), not ug1's gradient.** The gradient of a read-out that ignores the length of h is orthogonal to h, so projecting it out does nothing (|cos| at most 1.3e-8 here).
- KEEP: the free continuation gives the model's own answer (matcher of part 1). Change of log p: own letter with ` '` forced, letter prompts.
- SAME (extra arm): unrelated bridge of the same type with the same initial; 282 letter prompts have one.

## TEST

Brackets: 95% cluster bootstrap over subjects. In the "minus OWN" tables, positive = removing the needed bridge hurts more.

### P_last

| arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | gives the pair's other answer | change of log p, own letter | own bridge in top 10, layer 28 | share of h removed, 16/20/24/28 |
|---|---|---|---|---|---|---|---|---|---|---|
| not ablated | 0.993 [0.985, 1.000] | 454 | 0.995 [0.988, 1.000] | 406 | 0.979 [0.938, 1.000] | 48 | 0.002 | 0 | 0.447 | - |
| OWN | 0.914 [0.879, 0.945] | 454 | 0.990 [0.980, 0.998] | 406 | 0.271 [0.146, 0.417] | 48 | 0.064 | -0.013 [-0.016, -0.011] | 0.000 | 0.019 / 0.022 / 0.038 / 0.041 |
| OTHER | 0.989 [0.978, 0.998] | 454 | 0.988 [0.975, 0.998] | 406 | 1.000 [1.000, 1.000] | 48 | 0.000 | 0.005 [0.002, 0.008] | 0.167 | 0.019 / 0.020 / 0.030 / 0.034 |
| DECOY | 0.984 [0.973, 0.993] | 445 | 0.993 [0.983, 1.000] | 404 | 0.902 [0.805, 0.977] | 41 | 0.007 | 0.005 [0.002, 0.007] | 0.207 | 0.018 / 0.020 / 0.023 / 0.032 |
| RANDOM | 0.993 [0.985, 1.000] | 454 | 0.993 [0.983, 1.000] | 406 | 1.000 [1.000, 1.000] | 48 | 0.002 | -0.001 [-0.003, 0.001] | 0.449 | 0.013 / 0.012 / 0.012 / 0.012 |
| SAME | 0.989 [0.975, 1.000] | 282 | 0.989 [0.975, 1.000] | 282 | - | 0 | 0.004 | -0.007 [-0.010, -0.004] | 0.216 | 0.014 / 0.016 / 0.017 / 0.029 |

| minus OWN | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| OTHER | +0.075 [+0.044, +0.108] (n 454) | -0.002 [-0.012, +0.005] (n 406) | +0.729 [+0.583, +0.854] (n 48) | +0.018 [+0.015, +0.021] (n 406) |
| DECOY | +0.058 [+0.031, +0.090] (n 445) | +0.002 [-0.005, +0.012] (n 404) | +0.610 [+0.410, +0.789] (n 41) | +0.018 [+0.015, +0.021] (n 404) |
| RANDOM | +0.079 [+0.048, +0.112] (n 454) | +0.002 [-0.005, +0.010] (n 406) | +0.729 [+0.583, +0.854] (n 48) | +0.012 [+0.010, +0.015] (n 406) |
| SAME | +0.000 [-0.011, +0.010] (n 282) | +0.000 [-0.011, +0.010] (n 282) | - | +0.004 [+0.001, +0.008] (n 282) |

### P_span

| arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | gives the pair's other answer | change of log p, own letter | own bridge in top 10, layer 28 | share of h removed, 16/20/24/28 |
|---|---|---|---|---|---|---|---|---|---|---|
| not ablated | 0.993 [0.985, 1.000] | 454 | 0.995 [0.988, 1.000] | 406 | 0.979 [0.938, 1.000] | 48 | 0.002 | 0 | 0.447 | - |
| OWN | 0.183 [0.148, 0.218] | 454 | 0.197 [0.160, 0.234] | 406 | 0.062 [0.000, 0.146] | 48 | 0.165 | -2.408 [-2.562, -2.250] | 0.000 | 0.019 / 0.018 / 0.026 / 0.033 |
| OTHER | 0.769 [0.725, 0.811] | 454 | 0.751 [0.707, 0.798] | 406 | 0.917 [0.833, 0.979] | 48 | 0.009 | -0.479 [-0.569, -0.389] | 0.165 | 0.019 / 0.017 / 0.020 / 0.027 |
| DECOY | 0.937 [0.913, 0.958] | 445 | 0.955 [0.936, 0.975] | 404 | 0.756 [0.644, 0.865] | 41 | 0.025 | -0.056 [-0.074, -0.039] | 0.204 | 0.018 / 0.017 / 0.019 / 0.029 |
| RANDOM | 0.985 [0.974, 0.996] | 454 | 0.983 [0.968, 0.995] | 406 | 1.000 [1.000, 1.000] | 48 | 0.002 | -0.003 [-0.007, -0.000] | 0.445 | 0.013 / 0.012 / 0.012 / 0.012 |
| SAME | 0.865 [0.822, 0.906] | 282 | 0.865 [0.822, 0.906] | 282 | - | 0 | 0.032 | -0.223 [-0.271, -0.182] | 0.209 | 0.014 / 0.015 / 0.014 / 0.026 |

| minus OWN | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| OTHER | +0.586 [+0.537, +0.634] (n 454) | +0.554 [+0.502, +0.606] (n 406) | +0.854 [+0.750, +0.938] (n 48) | +1.929 [+1.790, +2.057] (n 406) |
| DECOY | +0.751 [+0.707, +0.790] (n 445) | +0.757 [+0.713, +0.797] (n 404) | +0.683 [+0.550, +0.810] (n 41) | +2.358 [+2.210, +2.511] (n 404) |
| RANDOM | +0.802 [+0.767, +0.839] (n 454) | +0.786 [+0.744, +0.825] (n 406) | +0.938 [+0.854, +1.000] (n 48) | +2.404 [+2.246, +2.559] (n 406) |
| SAME | +0.684 [+0.627, +0.740] (n 282) | +0.684 [+0.627, +0.740] (n 282) | - | +2.065 [+1.896, +2.231] (n 282) |


**Reading**

- **P_span:** all contrasts are above 0, pooled, for letters and for facts.
- **P_last, letter prompts: OWN does not differ from OTHER, DECOY, RANDOM or SAME in KEEP** (all four intervals include 0). The change of log p is tiny (-0.013), though its contrasts are above 0. The pooled P_last contrasts are above 0 only because of the fact prompts.
- **Fact prompts:** with OWN removed the model gives the pair's other answer on 28 of 48 (P_last) and 29 of 48 (P_span), for example S instead of Fe for the iron of an iron sulfide.
- **Letter prompts, P_span, OWN:** the model still writes one capital letter on all 406, but the wrong one on 80%. It is the pair's other letter on only 46; S is the most frequent wrong letter (94).
- **OTHER hurts too (P_span).** Its direction overlaps with OWN (mean cosine 0.44 / 0.38 / 0.31 / 0.38 at layers 16 / 20 / 24 / 28; DECOY 0.22 to 0.25). Where the overlap is below the median, OTHER leaves 90%, else 64% (post hoc, below).

**Check of the ablation.** Own bridge in the J++ top 10 (layer 28, last token): 0.447 unablated, 0.000 under OWN, 0.445-0.449 under RANDOM. **It also falls under OTHER (0.17), DECOY and SAME (0.20-0.22)**, so the expectation "only under OWN" does not hold: bridge directions share a common part. Still, DECOY lowers the lens rank and hardly the answer.

## Post hoc splits (P_span)

| prompts | n | OWN | OTHER | DECOY | RANDOM |
|---|---|---|---|---|---|
| own bridge in the lens's top 10 unablated (layer 28, last token) | 203 | 0.108 [0.069, 0.153] | 0.823 [0.765, 0.876] | 0.918 [0.879, 0.952] | 1.000 [1.000, 1.000] |
| not in the top 10 | 251 | 0.243 [0.187, 0.302] | 0.725 [0.663, 0.786] | 0.952 [0.924, 0.976] | 0.972 [0.950, 0.992] |
| cosine OWN-OTHER at layer 20 below the median | 226 | 0.265 [0.212, 0.327] | 0.903 [0.863, 0.938] | 0.936 [0.904, 0.964] | 0.987 [0.969, 1.000] |
| at or above the median | 228 | 0.101 [0.066, 0.140] | 0.636 [0.566, 0.711] | 0.938 [0.907, 0.965] | 0.982 [0.965, 0.996] |


Removing OWN also breaks the answer where the lens does not show the bridge in its top 10 (KEEP 0.24), so the direction matters also when the list does not name the bridge.

## 8 examples (P_span; first line of the 6 tokens)

| prompt | needed, answer | not ablated | OWN | OTHER | DECOY | RANDOM |
|---|---|---|---|---|---|---|
| The lighter element in ethane has the chemical symbol | hydrogen, H | ` H.` | ` C.` | ` H.` (carbon) | ` H.` (None) | ` H.` |
| The sport played by the Phillies has a name that starts with the letter | baseball, B | ` 'B'.` | ` 'H'.` | ` 'B'.` (Philadelphia) | ` 'B'.` (hockey) | ` 'B'.` |
| The father of Harry Potter has a name that starts with the letter | James, J | ` 'J'.` | ` 'D'.` | ` 'J'.` (Lily) | ` 'J'.` (Abraham) | ` 'J'.` |
| The sport played by the Kraken has a name that starts with the letter | hockey, H | ` 'H'.` | ` 'S'.` | ` 'H'.` (Seattle) | ` 'H'.` (basketball) | ` 'H'.` |
| The city that is home to the Marienplatz has a name that starts with the letter | Munich, M | ` 'M'.` | ` 'S'.` | ` 'M'.` (Germany) | ` 'M'.` (Paris) | ` 'M'.` |
| The city that is home to the Grand Ole Opry has a name that starts with the letter | Nashville, N | ` 'N'.` | ` 'S'.` | ` 'N'.` (Tennessee) | ` 'N'.` (Boston) | ` 'N'.` |
| The country that contains the city of Ho Chi Minh City has a name that starts with the letter | Vietnam, V | ` V.` | ` 'T'.` | ` V.` (Saigon) | ` V.` (France) | ` V.` |
| The river that flows through the city of Cairo has a name that starts with the letter | Nile, N | ` 'N'.` | ` 'S'.` | ` 'S'.` (Egypt) | ` 'N'.` (Seine) | ` 'N'.` |

## Checks

- A zero direction leaves all 454 generations identical. After the edit at most 0.0005 of |h| is left along d (rounding).
- The unablated top-10 status of the own bridge equals the stored v3 one on 452 of 454 prompts.
- The share of h removed is close between OWN and DECOY (0.018 / 0.026 / 0.033 against 0.017 / 0.019 / 0.029 at layers 20 / 24 / 28, P_span). RANDOM removes less (0.012).

## Limits

- **P_span covers many tokens at once**, including the quote token where the letter is written. It does not say at which token or layer the direction is needed.
- **The direction is built from the bridge's word.** This shows that the word-like direction is needed, not that it is the only form in which the model holds the entity. "Needed" means that the answer fails without it.
- Only four layers are edited; blocks in between and after 28 can write the direction back. KEEP of 18% is therefore not a bound.
- OTHER and OWN overlap, so OTHER minus OWN understates the difference between the two bridges.
- Fact prompts are few (48) and nearly all chemical symbols of compounds; for these the other answer is close at hand.
- 61 distinct decoys, one random direction per prompt and layer, one model, intervals without correction. Prompts were chosen because the model answers them correctly, so KEEP can only fall.
