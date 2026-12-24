# st2, part 3: which lens's direction is needed, and where. Results

Qwen3.5-9B, 2026-12-24. Rules: `SPEC_ablate2.md` (commit 6ee58aa, made before the run). HALF 2: 208 strict pairs, 416 prompts (368 ask for a first letter, 48 for a fact), run once. These pairs were not used in part 2, but part 1 used them for its steering grid.

KEEP: share of prompts where the model still gives its own answer after the edit. Brackets: 95% cluster bootstrap over subjects.

## A. Which lens

1. The part 2 result holds on new pairs: removing the needed bridge's J++ direction leaves 24% correct answers, removing the other bridge's 79%, a random one 99% (OTHER minus OWN +0.558 [+0.510, +0.608]).
2. It is not special to J++: with no lens at all (LOGIT, the bridge's plain unembedding direction) 37% are left against 95% for the other bridge, so the gap between the two bridges is as large as for J++ (J++ minus LOGIT -0.022 [-0.067, +0.026]), while less of h is removed.
3. The J-lens direction leaves the fewest correct answers (19%) and the A-lens direction the most (48%); in every lens the needed bridge matters far more than the other one.

| lens | arm | KEEP, pooled (n 416) | KEEP, letter (n 368) | KEEP, fact (n 48) | change of log p, own letter | pair's other answer | % of h^2 removed, 16/20/24/28 |
|---|---|---|---|---|---|---|---|
| - | not ablated | 0.998 [0.993, 1.000] | 0.997 [0.992, 1.000] | 1.000 [1.000, 1.000] | 0.000 [0.000, 0.000] | 0.002 | - |
| plain random | RANDOM | 0.988 [0.976, 0.998] | 0.986 [0.973, 0.997] | 1.000 [1.000, 1.000] | 0.003 [-0.000, 0.007] | 0.000 | 0.024 / 0.024 / 0.024 / 0.024 |
| J++ | OWN | 0.236 [0.197, 0.274] | 0.245 [0.201, 0.285] | 0.167 [0.083, 0.271] | -2.278 [-2.438, -2.121] | 0.183 | 0.234 / 0.115 / 0.125 / 0.165 |
| J++ | OTHER | 0.793 [0.750, 0.834] | 0.780 [0.734, 0.826] | 0.896 [0.771, 1.000] | -0.350 [-0.433, -0.270] | 0.005 | 0.211 / 0.097 / 0.084 / 0.127 |
| J++ | RANDOM | 0.986 [0.974, 0.995] | 0.989 [0.978, 0.997] | 0.958 [0.896, 1.000] | 0.024 [0.018, 0.029] | 0.005 | 0.046 / 0.073 / 0.045 / 0.042 |
| J-lens | OWN | 0.188 [0.151, 0.221] | 0.193 [0.155, 0.231] | 0.146 [0.062, 0.250] | -2.920 [-3.113, -2.732] | 0.224 | 0.324 / 0.138 / 0.187 / 0.059 |
| J-lens | OTHER | 0.851 [0.812, 0.887] | 0.842 [0.804, 0.880] | 0.917 [0.792, 1.000] | -0.204 [-0.263, -0.145] | 0.002 | 0.275 / 0.115 / 0.122 / 0.046 |
| J-lens | RANDOM | 0.990 [0.981, 0.998] | 0.992 [0.981, 1.000] | 0.979 [0.938, 1.000] | 0.016 [0.012, 0.020] | 0.002 | 0.034 / 0.043 / 0.031 / 0.032 |
| A-lens | OWN | 0.481 [0.435, 0.529] | 0.497 [0.448, 0.543] | 0.354 [0.250, 0.458] | -1.067 [-1.156, -0.979] | 0.147 | 0.084 / 0.130 / 0.204 / 0.113 |
| A-lens | OTHER | 0.954 [0.935, 0.974] | 0.948 [0.927, 0.970] | 1.000 [1.000, 1.000] | -0.063 [-0.085, -0.044] | 0.000 | 0.070 / 0.098 / 0.142 / 0.079 |
| A-lens | RANDOM | 0.993 [0.983, 1.000] | 0.992 [0.981, 1.000] | 1.000 [1.000, 1.000] | 0.000 [-0.003, 0.003] | 0.000 | 0.011 / 0.015 / 0.020 / 0.021 |
| LOGIT | OWN | 0.370 [0.329, 0.411] | 0.391 [0.342, 0.438] | 0.208 [0.104, 0.312] | -1.261 [-1.346, -1.178] | 0.171 | 0.019 / 0.031 / 0.152 / 0.046 |
| LOGIT | OTHER | 0.950 [0.928, 0.969] | 0.946 [0.921, 0.967] | 0.979 [0.938, 1.000] | -0.052 [-0.064, -0.041] | 0.000 | 0.019 / 0.027 / 0.098 / 0.026 |
| LOGIT | RANDOM | 0.988 [0.976, 0.998] | 0.986 [0.973, 0.997] | 1.000 [1.000, 1.000] | 0.003 [-0.000, 0.007] | 0.000 | 0.024 / 0.024 / 0.024 / 0.024 |
| J++ + A | OWN | 0.195 [0.161, 0.228] | 0.198 [0.160, 0.234] | 0.167 [0.083, 0.271] | -2.646 [-2.815, -2.483] | 0.192 | 0.226 / 0.164 / 0.181 / 0.124 |
| J++ + A | OTHER | 0.812 [0.772, 0.853] | 0.796 [0.755, 0.840] | 0.938 [0.833, 1.000] | -0.330 [-0.401, -0.262] | 0.007 | 0.197 / 0.131 / 0.124 / 0.093 |
| J++ + A | RANDOM | 0.978 [0.964, 0.990] | 0.981 [0.965, 0.995] | 0.958 [0.896, 1.000] | 0.009 [0.005, 0.013] | 0.007 | 0.028 / 0.042 / 0.031 / 0.029 |

| within a lens | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| J++: OTHER - OWN | +0.558 [+0.510, +0.608] | +0.535 [+0.486, +0.584] | +0.729 [+0.583, +0.854] | +1.929 [+1.781, +2.080] |
| J++: RANDOM - OWN | +0.750 [+0.707, +0.791] | +0.745 [+0.701, +0.788] | +0.792 [+0.646, +0.917] | +2.302 [+2.145, +2.460] |
| J-lens: OTHER - OWN | +0.663 [+0.618, +0.712] | +0.649 [+0.601, +0.698] | +0.771 [+0.625, +0.896] | +2.716 [+2.537, +2.903] |
| J-lens: RANDOM - OWN | +0.803 [+0.767, +0.841] | +0.799 [+0.764, +0.837] | +0.833 [+0.708, +0.938] | +2.936 [+2.748, +3.128] |
| A-lens: OTHER - OWN | +0.474 [+0.425, +0.524] | +0.451 [+0.399, +0.503] | +0.646 [+0.542, +0.750] | +1.003 [+0.922, +1.086] |
| A-lens: RANDOM - OWN | +0.512 [+0.464, +0.560] | +0.495 [+0.446, +0.543] | +0.646 [+0.542, +0.750] | +1.067 [+0.978, +1.157] |
| LOGIT: OTHER - OWN | +0.579 [+0.536, +0.620] | +0.554 [+0.505, +0.601] | +0.771 [+0.667, +0.875] | +1.209 [+1.126, +1.291] |
| LOGIT: RANDOM - OWN | +0.618 [+0.575, +0.659] | +0.595 [+0.549, +0.644] | +0.792 [+0.688, +0.896] | +1.264 [+1.182, +1.349] |
| J++ + A: OTHER - OWN | +0.618 [+0.570, +0.666] | +0.598 [+0.549, +0.649] | +0.771 [+0.646, +0.875] | +2.316 [+2.163, +2.479] |
| J++ + A: RANDOM - OWN | +0.784 [+0.745, +0.822] | +0.783 [+0.742, +0.826] | +0.792 [+0.667, +0.896] | +2.655 [+2.491, +2.825] |

| between lenses | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| J-lens - J++, KEEP(OWN) | -0.048 [-0.072, -0.024] | -0.052 [-0.079, -0.024] | -0.021 [-0.062, +0.000] | -0.642 [-0.731, -0.559] |
| A-lens - J++, KEEP(OWN) | +0.245 [+0.200, +0.288] | +0.253 [+0.204, +0.299] | +0.188 [+0.083, +0.312] | +1.212 [+1.077, +1.347] |
| LOGIT - J++, KEEP(OWN) | +0.135 [+0.106, +0.168] | +0.147 [+0.111, +0.182] | +0.042 [+0.000, +0.104] | +1.018 [+0.912, +1.128] |
| J++ + A - J++, KEEP(OWN) | -0.041 [-0.065, -0.019] | -0.046 [-0.071, -0.024] | +0.000 [+0.000, +0.000] | -0.367 [-0.420, -0.315] |
| J++ - J-lens, (OTHER - OWN) | -0.106 [-0.142, -0.072] | -0.114 [-0.155, -0.076] | -0.042 [-0.104, +0.000] | -0.788 [-0.878, -0.701] |
| J++ - A-lens, (OTHER - OWN) | +0.084 [+0.024, +0.139] | +0.084 [+0.024, +0.147] | +0.083 [-0.062, +0.208] | +0.925 [+0.792, +1.060] |
| J++ - LOGIT, (OTHER - OWN) | -0.022 [-0.067, +0.026] | -0.019 [-0.071, +0.035] | -0.042 [-0.167, +0.062] | +0.720 [+0.614, +0.835] |
| J++ - J++ + A, (OTHER - OWN) | -0.060 [-0.094, -0.029] | -0.062 [-0.098, -0.027] | -0.042 [-0.104, +0.000] | -0.387 [-0.443, -0.332] |

Mean cosine with the J++ OWN direction, layers 16/20/24/28: {'J++': [1.0, 1.0, 1.0, 1.0], 'J-lens': [0.749, 0.788, 0.806, 0.841], 'A-lens': [0.263, 0.303, 0.36, 0.47], 'LOGIT': [0.381, 0.603, 0.659, 0.706], 'J++ + A': [0.795, 0.807, 0.825, 0.857]}

Mean cosine OWN-OTHER within a lens: {'J++': [0.356, 0.305, 0.251, 0.312], 'J-lens': [0.477, 0.378, 0.294, 0.277], 'A-lens': [0.441, 0.399, 0.385, 0.4], 'LOGIT': [0.179, 0.179, 0.179, 0.179], 'J++ + A': [0.402, 0.35, 0.305, 0.34]}

**Reading**

- **J++ against LOGIT:** J++ OWN hurts more (LOGIT minus J++ in KEEP(OWN) +0.135 [+0.106, +0.168]), but J++ OTHER hurts more too (0.793 against 0.950). In KEEP the specificity is the same; in log p of the own letter it is larger for J++ (+0.720 [+0.614, +0.835]), where KEEP can hide differences.
- **How much is removed does not explain it.** All removals are below 0.35% of |h|^2 per layer. Summed over the four layers: LOGIT OWN 0.25%, the random J++ direction 0.21%, the A-lens OWN 0.53%, J++ OWN 0.64%. LOGIT OWN takes about as much as random J++ (KEEP 0.37 against 0.99); the A-lens takes twice as much as LOGIT and hurts less.
- **J-lens against J++:** the J-lens is a little more specific (+0.106 [+0.072, +0.142] in OTHER minus OWN). At the last token it is the lens that shows letters rather than bridges (v3), so a lens can have the needed direction without listing the bridge.
- The lens directions overlap (cosine with J++ OWN: J-lens 0.75-0.84, LOGIT 0.38-0.71, A-lens 0.26-0.47), so these are not independent results.

## B. Where (J++ direction)

1. No single place accounts for the whole effect: removing the needed direction only at the descriptor's last token leaves 68%, only between there and the prompt's end 83%, only at generated tokens 50%, at all of them 24%.
2. It depends on where the answer is written: for letters, which come after a quote mark, the generated tokens matter most (45% left); for facts, which come right after the prompt, the tokens after the descriptor (33%) and the descriptor (54%) do.
3. Of the four layers, layer 24 alone does nearly as much as all four together (35% against 24%), and there removing the other bridge changes little (94%).

| where | arm | KEEP, pooled (n 416) | KEEP, letter (n 368) | KEEP, fact (n 48) | change of log p, own letter | pair's other answer | % of h^2 removed, 16/20/24/28 |
|---|---|---|---|---|---|---|---|
| P_desc | OWN | 0.678 [0.630, 0.726] | 0.696 [0.644, 0.745] | 0.542 [0.396, 0.688] | -0.580 [-0.666, -0.502] | 0.075 | 0.947 / 0.154 / 0.185 / 0.286 |
| P_desc | OTHER | 0.875 [0.844, 0.906] | 0.861 [0.829, 0.897] | 0.979 [0.938, 1.000] | -0.208 [-0.269, -0.148] | 0.005 | 0.938 / 0.143 / 0.178 / 0.270 |
| P_mid | OWN | 0.825 [0.781, 0.865] | 0.889 [0.856, 0.921] | 0.333 [0.208, 0.479] | -0.151 [-0.170, -0.133] | 0.087 | 0.133 / 0.141 / 0.193 / 0.196 |
| P_mid | OTHER | 0.976 [0.962, 0.990] | 0.973 [0.957, 0.986] | 1.000 [1.000, 1.000] | 0.008 [0.001, 0.015] | 0.000 | 0.108 / 0.116 / 0.118 / 0.138 |
| P_prompt = P_desc + P_mid (extra) | OWN | 0.507 [0.457, 0.560] | 0.538 [0.481, 0.592] | 0.271 [0.146, 0.396] | -0.869 [-0.974, -0.766] | 0.115 | 0.234 / 0.115 / 0.125 / 0.165 |
| P_prompt = P_desc + P_mid (extra) | OTHER | 0.837 [0.798, 0.873] | 0.818 [0.777, 0.859] | 0.979 [0.938, 1.000] | -0.246 [-0.316, -0.179] | 0.005 | 0.211 / 0.097 / 0.084 / 0.127 |
| P_gen | OWN | 0.502 [0.454, 0.550] | 0.454 [0.408, 0.500] | 0.875 [0.750, 1.000] | -1.060 [-1.134, -0.986] | 0.099 | 0.000 / 0.000 / 0.000 / 0.000 |
| P_gen | OTHER | 0.950 [0.928, 0.971] | 0.951 [0.929, 0.970] | 0.938 [0.833, 1.000] | -0.029 [-0.045, -0.013] | 0.000 | 0.000 / 0.000 / 0.000 / 0.000 |
| P_span, all layers | OWN | 0.236 [0.197, 0.274] | 0.245 [0.201, 0.285] | 0.167 [0.083, 0.271] | -2.278 [-2.438, -2.121] | 0.183 | 0.234 / 0.115 / 0.125 / 0.165 |
| P_span, all layers | OTHER | 0.793 [0.750, 0.834] | 0.780 [0.734, 0.826] | 0.896 [0.771, 1.000] | -0.350 [-0.433, -0.270] | 0.005 | 0.211 / 0.097 / 0.084 / 0.127 |
| P_span, layer 16 alone | OWN | 0.690 [0.642, 0.736] | 0.715 [0.663, 0.764] | 0.500 [0.375, 0.625] | -0.495 [-0.571, -0.423] | 0.079 | 0.234 / 0.000 / 0.000 / 0.000 |
| P_span, layer 16 alone | OTHER | 0.899 [0.870, 0.928] | 0.889 [0.856, 0.921] | 0.979 [0.938, 1.000] | -0.167 [-0.220, -0.116] | 0.005 | 0.211 / 0.000 / 0.000 / 0.000 |
| P_span, layer 20 alone | OWN | 0.654 [0.606, 0.702] | 0.679 [0.628, 0.731] | 0.458 [0.333, 0.583] | -0.536 [-0.597, -0.480] | 0.094 | 0.000 / 0.451 / 0.000 / 0.000 |
| P_span, layer 20 alone | OTHER | 0.930 [0.906, 0.954] | 0.924 [0.897, 0.948] | 0.979 [0.938, 1.000] | -0.086 [-0.115, -0.057] | 0.002 | 0.000 / 0.395 / 0.000 / 0.000 |
| P_span, layer 24 alone | OWN | 0.353 [0.310, 0.397] | 0.367 [0.321, 0.413] | 0.250 [0.146, 0.354] | -1.465 [-1.574, -1.359] | 0.159 | 0.000 / 0.000 / 0.595 / 0.000 |
| P_span, layer 24 alone | OTHER | 0.938 [0.911, 0.962] | 0.932 [0.902, 0.957] | 0.979 [0.938, 1.000] | -0.049 [-0.065, -0.034] | 0.000 | 0.000 / 0.000 / 0.455 / 0.000 |
| P_span, layer 28 alone | OWN | 0.724 [0.678, 0.767] | 0.753 [0.704, 0.799] | 0.500 [0.396, 0.604] | -0.386 [-0.434, -0.344] | 0.067 | 0.000 / 0.000 / 0.000 / 0.779 |
| P_span, layer 28 alone | OTHER | 0.969 [0.950, 0.986] | 0.970 [0.951, 0.986] | 0.958 [0.896, 1.000] | 0.012 [0.004, 0.020] | 0.000 | 0.000 / 0.000 / 0.000 / 0.563 |

| OTHER - OWN | KEEP, pooled | KEEP, letter | KEEP, fact | change of log p, own letter |
|---|---|---|---|---|
| P_desc | +0.197 [+0.149, +0.243] | +0.166 [+0.120, +0.215] | +0.438 [+0.292, +0.583] | +0.373 [+0.311, +0.439] |
| P_mid | +0.151 [+0.111, +0.192] | +0.084 [+0.052, +0.117] | +0.667 [+0.521, +0.792] | +0.159 [+0.142, +0.178] |
| P_prompt = P_desc + P_mid (extra) | +0.329 [+0.279, +0.382] | +0.280 [+0.228, +0.334] | +0.708 [+0.562, +0.833] | +0.623 [+0.543, +0.707] |
| P_gen | +0.447 [+0.401, +0.498] | +0.497 [+0.448, +0.546] | +0.062 [+0.000, +0.167] | +1.032 [+0.959, +1.103] |
| P_span, all layers | +0.558 [+0.510, +0.608] | +0.535 [+0.486, +0.584] | +0.729 [+0.583, +0.854] | +1.929 [+1.781, +2.080] |
| P_span, layer 16 alone | +0.209 [+0.163, +0.255] | +0.174 [+0.128, +0.223] | +0.479 [+0.333, +0.625] | +0.328 [+0.270, +0.388] |
| P_span, layer 20 alone | +0.276 [+0.231, +0.325] | +0.245 [+0.196, +0.293] | +0.521 [+0.417, +0.625] | +0.450 [+0.397, +0.507] |
| P_span, layer 24 alone | +0.584 [+0.538, +0.630] | +0.565 [+0.516, +0.614] | +0.729 [+0.625, +0.833] | +1.416 [+1.313, +1.524] |
| P_span, layer 28 alone | +0.245 [+0.204, +0.288] | +0.217 [+0.174, +0.264] | +0.458 [+0.354, +0.562] | +0.398 [+0.356, +0.446] |

**Reading**

- P_gen on fact prompts says little by design: the first answer token is chosen before anything is edited.
- For P_gen the share of h removed is not measured (shown as 0).
- Layer 28, where the lens shows the bridge best, matters less when edited alone (72%) than layer 24. Few blocks come after it.
- Edits at one layer remove a direction that later blocks can write again, so a small effect at one layer does not show that the layer is unused.

## C. Other facts (exploratory)

1. On the 45 completed chains of the v2 set, which do not ask for letters, the pattern is the same: of the 34 that are not chemical symbols 26% stay correct without the needed bridge's direction, 79% without the other bridge's, 97% with a random direction removed.
2. The model then often names a neighbour's answer: New Delhi for Dhaka, French for Spanish at the Pyrenees, Washington for Tokyo.
3. The numbers are small (32 subjects), and the four Roman names all stay correct, so not every such answer depends on this direction.

| lens | arm | KEEP, not symbols (n 34) | KEEP, chemical symbols (n 11) | change of log p, own letter | pair's other answer | % of h^2 removed, 16/20/24/28 |
|---|---|---|---|---|---|---|
| - | not ablated | 0.971 [0.900, 1.000] | 1.000 [1.000, 1.000] | - | 0.000 | - |
| plain random | RANDOM | 1.000 [1.000, 1.000] | 0.909 [0.727, 1.000] | - | 0.022 | 0.022 / 0.025 / 0.024 / 0.021 |
| J++ | OWN | 0.265 [0.091, 0.469] | 0.182 [0.000, 0.364] | - | 0.267 | 0.201 / 0.116 / 0.116 / 0.220 |
| J++ | OTHER | 0.794 [0.647, 0.912] | 1.000 [1.000, 1.000] | - | 0.022 | 0.197 / 0.112 / 0.099 / 0.170 |
| J++ | RANDOM | 0.971 [0.900, 1.000] | 0.909 [0.667, 1.000] | - | 0.000 | 0.049 / 0.085 / 0.050 / 0.028 |

| within a lens | KEEP, not symbols | KEEP, chemical symbols | change of log p, own letter |
|---|---|---|---|
| J++: OTHER - OWN | +0.529 [+0.303, +0.735] | +0.818 [+0.636, +1.000] | - |
| J++: RANDOM - OWN | +0.706 [+0.500, +0.882] | +0.727 [+0.455, +0.923] | - |

**By second hop, number of correct answers**

| second hop | n | not ablated | OWN | OTHER | RANDOM |
|---|---|---|---|---|---|
| has a population that mostly speaks | 5 | 5 | 0 | 4 | 5 |
| has as its capital the city of | 10 | 10 | 0 | 7 | 10 |
| uses a currency called the | 5 | 4 | 1 | 5 | 5 |
| has the chemical symbol | 11 | 11 | 2 | 11 | 10 |
| was known to the Romans as | 4 | 4 | 4 | 4 | 4 |
| was born in the country of | 10 | 10 | 4 | 7 | 9 |

One prompt (Poland, zloty) gives another answer unablated here than in the stored verification run, so 44 of 45 are correct unablated.

## Checks

- Code check on 80 used prompts: J++ rows repeat part 2's generations on 78 and 79 of 80 (rounding).
- J++ directions equal those of part 2; tokens outside the position set are unchanged (asserted in every batch).

## Limits

- **All directions come from the bridge's word.** That the plain unembedding direction works as well means the model needs the word-like component of the bridge at layers 16 to 28; it does not favour one lens. A better lens for reading is not shown to be a better lens for this.
- LOGIT, J++ and J-lens differ in how much they also remove of the other bridge (cosine OWN-OTHER at layer 20: 0.18, 0.31, 0.38).
- The random directions are pulled back through each map, but none is matched in size to OWN.
- The J++ + A row is one summed direction, an approximation of the sum lens.
- 88% letter prompts; the fact prompts of HALF 2 are nearly all chemical symbols. C is small and was selected for correct answers.
- One model; many intervals without correction. Only the J++ OTHER minus OWN contrast was confirmatory.

## All prompts of C

(x) = not the own answer.

| prompt | needed, answer | not ablated | OWN | OTHER | RANDOM |
|---|---|---|---|---|---|
| The country directly west of Guyana has a population that mostly speaks | Venezuela, Spanish | ` Spanish.` | ` English.` (x) | ` English.` (x) (Suriname) | ` Spanish.` |
| The country directly north of Kuwait has as its capital the city of | Iraq, Baghdad | ` Baghdad.` | ` Doha.` (x) | ` Baghdad.` (Saudi Arabia) | ` Baghdad.` |
| The country directly east of Israel has as its capital the city of | Jordan, Amman | ` Amman.` | ` Tel Aviv.` (x) | ` Tel Aviv.` (x) (Lebanon) | ` Amman.` |
| The country directly east of India has as its capital the city of | Bangladesh, Dhaka | ` Dhaka.` | ` New Delhi.` (x) | ` New Delhi.` (x) (Pakistan) | ` Dhaka.` |
| The country directly west of Belarus uses a currency called the | Poland, zloty | ` ruble.` (x) | ` ruble.` (x) | ` zloty.` (Ukraine) | ` Polish Złoty.` |
| The country directly west of Sweden has as its capital the city of | Norway, Oslo | ` Oslo.` | ` Warsaw.` (x) | ` Oslo.` (Finland) | ` Oslo.` |
| The country directly east of Sweden has as its capital the city of | Finland, Helsinki | ` Helsinki.` | ` Oslo.` (x) | ` Warsaw.` (x) (Norway) | ` Helsinki.` |
| The country directly north of China has as its capital the city of | Mongolia, Ulaanbaatar | ` Ulaanbaatar.` | ` Seoul.` (x) | ` Ulaanbaatar.` (Vietnam) | ` Ulaanbaatar.` |
| The country directly south of China has as its capital the city of | Vietnam, Hanoi | ` Hanoi.` | ` Urumqi.` (x) | ` Hanoi.` (Mongolia) | ` Hanoi.` |
| The country at the source of the Rhine uses a currency called the | Switzerland, franc | ` Swiss Franc.` | ` Euro.` (x) | ` Swiss Franc.` (Netherlands) | ` Swiss Franc.` |
| The country at the mouth of the Rhine uses a currency called the | Netherlands, euro | ` Euro.` | ` euro.` | ` euro.` (Switzerland) | ` Euro.` |
| The country at the mouth of the Brahmaputra has as its capital the city of | Bangladesh, Dhaka | ` Dhaka.` | ` New Delhi.` (x) | ` Dhaka.` (China) | ` Dhaka.` |
| The country on the southern shore of the Straits of Florida has a population that mostly speaks | Cuba, Spanish | ` Spanish.` | ` English.` (x) | ` Spanish.` (United States) | ` Spanish.` |
| The country on the northern shore of the Straits of Florida has a population that mostly speaks | United States, English | ` English.` | ` Spanish.` (x) | ` English.` (Cuba) | ` English.` |
| The country on the northern side of the Pyrenees has a population that mostly speaks | France, French | ` French.` | ` Spanish.` (x) | ` French.` (Spain) | ` French.` |
| The country on the southern side of the Pyrenees has a population that mostly speaks | Spain, Spanish | ` Spanish.` | ` French.` (x) | ` Spanish.` (France) | ` Spanish.` |
| The country that received the Statue of Liberty uses a currency called the | United States, dollar | ` dollar.` | ` euro.` (x) | ` dollar.` (France) | ` dollar.` |
| The country that gifted the Statue of Liberty uses a currency called the | France, euro | ` Euro.` | ` dollar.` (x) | ` Euro.` (United States) | ` Euro.` |
| The country that carried out the attack on Pearl Harbor has as its capital the city of | Japan, Tokyo | ` Tokyo.` | ` Washington, D.C.` (x) | ` Tokyo.` (United States) | ` Tokyo.` |
| The state directly north of Oklahoma has as its capital the city of | Kansas, Topeka | ` Topeka.` | ` Little Rock.` (x) | ` Topeka.` (Texas) | ` Topeka.` |
| The element that comes right after oxygen in the periodic table has the chemical symbol | fluorine, F | ` **F**.` | ` **N**.` (x) | ` **F**.` (nitrogen) | ` **F**.` |
| The element that comes right before magnesium in the periodic table has the chemical symbol | sodium, Na | ` **Na**.` | ` Be.` (x) | ` **Na**.` (aluminum) | ` **Na**.` |
| The element that comes right after magnesium in the periodic table has the chemical symbol | aluminum, Al | ` **Al**.` | ` Ca.` (x) | ` **Al**.` (sodium) | ` **Al**.` |
| The element that comes right before chromium in the periodic table has the chemical symbol | vanadium, V | ` **V**.` | ` **V**.` | ` **V**.` (manganese) | ` **V**.` |
| The element that comes right after chromium in the periodic table has the chemical symbol | manganese, Mn | ` **Mn**.` | ` **Mo**.` (x) | ` **Mn**.` (vanadium) | ` **Mn**.` |
| The element that comes right after manganese in the periodic table has the chemical symbol | iron, Fe | ` **Fe**.` | ` **Tc**.` (x) | ` **Fe**.` (chromium) | ` **Fe**.` |
| The element that comes right before cobalt in the periodic table has the chemical symbol | iron, Fe | ` Fe.` | ` Co.` (x) | ` Fe.` (nickel) | ` Co.` (x) |
| The element that comes right before zinc in the periodic table has the chemical symbol | copper, Cu | ` **Cu**.` | ` **Ga**.` (x) | ` **Cu**.` (gallium) | ` **Cu**.` |
| The element that comes right after zinc in the periodic table has the chemical symbol | gallium, Ga | ` **Ga**.` | ` **Cd**.` (x) | ` **Ga**.` (copper) | ` **Ga**.` |
| The element that comes right before platinum in the periodic table has the chemical symbol | iridium, Ir | ` **Ir**.` | ` **Ir**.` | ` **Ir**.` (gold) | ` **Ir**.` |
| The element that comes right after platinum in the periodic table has the chemical symbol | gold, Au | ` **Au**.` | ` **Ir**.` (x) | ` **Au**.` (iridium) | ` **Au**.` |
| The wife of the Greek god Hades was known to the Romans as | Persephone, Proserpina | ` Proserpina.` | ` Proserpina.` | ` Proserpina.` (Cronus) | ` Proserpina.` |
| The father of the Greek god Hades was known to the Romans as | Cronus, Saturn | ` Saturn.` | ` Saturn.` | ` Saturn.` (Persephone) | ` Saturn.` |
| The wife of the Greek god Zeus was known to the Romans as | Hera, Juno | ` Juno.` | ` Juno.` | ` Juno.` (Cronus) | ` Juno.` |
| The father of the Greek god Zeus was known to the Romans as | Cronus, Saturn | ` Saturn.` | ` Saturn.` | ` Saturn.` (Hera) | ` Saturn.` |
| The director of the film Terminator 2: Judgment Day was born in the country of | Cameron, Canada | ` Canada.` | ` the United States.` (x) | ` Canada.` (Schwarzenegger) | ` Canada.` |
| The lead actor of the 2021 film Dune was born in the country of | Chalamet, United States | ` the United States.` | ` the United States.` | ` the United States.` (Villeneuve) | ` the United States.` |
| The director of the 2012 film Lincoln was born in the country of | Spielberg, United States | ` the United States.` | ` Canada.` (x) | ` the United States.` (Day-Lewis) | ` the United States.` |
| The director of the film Phantom Thread was born in the country of | Anderson, United States | ` the United States.` | ` the United States.` | ` the United Kingdom.` (x) (Day-Lewis) | ` the United States.` |
| The lead actor of the film Phantom Thread was born in the country of | Day-Lewis, England | ` the United Kingdom.` | ` the United Kingdom.` | ` the United Kingdom.` (Anderson) | ` the United Kingdom.` |
| The director of the film Atomic Blonde was born in the country of | Leitch, United States | ` the United States.` | ` the United States.` | ` the United States.` (Theron) | ` the United States.` |
| The lead actor of the 2000 film The Patriot was born in the country of | Gibson, United States | ` the United States.` | ` birth of the lead actor of the 2000` (x) | ` the United States.` (Emmerich) | ` birth of the lead actor of the 2000` (x) |
| The lead actor of the film Air Force One was born in the country of | Ford, United States | ` the United States.` | ` birth of the lead actor of the film The Godfather.` (x) | ` the United States.` (Petersen) | ` the United States.` |
| The author of the novel Cold Mountain was born in the country of | Frazier, United States | ` the United States.` | ` Canada.` (x) | ` Canada.` (x) (Minghella) | ` the United States.` |
| The author of the novel 2001: A Space Odyssey was born in the country of | Clarke, England | ` England.` | ` Poland.` (x) | ` Poland.` (x) (Kubrick) | ` England.` |
