# Task 6 results: crossed two-hop pairs, half A (analysis of runs/t6/SPEC.md)

Pairs (half A): 104; prompts 208. Layers [4, 8, 12, 16, 20, 24, 28]. Source: .hf27/t6/readout_A.pt; numbers also in results.json.

Checks: 5 old TwoHopFact items, J++ ranks equal to readout_9b.pt: 0/5 exactly (all ranks <= 300 equal; 6 of 35 ranks above 1,000 differ by 1 to 10, see .hf27/t6/readout_A.pt check1; top-10 hits identical); jpp + 0*A == jpp on every key: True.


## PRIMARY: needed vs associated, any layer, top-1 next-token exclusion


### read position: last

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.029 | 0.019 | +0.010 [+0.000, +0.024] | 206 |
| A | 0.170 | 0.155 | +0.015 [-0.015, +0.044] | 206 |
| jpp+A | 0.068 | 0.053 | +0.015 [-0.005, +0.039] | 206 |
| jlens | 0.034 | 0.019 | +0.015 [+0.000, +0.034] | 206 |

### read position: desc

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.255 | 0.178 | +0.077 [+0.029, +0.130] | 208 |
| A | 0.370 | 0.284 | +0.087 [+0.048, +0.130] | 208 |
| jpp+A | 0.399 | 0.269 | +0.130 [+0.082, +0.178] | 208 |
| jlens | 0.317 | 0.221 | +0.096 [+0.043, +0.149] | 208 |

## needed vs associated, any layer, top-5 next-token exclusion


### read position: last

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.029 | 0.019 | +0.010 [+0.000, +0.024] | 206 |
| A | 0.170 | 0.155 | +0.015 [-0.015, +0.044] | 206 |
| jpp+A | 0.068 | 0.053 | +0.015 [-0.005, +0.039] | 206 |
| jlens | 0.034 | 0.019 | +0.015 [+0.000, +0.034] | 206 |

### read position: desc

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.254 | 0.176 | +0.078 [+0.029, +0.131] | 205 |
| A | 0.376 | 0.283 | +0.093 [+0.049, +0.137] | 205 |
| jpp+A | 0.400 | 0.263 | +0.137 [+0.087, +0.186] | 205 |
| jlens | 0.317 | 0.215 | +0.102 [+0.049, +0.161] | 205 |

## Per layer (top-1 exclusion): needed / associated / difference


### last

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.01 / 0.01 / +0.00 | 0.03 / 0.02 / +0.01 |
| A | 0.01 / 0.01 / +0.00 | 0.03 / 0.03 / +0.00 | 0.02 / 0.02 / -0.00 | 0.03 / 0.06 / -0.02 | 0.11 / 0.08 / +0.02 | 0.11 / 0.07 / +0.03 | 0.07 / 0.06 / +0.01 |
| jpp+A | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.04 / 0.02 / +0.01 | 0.04 / 0.03 / +0.00 | 0.04 / 0.03 / +0.01 |
| jlens | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.00 / 0.00 / +0.00 | 0.03 / 0.02 / +0.01 | 0.02 / 0.02 / +0.00 |

### desc

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.02 / 0.01 / +0.00 | 0.04 / 0.03 / +0.01 | 0.04 / 0.03 / +0.00 | 0.04 / 0.04 / +0.00 | 0.05 / 0.03 / +0.02 | 0.05 / 0.05 / +0.00 | 0.25 / 0.17 / +0.08 |
| A | 0.04 / 0.02 / +0.02 | 0.11 / 0.08 / +0.02 | 0.12 / 0.09 / +0.03 | 0.15 / 0.15 / +0.00 | 0.18 / 0.16 / +0.02 | 0.25 / 0.20 / +0.05 | 0.33 / 0.21 / +0.12 |
| jpp+A | 0.04 / 0.03 / +0.01 | 0.07 / 0.05 / +0.02 | 0.08 / 0.07 / +0.01 | 0.11 / 0.08 / +0.02 | 0.11 / 0.10 / +0.01 | 0.15 / 0.12 / +0.03 | 0.39 / 0.24 / +0.15 |
| jlens | 0.02 / 0.01 / +0.01 | 0.04 / 0.02 / +0.02 | 0.05 / 0.03 / +0.02 | 0.04 / 0.03 / +0.01 | 0.08 / 0.07 / +0.00 | 0.13 / 0.10 / +0.03 | 0.28 / 0.19 / +0.09 |

