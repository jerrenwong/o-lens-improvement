# Task 6, half B: one-time confirmation (24 Dec 2026, Qwen3.5-9B)

Rules fixed beforehand in `SPEC_halfB.md` (commit af60a5c, 17:37Z; half B read 17:53-18:07Z). Half B: 106 pairs, 212 prompts, 106 subjects. Half A: 104
pairs, 208 prompts, 10 Dec numbers. Needed = the person or place the descriptor refers to. Associated = the one the other prompt of the pair refers to.
A rate is the share of prompts where a lens has it in its top 10. Numbers also in `results_halfB.json`.

## Summary

- **P1 and P2: the gap is there again in half B.** At the end of the descriptor all four lenses show the needed bridge more often than the
  associated one, by +0.052 to +0.090, every interval above 0. P1 and P2 are the same number here because no bridge was excluded, so this is
  one confirmation per lens, not two.
- **The gap is smaller than in half A for all four lenses,** most of all for J++ + A-lens (+0.130 in A, +0.052 in B). In half B this combination has no larger gap than J++ alone (+0.061).
- **C3, surname-like tokens only: confirmed for two lenses of four.** A-lens and J-lens +0.029, intervals above 0. J++ +0.015 (lower end exactly 0) and
  J++ + A-lens +0.007 include 0. In half A it was +0.062 to +0.077 for all four, so much of the gap in half B runs through first names.
- **C4, layer 28 alone: the gap is there again** for all four lenses (+0.061 to +0.104, intervals above 0). At layers 4 to 24 it is at most +0.03 in half B.
- **Most of the signal is association with the subject.** In half B the associated bridge is shown 78% to 89% as often as the needed one (half A: 67% to 77%).
- **At the last token of the prompt** the any-layer gaps in half B are +0.005 to +0.024, all intervals including 0. One of the 12 last-token intervals in half B is above 0
  (A-lens at layer 28 alone, +0.047 [+0.014, +0.080]); it was not a confirmatory statistic.

## Gate (half A read again on this pod): passed

All 16 pairs of rates are within one prompt of the 10 Dec values; 9 of 16 match exactly. J++ P1 is .255 / .178 as before. The read-out is not bit-identical (new
software and GPU): 45 of 61,152 stored rank entries cross the top-10 line. Differences between the two reads in needed - associated are at most two prompts (0.010, J-lens at layer 28). Table: `gate_halfB.md`.

## Confirmatory statistics, descriptor's last token

