# st2_27b: removing the lens direction of the needed bridge, on Qwen3.6-27B. Results

2026-12-24. Rules: `SPEC.md` (commit 46c98e1, made before any ablation on this model). Units: the 250 strict pairs with the lowest ids, 500 prompts (462 ask for a first letter, 38 for a capital), read once.

## What it shows

1. Removing the needed bridge's J++ direction at four layers, from the descriptor onward, cuts the 27B's correct answers from 100% to 33%; removing the pair's other bridge leaves 84%, an unrelated bridge 99%, a random direction 100%.
2. The confirmatory contrast, OTHER minus OWN, is **+0.512 [+0.462, +0.560]: interval above 0**, close to the 9B's +0.586 and +0.558.
3. One thing differs from the 9B: the bridge's plain unembedding direction (LOGIT, no lens) does much less here, 89% still correct against 37% on the 9B.

## Method in short

- h <- h - (h . d) d at the outputs of blocks 32, 40, 48 and 56 of 64 (on the 9B: 16, 20, 24 and 28 of 32). d = unit(M^T (w * mean u)), M = the released J++ matrix, or the identity for LOGIT.
- **P_span**: every token from the descriptor's last one, and all generated tokens. **P_last**: the prompt's last token only.
- **OWN**: the needed bridge. **OTHER**: the pair's other bridge. **DECOY**: an unrelated bridge of the same type. **RANDOM**: a random direction, the same for both lenses.
- **KEEP**: the model still gives its own answer in 6 greedy tokens.
- Prompt format v2: three solved lines of other pairs come first (the earlier format choice for the 27B). The 9B used "Fact: " (v1), so the same arms were also run on 250 strict pairs in v1.

## Counts

1,362 candidate pairs; 1,324 have a v2 version; 928 kept; 856 strict; 250 used. In v1: 758 kept, 673 strict, 250 used. (9B: 680 kept, 475 strict.) By kind of second hop: `verify.md`.

## 9B and 27B side by side (KEEP, P_span, pooled)

| arm | 9B, v1, TEST (n 454) | 9B, v1, HALF 2 (n 416) | **27B, v2, main (n 500)** | 27B, v1 (n 500) |
|---|---|---|---|---|
| not ablated | 0.993 | 0.998 | **1.000** | 0.998 |
| J++ OWN | 0.183 [0.148, 0.218] | 0.236 [0.197, 0.274] | **0.326 [0.282, 0.370]** | 0.190 [0.156, 0.224] |
| J++ OTHER | 0.769 [0.725, 0.811] | 0.793 [0.750, 0.834] | **0.838 [0.794, 0.876]** | 0.748 [0.702, 0.792] |
| J++ DECOY | 0.937 [0.913, 0.958] | not run | **0.990 [0.980, 0.998]** | 0.965 [0.948, 0.980] |
| RANDOM | 0.985 [0.974, 0.996] | 0.988 [0.976, 0.998] | **1.000 [1.000, 1.000]** | 0.996 [0.990, 1.000] |
| J++ OTHER - OWN | +0.586 [+0.537, +0.634] | +0.558 [+0.510, +0.608] | **+0.512 [+0.462, +0.560]** | +0.558 [+0.510, +0.604] |
| LOGIT OWN | not run | 0.370 [0.329, 0.411] | **0.888 [0.860, 0.916]** | 0.718 [0.678, 0.754] |
| LOGIT OTHER | not run | 0.950 [0.928, 0.969] | **0.998 [0.994, 1.000]** | 0.990 [0.980, 0.998] |
| LOGIT OTHER - OWN | not run | +0.579 [+0.536, +0.620] | **+0.110 [+0.082, +0.140]** | +0.272 [+0.238, +0.312] |

The columns use different prompts. On the 264 prompts (all letters) that the 27B v1 set shares with the 9B runs, J++, P_span:

| model | not ablated | OWN | OTHER | OTHER - OWN |
|---|---|---|---|---|
| 9B | 1.000 [1.000, 1.000] | 0.140 [0.102, 0.182] | 0.727 [0.667, 0.788] | +0.587 [+0.523, +0.652] |
| 27B | 0.996 [0.985, 1.000] | 0.189 [0.144, 0.239] | 0.818 [0.761, 0.871] | +0.629 [+0.561, +0.693] |

27B minus 9B: OWN +0.049 [+0.008, +0.095]; OTHER - OWN +0.042 [-0.015, +0.102], which includes 0.