## CO-PRIMARY S1. (Note: pooled over the pair, this equals the primary exactly whenever the two exclusion masks coincide, because the associated terms are the same two numbers: hit(prompt A, bridge B) + hit(prompt B, bridge A).)

## CO-PRIMARY S1. Same bridge, needed (its own prompt) vs only associated (the other prompt), any layer, top-1 exclusion


### last

| lens | bridge when needed | same bridge when associated | difference [95% CI] | n bridges |
|---|---|---|---|---|
| jpp | 0.029 | 0.019 | +0.010 [+0.000, +0.024] | 206 |
| A | 0.170 | 0.155 | +0.015 [-0.015, +0.044] | 206 |
| jpp+A | 0.068 | 0.053 | +0.015 [-0.005, +0.039] | 206 |
| jlens | 0.034 | 0.019 | +0.015 [+0.000, +0.034] | 206 |

### desc

| lens | bridge when needed | same bridge when associated | difference [95% CI] | n bridges |
|---|---|---|---|---|
| jpp | 0.255 | 0.178 | +0.077 [+0.029, +0.130] | 208 |
| A | 0.370 | 0.284 | +0.087 [+0.048, +0.130] | 208 |
| jpp+A | 0.399 | 0.269 | +0.130 [+0.082, +0.178] | 208 |
| jlens | 0.317 | 0.221 | +0.096 [+0.043, +0.149] | 208 |

## S2. Bridge hit on the mention prompt and on its own bridge-named prompt (last token, any layer, top-1 exclusion)

| lens | mention: bridge A | mention: bridge B | mention: either bridge (pooled) | named (own bridge, pooled; upper bound) |
|---|---|---|---|---|
| jpp | 0.058 (n=104) | 0.038 (n=104) | 0.048 (n=208) | 0.136 (n=206) |
| A | 0.125 (n=104) | 0.058 (n=104) | 0.091 (n=208) | 0.403 (n=206) |
| jpp+A | 0.106 (n=104) | 0.067 (n=104) | 0.087 (n=208) | 0.350 (n=206) |
| jlens | 0.087 (n=104) | 0.038 (n=104) | 0.062 (n=208) | 0.141 (n=206) |

## S3. Shuffled-label baseline (a bridge of another pair of the same family), any layer, top-1 exclusion


### last

| lens | needed | shuffled | needed - shuffled [95% CI] | n |
|---|---|---|---|---|
| jpp | 0.029 | 0.010 | +0.019 [-0.015, +0.053] | 206 |
| A | 0.170 | 0.087 | +0.083 [+0.010, +0.155] | 206 |
| jpp+A | 0.068 | 0.019 | +0.049 [+0.010, +0.092] | 206 |
| jlens | 0.034 | 0.010 | +0.024 [-0.010, +0.058] | 206 |

### desc

| lens | needed | shuffled | needed - shuffled [95% CI] | n |
|---|---|---|---|---|
| jpp | 0.255 | 0.005 | +0.250 [+0.188, +0.317] | 208 |
| A | 0.370 | 0.120 | +0.250 [+0.154, +0.346] | 208 |
| jpp+A | 0.399 | 0.024 | +0.375 [+0.303, +0.447] | 208 |
| jlens | 0.317 | 0.005 | +0.312 [+0.240, +0.385] | 208 |

Cells: needed/associated: difference [95% CI].

## per family: needed - associated, last token, any layer, top-1 exclusion

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| book_film | 35 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.11/0.10: +0.01 [-0.03, +0.06] | 0.03/0.00: +0.03 [+0.00, +0.07] | 0.01/0.00: +0.01 [+0.00, +0.04] |
| film | 32 | 0.02/0.00: +0.02 [+0.00, +0.05] | 0.11/0.09: +0.02 [-0.03, +0.08] | 0.03/0.05: -0.02 [-0.06, +0.00] | 0.02/0.00: +0.02 [+0.00, +0.05] |
| person | 11 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.41/0.45: -0.05 [-0.14, +0.00] | 0.09/0.09: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| band | 9 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| succession | 7 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.29/0.29: +0.00 [+0.00, +0.00] | 0.21/0.14: +0.07 [+0.00, +0.21] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| country | 6 | 0.40/0.30: +0.10 [+0.00, +0.30] | 0.40/0.30: +0.10 [+0.00, +0.30] | 0.40/0.30: +0.10 [+0.00, +0.30] | 0.40/0.30: +0.10 [+0.00, +0.30] |
| company | 3 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.17/0.00: +0.17 [+0.00, +0.50] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| state | 1 | 0.50/0.50: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] |