| statistic | lens | A: needed / assoc. | A: difference [95% CI] | A: n | B: needed / assoc. | B: difference [95% CI] | B: n | half B interval |
|---|---|---|---|---|---|---|---|---|
| P1 | jpp | 0.255 / 0.178 | +0.077 [+0.029, +0.130] | 208 | 0.382 / 0.321 | +0.061 [+0.028, +0.094] | 212 | above 0 |
| P1 | A | 0.370 / 0.284 | +0.087 [+0.048, +0.130] | 208 | 0.448 / 0.396 | +0.052 [+0.009, +0.094] | 212 | above 0 |
| P1 | jpp+A | 0.399 / 0.269 | +0.130 [+0.082, +0.178] | 208 | 0.453 / 0.401 | +0.052 [+0.019, +0.085] | 212 | above 0 |
| P1 | jlens | 0.317 / 0.221 | +0.096 [+0.043, +0.149] | 208 | 0.415 / 0.325 | +0.090 [+0.052, +0.127] | 212 | above 0 |
| P2 | jpp | 0.255 / 0.178 | +0.077 [+0.029, +0.130] | 208 | 0.382 / 0.321 | +0.061 [+0.028, +0.094] | 212 | above 0 |
| P2 | A | 0.370 / 0.284 | +0.087 [+0.048, +0.130] | 208 | 0.448 / 0.396 | +0.052 [+0.009, +0.094] | 212 | above 0 |
| P2 | jpp+A | 0.399 / 0.269 | +0.130 [+0.082, +0.178] | 208 | 0.453 / 0.401 | +0.052 [+0.019, +0.085] | 212 | above 0 |
| P2 | jlens | 0.317 / 0.221 | +0.096 [+0.043, +0.149] | 208 | 0.415 / 0.325 | +0.090 [+0.052, +0.127] | 212 | above 0 |
| C3 | jpp | 0.162 / 0.092 | +0.069 [+0.023, +0.123] | 130 | 0.257 / 0.243 | +0.015 [+0.000, +0.037] | 136 | includes 0 |
| C3 | A | 0.200 / 0.138 | +0.062 [+0.023, +0.100] | 130 | 0.265 / 0.235 | +0.029 [+0.007, +0.059] | 136 | above 0 |
| C3 | jpp+A | 0.192 / 0.131 | +0.062 [+0.023, +0.108] | 130 | 0.257 / 0.250 | +0.007 [-0.015, +0.029] | 136 | includes 0 |
| C3 | jlens | 0.192 / 0.115 | +0.077 [+0.038, +0.123] | 130 | 0.235 / 0.206 | +0.029 [+0.007, +0.059] | 136 | above 0 |
| C4 | jpp | 0.250 / 0.168 | +0.082 [+0.034, +0.130] | 208 | 0.373 / 0.297 | +0.075 [+0.038, +0.113] | 212 | above 0 |
| C4 | A | 0.332 / 0.212 | +0.120 [+0.072, +0.173] | 208 | 0.401 / 0.311 | +0.090 [+0.047, +0.127] | 212 | above 0 |
| C4 | jpp+A | 0.394 / 0.240 | +0.154 [+0.106, +0.207] | 208 | 0.434 / 0.373 | +0.061 [+0.024, +0.094] | 212 | above 0 |
| C4 | jlens | 0.279 / 0.188 | +0.091 [+0.048, +0.139] | 208 | 0.387 / 0.283 | +0.104 [+0.061, +0.146] | 212 | above 0 |

## Pooled A + B (descriptive)

| statistic | lens | needed / assoc. | difference [95% CI] | n |
|---|---|---|---|---|
| P1 | jpp | 0.319 / 0.250 | +0.069 [+0.040, +0.100] | 420 |
| P1 | A | 0.410 / 0.340 | +0.069 [+0.040, +0.098] | 420 |
| P1 | jpp+A | 0.426 / 0.336 | +0.090 [+0.062, +0.121] | 420 |
| P1 | jlens | 0.367 / 0.274 | +0.093 [+0.060, +0.126] | 420 |
| P2 | jpp | 0.319 / 0.250 | +0.069 [+0.040, +0.100] | 420 |
| P2 | A | 0.410 / 0.340 | +0.069 [+0.040, +0.098] | 420 |
| P2 | jpp+A | 0.426 / 0.336 | +0.090 [+0.062, +0.121] | 420 |
| P2 | jlens | 0.367 / 0.274 | +0.093 [+0.060, +0.126] | 420 |
| C3 | jpp | 0.211 / 0.169 | +0.041 [+0.015, +0.071] | 266 |
| C3 | A | 0.233 / 0.188 | +0.045 [+0.023, +0.071] | 266 |
| C3 | jpp+A | 0.226 / 0.192 | +0.034 [+0.008, +0.060] | 266 |
| C3 | jlens | 0.214 / 0.162 | +0.053 [+0.026, +0.079] | 266 |
| C4 | jpp | 0.312 / 0.233 | +0.079 [+0.048, +0.110] | 420 |
| C4 | A | 0.367 / 0.262 | +0.105 [+0.071, +0.138] | 420 |
| C4 | jpp+A | 0.414 / 0.307 | +0.107 [+0.076, +0.140] | 420 |
| C4 | jlens | 0.333 / 0.236 | +0.098 [+0.067, +0.131] | 420 |