## Main set (v2), P_span

Brackets: 95% cluster bootstrap over subjects. In the contrasts, positive = removing the needed bridge hurts more. Only "J++: OTHER - OWN", KEEP, pooled is confirmatory.

| lens | arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | pair's other answer | change of log p, own letter | share of h removed, 32/40/48/56 |
|---|---|---|---|---|---|---|---|---|---|---|
| - | not ablated | 1.000 [1.000, 1.000] | 500 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | 0 | - |
| - | RANDOM | 1.000 [1.000, 1.000] | 500 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | -0.000 [-0.001, 0.000] | 0.011 / 0.012 / 0.012 / 0.011 |
| J++ | OWN | 0.326 [0.282, 0.370] | 500 | 0.353 [0.305, 0.398] | 462 | 0.000 [0.000, 0.000] | 38 | 0.140 | -2.916 [-3.156, -2.691] | 0.022 / 0.067 / 0.025 / 0.114 |
| J++ | OTHER | 0.838 [0.794, 0.876] | 500 | 0.833 [0.788, 0.872] | 462 | 0.895 [0.763, 1.000] | 38 | 0.004 | -0.658 [-0.851, -0.491] | 0.022 / 0.046 / 0.021 / 0.068 |
| J++ | DECOY | 0.990 [0.980, 0.998] | 494 | 0.991 [0.983, 0.998] | 462 | 0.969 [0.900, 1.000] | 32 | 0.000 | -0.013 [-0.034, 0.002] | 0.024 / 0.051 / 0.018 / 0.049 |
| LOGIT | OWN | 0.888 [0.860, 0.916] | 500 | 0.898 [0.870, 0.926] | 462 | 0.763 [0.605, 0.895] | 38 | 0.056 | -0.367 [-0.460, -0.281] | 0.009 / 0.021 / 0.014 / 0.115 |
| LOGIT | OTHER | 0.998 [0.994, 1.000] | 500 | 0.998 [0.994, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | -0.003 [-0.007, 0.001] | 0.009 / 0.015 / 0.012 / 0.064 |
| LOGIT | DECOY | 1.000 [1.000, 1.000] | 494 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 32 | 0.000 | -0.002 [-0.003, -0.001] | 0.006 / 0.014 / 0.006 / 0.042 |

| contrast | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| J++: OTHER - OWN | +0.512 [+0.462, +0.560] | +0.481 [+0.433, +0.530] | +0.895 [+0.763, +1.000] | +2.259 [+2.075, +2.460] |
| J++: DECOY - OWN | +0.660 [+0.615, +0.700] | +0.639 [+0.595, +0.686] | +0.969 [+0.900, +1.000] | +2.903 [+2.678, +3.147] |
| J++: RANDOM - OWN | +0.674 [+0.630, +0.718] | +0.647 [+0.602, +0.695] | +1.000 [+1.000, +1.000] | +2.916 [+2.691, +3.155] |
| LOGIT: OTHER - OWN | +0.110 [+0.082, +0.140] | +0.100 [+0.071, +0.128] | +0.237 [+0.105, +0.395] | +0.364 [+0.279, +0.456] |
| LOGIT: DECOY - OWN | +0.109 [+0.081, +0.138] | +0.102 [+0.074, +0.130] | +0.219 [+0.086, +0.394] | +0.365 [+0.279, +0.458] |
| LOGIT: RANDOM - OWN | +0.112 [+0.084, +0.140] | +0.102 [+0.074, +0.130] | +0.237 [+0.105, +0.395] | +0.367 [+0.281, +0.459] |
| LOGIT - J++, KEEP(OWN) | +0.562 [+0.514, +0.612] | +0.545 [+0.496, +0.600] | +0.763 [+0.605, +0.895] | +2.549 [+2.336, +2.773] |
| J++ - LOGIT, (OTHER - OWN) | +0.402 [+0.348, +0.460] | +0.381 [+0.327, +0.439] | +0.658 [+0.474, +0.816] | +1.895 [+1.696, +2.106] |

## Main set (v2), P_last

| lens | arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | pair's other answer | change of log p, own letter | share of h removed, 32/40/48/56 |
|---|---|---|---|---|---|---|---|---|---|---|
| - | not ablated | 1.000 [1.000, 1.000] | 500 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | 0 | - |
| - | RANDOM | 1.000 [1.000, 1.000] | 500 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | 0.000 [-0.000, 0.001] | 0.011 / 0.012 / 0.012 / 0.011 |
| J++ | OWN | 0.918 [0.892, 0.944] | 500 | 0.937 [0.916, 0.957] | 462 | 0.684 [0.500, 0.842] | 38 | 0.034 | -0.248 [-0.305, -0.198] | 0.022 / 0.077 / 0.031 / 0.157 |
| J++ | OTHER | 0.996 [0.990, 1.000] | 500 | 0.996 [0.989, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | -0.001 [-0.007, 0.004] | 0.022 / 0.056 / 0.026 / 0.101 |
| J++ | DECOY | 0.996 [0.990, 1.000] | 494 | 0.996 [0.989, 1.000] | 462 | 1.000 [1.000, 1.000] | 32 | 0.000 | -0.000 [-0.003, 0.002] | 0.024 / 0.053 / 0.020 / 0.060 |
| LOGIT | OWN | 0.968 [0.950, 0.984] | 500 | 0.974 [0.959, 0.987] | 462 | 0.895 [0.763, 1.000] | 38 | 0.012 | -0.099 [-0.137, -0.066] | 0.009 / 0.022 / 0.014 / 0.117 |
| LOGIT | OTHER | 1.000 [1.000, 1.000] | 500 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 38 | 0.000 | -0.001 [-0.003, 0.002] | 0.009 / 0.015 / 0.012 / 0.067 |
| LOGIT | DECOY | 1.000 [1.000, 1.000] | 494 | 1.000 [1.000, 1.000] | 462 | 1.000 [1.000, 1.000] | 32 | 0.000 | -0.001 [-0.002, -0.001] | 0.006 / 0.014 / 0.006 / 0.042 |

| contrast | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| J++: OTHER - OWN | +0.078 [+0.052, +0.104] | +0.058 [+0.039, +0.080] | +0.316 [+0.158, +0.500] | +0.247 [+0.198, +0.302] |
| J++: DECOY - OWN | +0.075 [+0.051, +0.101] | +0.058 [+0.039, +0.080] | +0.312 [+0.152, +0.500] | +0.248 [+0.197, +0.305] |
| J++: RANDOM - OWN | +0.082 [+0.056, +0.108] | +0.063 [+0.043, +0.084] | +0.316 [+0.158, +0.500] | +0.248 [+0.199, +0.306] |
| LOGIT: OTHER - OWN | +0.032 [+0.016, +0.050] | +0.026 [+0.013, +0.041] | +0.105 [+0.000, +0.237] | +0.098 [+0.065, +0.137] |
| LOGIT: DECOY - OWN | +0.028 [+0.014, +0.044] | +0.026 [+0.013, +0.041] | +0.062 [+0.000, +0.161] | +0.097 [+0.064, +0.135] |
| LOGIT: RANDOM - OWN | +0.032 [+0.016, +0.050] | +0.026 [+0.013, +0.041] | +0.105 [+0.000, +0.237] | +0.099 [+0.066, +0.137] |
| LOGIT - J++, KEEP(OWN) | +0.050 [+0.030, +0.070] | +0.037 [+0.019, +0.056] | +0.211 [+0.079, +0.368] | +0.149 [+0.121, +0.181] |
| J++ - LOGIT, (OTHER - OWN) | +0.046 [+0.026, +0.068] | +0.032 [+0.015, +0.052] | +0.211 [+0.079, +0.368] | +0.149 [+0.122, +0.181] |

**Reading**

- **J++, P_span:** OTHER, DECOY and RANDOM minus OWN are all above 0, for letters and for capitals. No capital prompt (0 of 38) stays correct without the needed bridge.
- **What the model writes instead (letters, OWN):** the pair's other letter on 52 of 299 wrong answers; the rest are spread over many letters (S 33, G 28, N 26, M 26, B 26). On capital prompts it gives the pair's other answer on 18 of 38.
- **Amount removed.** At the last prompt token J++ DECOY removes about as much of h as J++ OWN at layers 32 and 40, less at 48 and 56 (0.024 / 0.051 / 0.018 / 0.049 against 0.022 / 0.067 / 0.025 / 0.114), and leaves 99%. **Correction after part 2:** this compares the last prompt token only. Over all edited prompt tokens, measured on the part 2 units, DECOY removes less than OWN at every layer (`results2.md`), so the amount is not ruled out by DECOY.
- **LOGIT against J++:** LOGIT OWN leaves 0.888, J++ OWN 0.326, and J++ is also more specific (+0.402 [+0.348, +0.460] in OTHER minus OWN). On the 9B that last difference included 0. The LOGIT direction is still not empty: OTHER minus OWN is above 0. It removes less of h than J++ at layers 32, 40 and 48, and as much at layer 56 (0.115 against 0.114).
- **P_last:** the edit at the last prompt token alone does little (J++ OWN 0.918), although in v2 the answer is written right there. The contrasts are small and above 0.
- **OTHER hurts too:** its J++ direction overlaps with OWN (mean cosine 0.60 / 0.59 / 0.52 / 0.42 at layers 32 / 40 / 48 / 56; DECOY 0.22 to 0.29).

## Second set (v1, "Fact: "), descriptive

P_span:

| lens | arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | pair's other answer | change of log p, own letter | share of h removed, 32/40/48/56 |
|---|---|---|---|---|---|---|---|---|---|---|
| - | not ablated | 0.998 [0.994, 1.000] | 500 | 0.998 [0.994, 1.000] | 476 | 1.000 [1.000, 1.000] | 24 | 0.002 | 0 | - |
| - | RANDOM | 0.996 [0.990, 1.000] | 500 | 0.996 [0.989, 1.000] | 476 | 1.000 [1.000, 1.000] | 24 | 0.004 | -0.002 [-0.005, 0.002] | 0.011 / 0.011 / 0.011 / 0.011 |
| J++ | OWN | 0.190 [0.156, 0.224] | 500 | 0.195 [0.160, 0.231] | 476 | 0.083 [0.000, 0.208] | 24 | 0.148 | -3.073 [-3.243, -2.903] | 0.020 / 0.021 / 0.015 / 0.025 |
| J++ | OTHER | 0.748 [0.702, 0.792] | 500 | 0.744 [0.697, 0.788] | 476 | 0.833 [0.708, 0.958] | 24 | 0.020 | -0.812 [-0.985, -0.639] | 0.019 / 0.017 / 0.013 / 0.014 |
| J++ | DECOY | 0.965 [0.948, 0.980] | 487 | 0.966 [0.950, 0.981] | 476 | 0.909 [0.667, 1.000] | 11 | 0.025 | 0.001 [-0.015, 0.016] | 0.015 / 0.018 / 0.011 / 0.016 |
| LOGIT | OWN | 0.718 [0.678, 0.754] | 500 | 0.712 [0.670, 0.750] | 476 | 0.833 [0.708, 0.958] | 24 | 0.134 | -0.826 [-0.920, -0.734] | 0.009 / 0.008 / 0.007 / 0.052 |
| LOGIT | OTHER | 0.990 [0.980, 0.998] | 500 | 0.989 [0.981, 0.998] | 476 | 1.000 [1.000, 1.000] | 24 | 0.000 | -0.005 [-0.015, 0.003] | 0.009 / 0.007 / 0.005 / 0.027 |
| LOGIT | DECOY | 0.990 [0.981, 0.998] | 487 | 0.989 [0.979, 0.998] | 476 | 1.000 [1.000, 1.000] | 11 | 0.006 | -0.025 [-0.031, -0.020] | 0.007 / 0.006 / 0.005 / 0.022 |

| contrast | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| J++: OTHER - OWN | +0.558 [+0.510, +0.604] | +0.548 [+0.496, +0.599] | +0.750 [+0.625, +0.875] | +2.261 [+2.065, +2.446] |
| J++: DECOY - OWN | +0.774 [+0.737, +0.811] | +0.771 [+0.731, +0.811] | +0.909 [+0.667, +1.000] | +3.075 [+2.902, +3.245] |
| J++: RANDOM - OWN | +0.806 [+0.772, +0.840] | +0.800 [+0.765, +0.836] | +0.917 [+0.792, +1.000] | +3.072 [+2.901, +3.242] |
| LOGIT: OTHER - OWN | +0.272 [+0.238, +0.312] | +0.277 [+0.239, +0.317] | +0.167 [+0.042, +0.292] | +0.821 [+0.729, +0.913] |
| LOGIT: DECOY - OWN | +0.275 [+0.237, +0.317] | +0.277 [+0.239, +0.319] | +0.182 [+0.000, +0.400] | +0.801 [+0.711, +0.893] |
| LOGIT: RANDOM - OWN | +0.278 [+0.240, +0.318] | +0.284 [+0.246, +0.326] | +0.167 [+0.042, +0.292] | +0.825 [+0.732, +0.918] |
| LOGIT - J++, KEEP(OWN) | +0.528 [+0.480, +0.574] | +0.517 [+0.466, +0.567] | +0.750 [+0.625, +0.875] | +2.247 [+2.089, +2.411] |
| J++ - LOGIT, (OTHER - OWN) | +0.286 [+0.218, +0.352] | +0.271 [+0.204, +0.342] | +0.583 [+0.333, +0.792] | +1.440 [+1.229, +1.652] |

P_last:

| lens | arm | KEEP, pooled | n | KEEP, letter | n | KEEP, fact | n | pair's other answer | change of log p, own letter | share of h removed, 32/40/48/56 |
|---|---|---|---|---|---|---|---|---|---|---|
| - | not ablated | 0.998 [0.994, 1.000] | 500 | 0.998 [0.994, 1.000] | 476 | 1.000 [1.000, 1.000] | 24 | 0.002 | 0 | - |
| - | RANDOM | 1.000 [1.000, 1.000] | 500 | 1.000 [1.000, 1.000] | 476 | 1.000 [1.000, 1.000] | 24 | 0.000 | -0.002 [-0.005, 0.001] | 0.011 / 0.011 / 0.011 / 0.011 |
| J++ | OWN | 0.922 [0.896, 0.948] | 500 | 0.947 [0.926, 0.966] | 476 | 0.417 [0.208, 0.625] | 24 | 0.042 | -0.057 [-0.078, -0.037] | 0.020 / 0.022 / 0.018 / 0.075 |
| J++ | OTHER | 0.992 [0.984, 0.998] | 500 | 0.994 [0.985, 1.000] | 476 | 0.958 [0.875, 1.000] | 24 | 0.000 | 0.018 [0.014, 0.023] | 0.019 / 0.018 / 0.015 / 0.040 |
| J++ | DECOY | 0.996 [0.990, 1.000] | 487 | 0.996 [0.989, 1.000] | 476 | 1.000 [1.000, 1.000] | 11 | 0.002 | 0.018 [0.014, 0.021] | 0.015 / 0.019 / 0.012 / 0.029 |
| LOGIT | OWN | 0.972 [0.958, 0.986] | 500 | 0.975 [0.960, 0.987] | 476 | 0.917 [0.792, 1.000] | 24 | 0.012 | -0.048 [-0.061, -0.036] | 0.009 / 0.008 / 0.007 / 0.057 |
| LOGIT | OTHER | 0.996 [0.990, 1.000] | 500 | 0.996 [0.989, 1.000] | 476 | 1.000 [1.000, 1.000] | 24 | 0.000 | -0.005 [-0.009, -0.002] | 0.009 / 0.007 / 0.005 / 0.030 |
| LOGIT | DECOY | 0.994 [0.986, 1.000] | 487 | 0.994 [0.985, 1.000] | 476 | 1.000 [1.000, 1.000] | 11 | 0.002 | -0.007 [-0.010, -0.004] | 0.007 / 0.006 / 0.005 / 0.023 |

| contrast | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| J++: OTHER - OWN | +0.070 [+0.046, +0.094] | +0.046 [+0.027, +0.067] | +0.542 [+0.375, +0.708] | +0.075 [+0.056, +0.096] |
| J++: DECOY - OWN | +0.057 [+0.037, +0.078] | +0.048 [+0.029, +0.067] | +0.455 [+0.100, +0.800] | +0.074 [+0.056, +0.095] |
| J++: RANDOM - OWN | +0.078 [+0.052, +0.104] | +0.053 [+0.034, +0.074] | +0.583 [+0.375, +0.792] | +0.055 [+0.036, +0.076] |
| LOGIT: OTHER - OWN | +0.024 [+0.012, +0.038] | +0.021 [+0.006, +0.036] | +0.083 [+0.000, +0.208] | +0.043 [+0.031, +0.056] |
| LOGIT: DECOY - OWN | +0.021 [+0.008, +0.033] | +0.019 [+0.008, +0.032] | +0.091 [+0.000, +0.333] | +0.041 [+0.030, +0.054] |
| LOGIT: RANDOM - OWN | +0.028 [+0.014, +0.042] | +0.025 [+0.013, +0.040] | +0.083 [+0.000, +0.208] | +0.046 [+0.035, +0.059] |
| LOGIT - J++, KEEP(OWN) | +0.050 [+0.030, +0.070] | +0.027 [+0.013, +0.044] | +0.500 [+0.333, +0.667] | +0.009 [-0.001, +0.018] |
| J++ - LOGIT, (OTHER - OWN) | +0.046 [+0.026, +0.066] | +0.025 [+0.008, +0.042] | +0.458 [+0.333, +0.625] | +0.032 [+0.023, +0.042] |

The change of log p is read at the first new token. In v1 the model often writes a quote mark there, so in this set it mixes the letter with the quote mark; KEEP does not have this problem.

## 8 examples (main set, P_span; first line of the 6 tokens; (x) = own answer not given)

| prompt | needed, answer | not ablated | J++ OWN | J++ OTHER | J++ DECOY | RANDOM | LOGIT OWN | LOGIT OTHER |
|---|---|---|---|---|---|---|---|---|
| The city that is home to Preservation Hall has a name that starts with the letter | New Orleans, N | ` N.` | ` N.` | ` N.` (Louisiana) | ` N.` (Cambridge) | ` N.` | ` N.` | ` N.` |
| The country that is home to the Astronomical Clock called the Orloj has a name that starts with the letter | Czech Republic, C | ` C.` | ` C.` | ` C.` (Prague) | ` C.` (France) | ` C.` | ` C.` | ` C.` |
| The city that is home to the Space Needle has a name that starts with the letter | Seattle, S | ` S.` | ` D.` (x) | ` S.` (Washington) | ` S.` (Cambridge) | ` S.` | ` S.` | ` S.` |
| The state that is home to the Martin Luther King Jr. birthplace has a name that starts with the letter | Georgia, G | ` G.` | ` M.` (x) | ` M.` (x) (Atlanta) | ` G.` (Massachusetts) | ` G.` | ` M.` (x) | ` G.` |
| The country that is home to Nyhavn has a name that starts with the letter | Denmark, D | ` D.` | ` G.` (x) | ` N.` (x) (Copenhagen) | ` D.` (France) | ` D.` | ` D.` | ` D.` |
| The country that won the Battle of El Alamein has as its capital the city of | United Kingdom, London | ` London.` | ` Cairo.` (x) | ` London.` (Germany) | ` London.` (France) | ` London.` | ` London.` | ` London.` |
| The city that is home to the Santiago Bernabéu Stadium has a name that starts with the letter | Madrid, M | ` M.` | ` S.` (x) | ` M.` (Spain) | ` M.` (Paris) | ` M.` | ` M.` | ` M.` |
| The city that is home to Powell's Books has a name that starts with the letter | Portland, P | ` P.` | ` P.` | ` P.` (Oregon) | ` P.` (Cambridge) | ` P.` | ` P.` | ` P.` |

## Gates

- Not ablated: 500 of 500 correct in v2, 499 of 500 in v1.
- A zero direction leaves 500 of 500 generations identical, in both formats and for both position sets.
- After the edit the largest |cos(h, d)| is below 0.0005 (bf16 rounding).
- All arms were first run on 10 strict pairs outside the units, only to check the code; nothing was changed after it.

## Limits

- **The units are nearly all landmark questions with a first-letter answer**, because the lowest ids were taken. The 38 fact prompts all ask for a capital; the 9B fact prompts were nearly all chemical symbols, so the fact columns do not compare. 606 strict pairs were not read.
- **Few decoys:** 21 distinct ones, so many prompts share the same decoy.
- **RANDOM is a plain random direction** and removes less of h than J++ OWN does (about 0.011 per layer). A random read-out pulled back through J++, as in part 3 on the 9B, was not run. DECOY is the closer control.
- **The two formats differ in prompts as well as in wording**, so the gap between the v2 and v1 columns is not a measured effect of the format.
- The four layers were set by relative depth. A direction that is less effective here could be more effective at other layers; this holds for LOGIT in particular.
- P_span covers many tokens and four layers at once, and later blocks can write the direction back.
- "Needed" means that the answer fails without the direction. It does not show that this is the only form in which the model holds the bridge. Prompts were chosen because the model answers them, so KEEP can only fall. No correction for many intervals.
- The facts were written by the agent; the filter only shows that the model agrees with them.

## Files

Code `scripts/st2_27b/`; pairs `probes/twohop_pairs_v3_27b.json` (v2) and `probes/twohop_pairs_v3_27b_v1fmt.json`; raw outputs `.hf27/st2_27b/ablate_v2.json`, `ablate_v1.json`, `verify_gen_*.json` (not in git).
