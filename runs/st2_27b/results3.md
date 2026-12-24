# st2_27b, part 3: a size-matched control, Qwen3.6-27B. Results

2026-12-24. Rules: `SPEC3.md` (commit 35293cf, before the run). 250 strict pairs not used in parts 1 and 2, 500 prompts, all with a first-letter answer, P_span, read once.

## What it shows

1. Removing the needed bridge's J++ direction leaves 29% correct answers; subtracting a vector of the same length along an unrelated noun's direction leaves 99%, and along a random direction 100%.
2. So the drop does not come from the amount of h that is changed, but from which direction is changed.
3. The matched arms changed h more than the OWN run did (3.6% and 3.7% of |h|^2 over the four layers, against 1.5%), and still did almost nothing.

## KEEP (the model still gives its own answer), P_span

Brackets: 95% cluster bootstrap over subjects.

| arm | KEEP (n 500) | pair's other answer | change of log p, own letter |
|---|---|---|---|
| not ablated | 0.998 [0.994, 1.000] | 0.000 | 0 |
| OWN | 0.290 [0.254, 0.328] | 0.082 | -3.526 [-3.747, -3.297] |
| MATCHED-WORD | 0.992 [0.984, 0.998] | 0.000 | -0.032 [-0.061, -0.010] |
| MATCHED-RANDOM | 0.998 [0.994, 1.000] | 0.000 | -0.003 [-0.007, 0.001] |
| OTHER | 0.910 [0.886, 0.934] | 0.004 | -0.291 [-0.386, -0.206] |

## Contrasts

Positive = OWN hurts more. MATCHED-WORD - OWN and MATCHED-RANDOM - OWN in KEEP are confirmatory: both intervals are above 0. OTHER - OWN is for reference.

| contrast | KEEP | change of log p, own letter |
|---|---|---|
| MATCHED-WORD - OWN | +0.702 [+0.664, +0.736] | +3.494 [+3.262, +3.716] |
| MATCHED-RANDOM - OWN | +0.708 [+0.670, +0.744] | +3.523 [+3.295, +3.744] |
| OTHER - OWN | +0.620 [+0.578, +0.662] | +3.235 [+3.001, +3.467] |

## Check of the removed length

Share of |h|^2 subtracted, in %, mean over the edited prompt tokens; generated tokens in their own column.

| arm | layer 32 | 40 | 48 | 56 | sum | generated tokens, sum | length subtracted / length of the OWN component, min-max | overshoot, share of prompt tokens |
|---|---|---|---|---|---|---|---|---|
| OWN | 0.318 | 0.606 | 0.069 | 0.519 | 1.511 | 0.502 | - | - |
| MATCHED-WORD | 0.318 | 1.081 | 0.685 | 1.481 | 3.565 | 1.587 | 1.0000-1.0000 | 0.74 / 0.82 / 0.89 / 0.92 |
| MATCHED-RANDOM | 0.318 | 1.143 | 0.737 | 1.486 | 3.684 | 1.610 | 1.0000-1.0000 | 0.87 / 0.95 / 0.92 / 0.92 |
| OTHER | 0.284 | 0.342 | 0.053 | 0.151 | 0.829 | 0.332 | - | - |

- The length subtracted equals |h . d_OWN| at every edited token (ratio 1.0000).
- **The match is to the h of the matched run, not to the OWN run.** At layer 32 the amounts are equal (0.318). From layer 40 on, the matched arms subtract more, because there the needed bridge's direction was not removed earlier and is still large. This holds on all 500 prompts, summed over the layers. It works against the matched arms, not for them.
- **Overshoot is the rule:** on 74 to 95% of the edited prompt tokens the component along the noun or random direction is shorter than the length subtracted, so it changes sign instead of going to 0.

## Limits

- All units ask for a first letter (144 of 250 pairs are city-continent). The size-matched control was not run on chemical symbols or capitals.
- One noun and one random direction per prompt (for the random one, per layer).
- The noun's direction overlaps a little with OWN (mean cosine 0.10 / 0.12 / 0.09 / 0.03).
- As in parts 1 and 2: four layers and all tokens at once, prompts chosen because the model answers them, no correction for several intervals.

## Gates

Not ablated 499 of 500 correct; a zero direction leaves 500 of 500 generations identical; largest |cos(h, d)| left after a random direction is removed 0.0004.

## Files

`scripts/st2_27b/s27_ablate3.py`, `s27_analyze3.py`; raw output `.hf27/st2_27b/ablate3.json` (not in git).