## per second relation: needed - associated, last token, any layer, top-1 exclusion

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| was born in the city of | 50 | 0.01/0.00: +0.01 [+0.00, +0.03] | 0.19/0.15: +0.04 [+0.01, +0.08] | 0.08/0.07: +0.01 [-0.02, +0.04] | 0.02/0.00: +0.02 [+0.00, +0.05] |
| was born in the year | 40 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.10/0.12: -0.03 [-0.08, +0.01] | 0.01/0.00: +0.01 [+0.00, +0.04] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| was born in the country of | 7 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.14/0.14: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| lies on the river | 2 | 0.50/0.25: +0.25 [+0.00, +0.50] | 1.00/0.75: +0.25 [+0.00, +0.50] | 0.50/0.25: +0.25 [+0.00, +0.50] | 0.50/0.25: +0.25 [+0.00, +0.50] |
| is in the region of | 1 | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] |
| was founded in the year | 1 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| is in the province of | 1 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| is home to the Super Rugby team called the | 1 | 1.00/1.00: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] |
| is home to the NHL team called the | 1 | nan/nan: +nan [+nan, +nan] | nan/nan: +nan [+nan, +nan] | nan/nan: +nan [+nan, +nan] | nan/nan: +nan [+nan, +nan] |

## both bridges single-token: needed - associated, last token, any layer, top-1 exclusion

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| not both single | 73 | 0.02/0.01: +0.01 [+0.00, +0.02] | 0.14/0.14: +0.00 [-0.03, +0.03] | 0.04/0.03: +0.01 [+0.00, +0.02] | 0.02/0.01: +0.01 [+0.00, +0.02] |
| both single | 31 | 0.05/0.03: +0.02 [+0.00, +0.05] | 0.23/0.18: +0.05 [-0.02, +0.12] | 0.13/0.10: +0.03 [-0.02, +0.10] | 0.07/0.03: +0.03 [+0.00, +0.08] |

## confidence: needed - associated, last token, any layer, top-1 exclusion

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| high | 94 | 0.02/0.01: +0.01 [+0.00, +0.03] | 0.17/0.16: +0.01 [-0.02, +0.04] | 0.06/0.05: +0.02 [-0.01, +0.04] | 0.03/0.01: +0.02 [+0.00, +0.04] |
| medium | 10 | 0.10/0.10: +0.00 [+0.00, +0.00] | 0.15/0.10: +0.05 [+0.00, +0.15] | 0.10/0.10: +0.00 [+0.00, +0.00] | 0.10/0.10: +0.00 [+0.00, +0.00] |


STRICT subset: 2 pairs (4 prompts) in half A, below the 20-prompt minimum of the SPEC: not reported.


# EXPLORATORY (post hoc, NOT in the SPEC; half A only; half B unread)

Asked for after the pre-specified results were read. Code: scripts/t6/t6_x.py (read-out), t6_xanalyze.py.

## X1. Name tokens

First-name tokens = scorable tokens that come only from the given-name word of a multi-word person alias (titles such as Lord / Prince / King removed). Distinctive = all other scorable tokens (surnames, single-word names, all tokens of city bridges). Prompts whose needed bridge has >= 1 distinctive token: 159 of 208; with >= 1 first-name token: 156. A prompt is used only when BOTH bridges have tokens of the class.


### (a) distinctive tokens only, desc

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.162 | 0.092 | +0.069 [+0.023, +0.123] | 130 |
| A | 0.200 | 0.138 | +0.062 [+0.023, +0.100] | 130 |
| jpp+A | 0.192 | 0.131 | +0.062 [+0.023, +0.108] | 130 |
| jlens | 0.192 | 0.115 | +0.077 [+0.038, +0.123] | 130 |

### (a) distinctive tokens only, last

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.039 | 0.031 | +0.008 [+0.000, +0.023] | 128 |
| A | 0.086 | 0.070 | +0.016 [+0.000, +0.039] | 128 |
| jpp+A | 0.055 | 0.039 | +0.016 [+0.000, +0.039] | 128 |
| jlens | 0.047 | 0.031 | +0.016 [+0.000, +0.039] | 128 |

### (b) first-name tokens only, desc

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.250 | 0.188 | +0.062 [+0.008, +0.125] | 128 |
| A | 0.359 | 0.305 | +0.055 [+0.008, +0.109] | 128 |
| jpp+A | 0.398 | 0.281 | +0.117 [+0.070, +0.172] | 128 |
| jlens | 0.281 | 0.227 | +0.055 [+0.000, +0.117] | 128 |

### (b) first-name tokens only, last