## Per layer, descriptor, P1 (descriptive): needed / associated / difference

| lens | half | L4 | L8 | L12 | L16 | L20 | L24 | L28 |
|---|---|---|---|---|---|---|---|---|
| jpp | A | 0.02 / 0.01 / +0.00 | 0.04 / 0.03 / +0.01 | 0.04 / 0.03 / +0.00 | 0.04 / 0.04 / +0.00 | 0.05 / 0.03 / +0.02 | 0.05 / 0.05 / +0.00 | 0.25 / 0.17 / +0.08 |
| jpp | B | 0.05 / 0.05 / +0.00 | 0.08 / 0.06 / +0.01 | 0.08 / 0.06 / +0.02 | 0.11 / 0.09 / +0.02 | 0.08 / 0.06 / +0.02 | 0.09 / 0.08 / +0.00 | 0.37 / 0.30 / +0.08 |
| A | A | 0.04 / 0.02 / +0.02 | 0.11 / 0.08 / +0.02 | 0.12 / 0.09 / +0.03 | 0.15 / 0.15 / +0.00 | 0.18 / 0.16 / +0.02 | 0.25 / 0.20 / +0.05 | 0.33 / 0.21 / +0.12 |
| A | B | 0.08 / 0.08 / -0.00 | 0.15 / 0.15 / +0.00 | 0.16 / 0.15 / +0.01 | 0.17 / 0.16 / +0.02 | 0.23 / 0.21 / +0.02 | 0.28 / 0.25 / +0.03 | 0.40 / 0.31 / +0.09 |
| jpp+A | A | 0.04 / 0.03 / +0.01 | 0.07 / 0.05 / +0.02 | 0.08 / 0.07 / +0.01 | 0.11 / 0.08 / +0.02 | 0.11 / 0.10 / +0.01 | 0.15 / 0.12 / +0.03 | 0.39 / 0.24 / +0.15 |
| jpp+A | B | 0.09 / 0.09 / +0.00 | 0.12 / 0.11 / +0.00 | 0.13 / 0.13 / -0.00 | 0.16 / 0.17 / -0.00 | 0.17 / 0.16 / +0.01 | 0.18 / 0.16 / +0.02 | 0.43 / 0.37 / +0.06 |
| jlens | A | 0.02 / 0.01 / +0.01 | 0.04 / 0.02 / +0.02 | 0.05 / 0.03 / +0.02 | 0.04 / 0.03 / +0.01 | 0.08 / 0.07 / +0.00 | 0.13 / 0.10 / +0.03 | 0.28 / 0.19 / +0.09 |
| jlens | B | 0.04 / 0.04 / +0.00 | 0.09 / 0.08 / +0.01 | 0.08 / 0.07 / +0.01 | 0.10 / 0.08 / +0.02 | 0.11 / 0.08 / +0.02 | 0.16 / 0.13 / +0.03 | 0.39 / 0.28 / +0.10 |

## Last token of the prompt (descriptive)