| lens | needed | associated | needed - associated [95% CI] | n prompts |
|---|---|---|---|---|
| jpp | 0.008 | 0.000 | +0.008 [+0.000, +0.023] | 128 |
| A | 0.172 | 0.156 | +0.016 [-0.016, +0.055] | 128 |
| jpp+A | 0.047 | 0.031 | +0.016 [-0.016, +0.047] | 128 |
| jlens | 0.000 | 0.000 | +0.000 [+0.000, +0.000] | 128 |

## X2. Role-matched shuffle

The needed bridge vs the needed bridge of another half-A pair with the same first relation (years removed; seed 0; never the same subject). Available for 170 of 208 prompts. Full scorable sets.


### desc

| lens | needed | role-shuffled | needed - role-shuffled [95% CI] | n |
|---|---|---|---|---|
| jpp | 0.271 | 0.006 | +0.265 [+0.192, +0.339] | 170 |
| A | 0.359 | 0.100 | +0.259 [+0.175, +0.339] | 170 |
| jpp+A | 0.394 | 0.035 | +0.359 [+0.284, +0.433] | 170 |
| jlens | 0.329 | 0.006 | +0.324 [+0.250, +0.401] | 170 |

### last

| lens | needed | role-shuffled | needed - role-shuffled [95% CI] | n |
|---|---|---|---|---|
| jpp | 0.036 | 0.006 | +0.030 [+0.000, +0.069] | 168 |
| A | 0.161 | 0.048 | +0.113 [+0.048, +0.180] | 168 |
| jpp+A | 0.071 | 0.036 | +0.036 [-0.006, +0.086] | 168 |
| jlens | 0.042 | 0.006 | +0.036 [+0.006, +0.076] | 168 |

## X3. Subsets at the descriptor (primary definition: full scorable sets)

Cells: needed/associated: difference [95% CI].

### per family, desc

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| book_film | 35 | 0.17/0.07: +0.10 [+0.01, +0.20] | 0.29/0.17: +0.11 [+0.06, +0.19] | 0.36/0.19: +0.17 [+0.07, +0.27] | 0.27/0.11: +0.16 [+0.06, +0.27] |
| film | 32 | 0.27/0.23: +0.03 [-0.03, +0.09] | 0.34/0.30: +0.05 [+0.00, +0.11] | 0.36/0.30: +0.06 [+0.02, +0.12] | 0.33/0.27: +0.06 [-0.03, +0.16] |
| person | 11 | 0.27/0.18: +0.09 [+0.00, +0.27] | 0.45/0.36: +0.09 [+0.00, +0.23] | 0.50/0.32: +0.18 [+0.00, +0.41] | 0.36/0.27: +0.09 [+0.00, +0.27] |
| band | 9 | 0.39/0.22: +0.17 [+0.00, +0.33] | 0.44/0.28: +0.17 [+0.00, +0.39] | 0.50/0.33: +0.17 [+0.00, +0.33] | 0.33/0.33: +0.00 [+0.00, +0.00] |
| succession | 7 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.36/0.43: -0.07 [-0.21, +0.00] | 0.21/0.14: +0.07 [+0.00, +0.21] | 0.07/0.00: +0.07 [+0.00, +0.21] |
| country | 6 | 0.67/0.58: +0.08 [+0.00, +0.25] | 0.67/0.58: +0.08 [+0.00, +0.25] | 0.67/0.58: +0.08 [+0.00, +0.25] | 0.67/0.58: +0.08 [+0.00, +0.25] |
| company | 3 | 0.33/0.17: +0.17 [-0.50, +1.00] | 0.50/0.17: +0.33 [+0.00, +1.00] | 0.50/0.17: +0.33 [+0.00, +1.00] | 0.33/0.17: +0.17 [-0.50, +1.00] |
| state | 1 | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] |