| statistic | lens | A: needed / assoc. | A: difference [95% CI] | A: n | B: needed / assoc. | B: difference [95% CI] | B: n |
|---|---|---|---|---|---|---|---|
| P1 | jpp | 0.029 / 0.019 | +0.010 [+0.000, +0.024] | 206 | 0.071 / 0.066 | +0.005 [-0.009, +0.019] | 212 |
| P1 | A | 0.170 / 0.155 | +0.015 [-0.015, +0.044] | 206 | 0.208 / 0.184 | +0.024 [-0.014, +0.061] | 212 |
| P1 | jpp+A | 0.068 / 0.053 | +0.015 [-0.005, +0.039] | 206 | 0.113 / 0.108 | +0.005 [-0.019, +0.033] | 212 |
| P1 | jlens | 0.034 / 0.019 | +0.015 [+0.000, +0.034] | 206 | 0.075 / 0.066 | +0.009 [-0.009, +0.028] | 212 |
| C3 | jpp | 0.039 / 0.031 | +0.008 [+0.000, +0.023] | 128 | 0.110 / 0.096 | +0.015 [+0.000, +0.037] | 136 |
| C3 | A | 0.086 / 0.070 | +0.016 [+0.000, +0.039] | 128 | 0.162 / 0.147 | +0.015 [-0.022, +0.051] | 136 |
| C3 | jpp+A | 0.055 / 0.039 | +0.016 [+0.000, +0.039] | 128 | 0.147 / 0.118 | +0.029 [+0.000, +0.066] | 136 |
| C3 | jlens | 0.047 / 0.031 | +0.016 [+0.000, +0.039] | 128 | 0.103 / 0.096 | +0.007 [-0.015, +0.037] | 136 |
| C4 | jpp | 0.029 / 0.019 | +0.010 [+0.000, +0.024] | 206 | 0.066 / 0.066 | +0.000 [-0.014, +0.014] | 212 |
| C4 | A | 0.073 / 0.058 | +0.015 [-0.010, +0.039] | 206 | 0.142 / 0.094 | +0.047 [+0.014, +0.080] | 212 |
| C4 | jpp+A | 0.039 / 0.029 | +0.010 [+0.000, +0.024] | 206 | 0.085 / 0.075 | +0.009 [-0.009, +0.028] | 212 |
| C4 | jlens | 0.019 / 0.019 | +0.000 [+0.000, +0.000] | 206 | 0.066 / 0.057 | +0.009 [+0.000, +0.024] | 212 |

## Baselines and upper bound (descriptive, any layer)

| lens | half | needed vs shuffled bridge, descriptor | needed vs role-shuffled, descriptor | mention prompt, either bridge | bridge-named prompt, own bridge |
|---|---|---|---|---|---|
| jpp | A | 0.255 / 0.005 (n=208) | 0.271 / 0.006 (n=170) | 0.048 (n=208) | 0.136 (n=206) |
| jpp | B | 0.382 / 0.000 (n=212) | 0.381 / 0.005 (n=194) | 0.066 (n=212) | 0.223 (n=211) |
| A | A | 0.370 / 0.120 (n=208) | 0.359 / 0.100 (n=170) | 0.091 (n=208) | 0.403 (n=206) |
| A | B | 0.448 / 0.104 (n=212) | 0.454 / 0.108 (n=194) | 0.137 (n=212) | 0.436 (n=211) |
| jpp+A | A | 0.399 / 0.024 (n=208) | 0.394 / 0.035 (n=170) | 0.087 (n=208) | 0.350 (n=206) |
| jpp+A | B | 0.453 / 0.052 (n=212) | 0.459 / 0.026 (n=194) | 0.118 (n=212) | 0.384 (n=211) |
| jlens | A | 0.317 / 0.005 (n=208) | 0.329 / 0.006 (n=170) | 0.062 (n=208) | 0.141 (n=206) |
| jlens | B | 0.415 / 0.033 (n=212) | 0.423 / 0.005 (n=194) | 0.071 (n=212) | 0.237 (n=211) |

## Limits

- One model, one prompt format. The model completes few of these chains (half B has 4 strict pairs), so this is about which entity a descriptor refers to, not about a computed hop.
- 16 intervals, no correction for their number. P1, P2 and C4 share most of their data.
- C3 in half B rests on few prompts: +0.029 is a net 4 of 136. Re-reading half A moved rates by up to one prompt (0.008 at this n), so the C3 intervals that end near 0 are
  fragile in both directions.
- Two parts of the half A / half B difference cannot be separated here: chance, and different family mixes (half B has more films and bands, fewer book-film and person pairs).
- The pooled A + B numbers are descriptive. C3 and C4 were found on half A, so pooling carries that selection.
- Half B has now been read and cannot serve as held-back data again.