### per second relation, desc

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| was born in the city of | 50 | 0.17/0.11: +0.06 [+0.01, +0.12] | 0.28/0.22: +0.06 [+0.01, +0.12] | 0.32/0.21: +0.11 [+0.06, +0.17] | 0.25/0.14: +0.11 [+0.03, +0.19] |
| was born in the year | 40 | 0.29/0.19: +0.10 [+0.01, +0.20] | 0.39/0.26: +0.12 [+0.05, +0.21] | 0.44/0.25: +0.19 [+0.09, +0.30] | 0.32/0.22: +0.10 [+0.01, +0.20] |
| was born in the country of | 7 | 0.29/0.21: +0.07 [+0.00, +0.21] | 0.64/0.57: +0.07 [+0.00, +0.21] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.43/0.43: +0.00 [+0.00, +0.00] |
| lies on the river | 2 | 0.75/0.50: +0.25 [+0.00, +0.50] | 0.75/0.50: +0.25 [+0.00, +0.50] | 0.75/0.50: +0.25 [+0.00, +0.50] | 0.75/0.50: +0.25 [+0.00, +0.50] |
| is in the region of | 1 | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] |
| is home to the NHL team called the | 1 | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] |
| was founded in the year | 1 | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] | 0.50/0.50: +0.00 [+0.00, +0.00] |
| is in the province of | 1 | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] | 0.00/0.00: +0.00 [+0.00, +0.00] |
| is home to the Super Rugby team called the | 1 | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] | 1.00/1.00: +0.00 [+0.00, +0.00] |

### both bridges single-token, desc

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| not both single | 73 | 0.23/0.16: +0.07 [+0.02, +0.13] | 0.36/0.27: +0.08 [+0.04, +0.13] | 0.37/0.25: +0.12 [+0.07, +0.18] | 0.29/0.20: +0.10 [+0.04, +0.16] |
| both single | 31 | 0.31/0.21: +0.10 [+0.00, +0.21] | 0.40/0.31: +0.10 [+0.00, +0.21] | 0.47/0.32: +0.15 [+0.05, +0.24] | 0.37/0.27: +0.10 [+0.00, +0.19] |

### confidence, desc

| subset | pairs | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| high | 94 | 0.23/0.17: +0.06 [+0.02, +0.11] | 0.37/0.29: +0.08 [+0.04, +0.12] | 0.39/0.27: +0.12 [+0.07, +0.16] | 0.30/0.21: +0.09 [+0.04, +0.14] |
| medium | 10 | 0.45/0.25: +0.20 [-0.05, +0.50] | 0.40/0.25: +0.15 [+0.00, +0.40] | 0.50/0.25: +0.25 [+0.00, +0.55] | 0.45/0.30: +0.15 [-0.10, +0.50] |

### X1(a) distinctive tokens only, desc, per layer: needed / associated / difference

| lens | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|
| jpp | 0.03 / 0.02 / +0.01 | 0.06 / 0.05 / +0.02 | 0.06 / 0.05 / +0.01 | 0.05 / 0.05 / +0.01 | 0.06 / 0.03 / +0.03 | 0.06 / 0.05 / +0.02 | 0.15 / 0.08 / +0.06 |
| A | 0.05 / 0.02 / +0.02 | 0.08 / 0.05 / +0.02 | 0.08 / 0.07 / +0.02 | 0.09 / 0.08 / +0.01 | 0.11 / 0.09 / +0.02 | 0.17 / 0.12 / +0.05 | 0.18 / 0.11 / +0.07 |
| jpp+A | 0.06 / 0.05 / +0.02 | 0.08 / 0.05 / +0.03 | 0.08 / 0.07 / +0.01 | 0.10 / 0.08 / +0.02 | 0.12 / 0.09 / +0.02 | 0.14 / 0.11 / +0.03 | 0.18 / 0.12 / +0.07 |
| jlens | 0.03 / 0.02 / +0.02 | 0.05 / 0.03 / +0.02 | 0.07 / 0.03 / +0.04 | 0.05 / 0.04 / +0.02 | 0.08 / 0.07 / +0.01 | 0.15 / 0.11 / +0.04 | 0.14 / 0.08 / +0.05 |

## X5. Reading the exploratory numbers (post hoc)

- Association: at the descriptor the associated bridge reaches about 70% of the needed bridge's hit rate (jpp 0.178 / 0.255, A 0.284 / 0.370, jpp+A 0.269 / 0.399, jlens 0.221 / 0.317). Most of the bridge signal there is association with the subject.
- Relation-specific part: the remaining +0.08 to +0.13 (primary). It is concentrated at L28 (jpp+A +0.15 at L28, at most +0.03 at L4-L24).
- X1(a), distinctive tokens only: hit rates fall to 0.16-0.20, but needed - associated stays +0.06 to +0.08 with every interval above 0. The relation-specific part is not only first names. First-name tokens alone carry a similar difference (+0.06 to +0.12).
- X2: a role-matched name from another subject almost never hits (0.006 to 0.10), so needed - role-shuffled is +0.26 to +0.36. The lenses are not just printing names typical of the role; the signal is tied to the subject.
- At the last token every X1 and X2 contrast is +0.04 or smaller, except the A-lens against the role shuffle (+0.11 [+0.05, +0.18]).
