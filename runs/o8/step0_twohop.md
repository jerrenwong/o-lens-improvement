# o8 step 4: two-hop needed vs associated on 27B (half A only; half B unread)

Set: probes/twohop_pairs_v1_27b.json (runs/o8/verify_27b.md). Half A: 129 pairs, 258 prompts; STRICT pairs in half A: 7 (14 prompts) (< 20 prompts: strict table not reported).
Hit = the bridge (any scorable token's word group) among the top-k AR-ranked spans (O-lens; mean over 3 seeds) or in the top-10 f4 groups (token lenses). Top-1 next-token exclusion. P1 = needed - associated over prompts; P2 = same bridge needed vs associated. 95% cluster bootstrap over subjects (2,000, seed 0). O-lens P1 seed range in braces.


## Read position: end of descriptor, main

| lens | n | needed | associated | P1 needed - assoc. [95%] | P2 same bridge [95%] (n) |
|---|---|---|---|---|---|
| O-lens k=1, any of 5 layers | 258 | 0.829 | 0.456 | +0.373 [+0.318, +0.429] {+0.349, +0.388} | +0.373 [+0.318, +0.429] (258) |
| O-lens k=4, any of 5 layers | 258 | 0.880 | 0.614 | +0.266 [+0.217, +0.313] {+0.248, +0.283} | +0.266 [+0.217, +0.313] (258) |
| O-lens k=16, any of 5 layers | 258 | 0.912 | 0.760 | +0.152 [+0.114, +0.194] {+0.147, +0.159} | +0.152 [+0.114, +0.194] (258) |
| O-lens k=1, any of 40/48/56 | 258 | 0.791 | 0.402 | +0.389 [+0.328, +0.447] {+0.368, +0.407} | +0.389 [+0.328, +0.447] (258) |
| O-lens k=4, any of 40/48/56 | 258 | 0.868 | 0.550 | +0.318 [+0.264, +0.370] {+0.310, +0.329} | +0.318 [+0.264, +0.370] (258) |
| O-lens k=16, any of 40/48/56 | 258 | 0.906 | 0.712 | +0.194 [+0.152, +0.236] {+0.186, +0.205} | +0.194 [+0.152, +0.236] (258) |
| J++ top-10, any of 40/48/56 | 258 | 0.085 | 0.074 | +0.012 [-0.004, +0.027] | +0.012 [-0.004, +0.027] (258) |
| A-lens top-10, any of 40/48/56 | 258 | 0.295 | 0.260 | +0.035 [+0.004, +0.070] | +0.035 [+0.004, +0.070] (258) |
| J++ + A-lens top-10, any of 40/48/56 | 258 | 0.186 | 0.140 | +0.047 [+0.012, +0.081] | +0.047 [+0.012, +0.081] (258) |

## Read position: end of descriptor, per layer

| lens | n | needed | associated | P1 needed - assoc. [95%] | P2 same bridge [95%] (n) |
|---|---|---|---|---|---|
| O-lens k=16, L36 | 258 | 0.851 | 0.537 | +0.314 [+0.262, +0.370] {+0.302, +0.326} | +0.314 [+0.262, +0.370] (258) |
| O-lens k=4, L36 | 258 | 0.778 | 0.377 | +0.401 [+0.339, +0.457] {+0.372, +0.434} | +0.401 [+0.339, +0.457] (258) |
| O-lens k=16, L40 | 258 | 0.854 | 0.492 | +0.362 [+0.306, +0.419] {+0.360, +0.364} | +0.362 [+0.306, +0.419] (258) |
| O-lens k=4, L40 | 258 | 0.780 | 0.354 | +0.426 [+0.368, +0.483] {+0.407, +0.446} | +0.426 [+0.368, +0.483] (258) |
| J++ top-10, L40 | 258 | 0.062 | 0.047 | +0.016 [+0.004, +0.031] | +0.016 [+0.004, +0.031] (258) |
| A-lens top-10, L40 | 258 | 0.202 | 0.155 | +0.047 [+0.016, +0.081] | +0.047 [+0.016, +0.081] (258) |
| J++ + A-lens top-10, L40 | 258 | 0.105 | 0.089 | +0.016 [-0.008, +0.039] | +0.016 [-0.008, +0.039] (258) |
| O-lens k=16, L44 | 258 | 0.858 | 0.503 | +0.355 [+0.302, +0.410] {+0.349, +0.360} | +0.355 [+0.302, +0.410] (258) |
| O-lens k=4, L44 | 258 | 0.752 | 0.349 | +0.403 [+0.348, +0.456] {+0.388, +0.415} | +0.403 [+0.348, +0.456] (258) |
| O-lens k=16, L48 | 258 | 0.844 | 0.522 | +0.322 [+0.267, +0.377] {+0.298, +0.341} | +0.322 [+0.267, +0.377] (258) |
| O-lens k=4, L48 | 258 | 0.762 | 0.364 | +0.398 [+0.337, +0.459] {+0.388, +0.415} | +0.398 [+0.337, +0.459] (258) |
| J++ top-10, L48 | 258 | 0.066 | 0.050 | +0.016 [+0.004, +0.031] | +0.016 [+0.004, +0.031] (258) |
| A-lens top-10, L48 | 258 | 0.178 | 0.159 | +0.019 [-0.012, +0.050] | +0.019 [-0.012, +0.050] (258) |
| J++ + A-lens top-10, L48 | 258 | 0.105 | 0.078 | +0.027 [+0.004, +0.054] | +0.027 [+0.004, +0.054] (258) |
| O-lens k=16, L56 | 258 | 0.851 | 0.534 | +0.318 [+0.265, +0.370] {+0.314, +0.326} | +0.318 [+0.265, +0.370] (258) |
| O-lens k=4, L56 | 258 | 0.770 | 0.395 | +0.375 [+0.314, +0.435] {+0.353, +0.399} | +0.375 [+0.314, +0.435] (258) |
| J++ top-10, L56 | 258 | 0.078 | 0.066 | +0.012 [-0.004, +0.027] | +0.012 [-0.004, +0.027] (258) |
| A-lens top-10, L56 | 258 | 0.260 | 0.209 | +0.050 [+0.019, +0.085] | +0.050 [+0.019, +0.085] (258) |
| J++ + A-lens top-10, L56 | 258 | 0.178 | 0.120 | +0.058 [+0.027, +0.093] | +0.058 [+0.027, +0.093] (258) |

## Read position: last token of prompt, main

| lens | n | needed | associated | P1 needed - assoc. [95%] | P2 same bridge [95%] (n) |
|---|---|---|---|---|---|
| O-lens k=1, any of 5 layers | 257 | 0.536 | 0.163 | +0.372 [+0.320, +0.428] {+0.362, +0.389} | +0.372 [+0.320, +0.428] (257) |
| O-lens k=4, any of 5 layers | 257 | 0.682 | 0.297 | +0.385 [+0.328, +0.443] {+0.374, +0.393} | +0.385 [+0.328, +0.443] (257) |
| O-lens k=16, any of 5 layers | 257 | 0.790 | 0.458 | +0.332 [+0.278, +0.387] {+0.323, +0.346} | +0.333 [+0.279, +0.388] (257) |
| O-lens k=1, any of 40/48/56 | 257 | 0.490 | 0.115 | +0.375 [+0.323, +0.428] {+0.362, +0.397} | +0.375 [+0.323, +0.428] (257) |
| O-lens k=4, any of 40/48/56 | 257 | 0.611 | 0.252 | +0.359 [+0.307, +0.415] {+0.331, +0.377} | +0.359 [+0.307, +0.415] (257) |
| O-lens k=16, any of 40/48/56 | 257 | 0.746 | 0.387 | +0.359 [+0.303, +0.413] {+0.335, +0.377} | +0.359 [+0.303, +0.413] (257) |
| J++ top-10, any of 40/48/56 | 257 | 0.078 | 0.093 | -0.016 [-0.047, +0.016] | -0.016 [-0.047, +0.016] (257) |
| A-lens top-10, any of 40/48/56 | 257 | 0.311 | 0.233 | +0.078 [+0.031, +0.122] | +0.078 [+0.031, +0.122] (257) |
| J++ + A-lens top-10, any of 40/48/56 | 257 | 0.202 | 0.152 | +0.051 [+0.016, +0.089] | +0.051 [+0.016, +0.089] (257) |

## Read position: last token of prompt, per layer

| lens | n | needed | associated | P1 needed - assoc. [95%] | P2 same bridge [95%] (n) |
|---|---|---|---|---|---|
| O-lens k=16, L36 | 257 | 0.494 | 0.258 | +0.236 [+0.180, +0.293] {+0.195, +0.276} | +0.236 [+0.180, +0.293] (257) |
| O-lens k=4, L36 | 257 | 0.362 | 0.121 | +0.241 [+0.186, +0.298] {+0.206, +0.276} | +0.241 [+0.186, +0.298] (257) |
| O-lens k=16, L40 | 257 | 0.512 | 0.249 | +0.263 [+0.213, +0.315] {+0.233, +0.304} | +0.263 [+0.213, +0.315] (257) |
| O-lens k=4, L40 | 257 | 0.353 | 0.135 | +0.218 [+0.167, +0.271] {+0.202, +0.230} | +0.218 [+0.167, +0.271] (257) |
| J++ top-10, L40 | 257 | 0.043 | 0.035 | +0.008 [-0.016, +0.027] | +0.008 [-0.016, +0.027] (257) |
| A-lens top-10, L40 | 257 | 0.202 | 0.140 | +0.062 [+0.027, +0.098] | +0.062 [+0.027, +0.098] (257) |
| J++ + A-lens top-10, L40 | 257 | 0.121 | 0.093 | +0.027 [+0.000, +0.054] | +0.027 [+0.000, +0.054] (257) |
| O-lens k=16, L44 | 257 | 0.480 | 0.213 | +0.267 [+0.216, +0.322] {+0.245, +0.284} | +0.268 [+0.217, +0.323] (257) |
| O-lens k=4, L44 | 257 | 0.362 | 0.113 | +0.249 [+0.202, +0.300] {+0.237, +0.265} | +0.249 [+0.202, +0.300] (257) |
| O-lens k=16, L48 | 257 | 0.568 | 0.245 | +0.323 [+0.271, +0.376] {+0.311, +0.331} | +0.323 [+0.271, +0.376] (257) |
| O-lens k=4, L48 | 257 | 0.442 | 0.135 | +0.307 [+0.257, +0.360] {+0.280, +0.331} | +0.307 [+0.257, +0.360] (257) |
| J++ top-10, L48 | 257 | 0.039 | 0.039 | +0.000 [-0.023, +0.027] | +0.000 [-0.023, +0.027] (257) |
| A-lens top-10, L48 | 257 | 0.167 | 0.136 | +0.031 [-0.004, +0.067] | +0.031 [-0.004, +0.067] (257) |
| J++ + A-lens top-10, L48 | 257 | 0.117 | 0.117 | +0.000 [-0.027, +0.027] | +0.000 [-0.027, +0.027] (257) |
| O-lens k=16, L56 | 257 | 0.621 | 0.230 | +0.392 [+0.335, +0.448] {+0.381, +0.401} | +0.392 [+0.335, +0.448] (257) |
| O-lens k=4, L56 | 257 | 0.489 | 0.114 | +0.375 [+0.319, +0.436] {+0.335, +0.397} | +0.375 [+0.319, +0.436] (257) |
| J++ top-10, L56 | 257 | 0.062 | 0.062 | +0.000 [-0.023, +0.027] | +0.000 [-0.023, +0.027] (257) |
| A-lens top-10, L56 | 257 | 0.237 | 0.167 | +0.070 [+0.031, +0.110] | +0.070 [+0.031, +0.110] (257) |
| J++ + A-lens top-10, L56 | 257 | 0.136 | 0.097 | +0.039 [+0.004, +0.074] | +0.039 [+0.004, +0.074] (257) |

## POST HOC control (added after the tables above were read): text-only reader

The plain 27B base model continues the prompt TEXT cut at the read position (no activation, no adapter): 16 samples x <= 128 tokens, temperature 1, template ban, 3 seeds (scripts/o8/o8_textonly.py). No AR ranking: k=1 = expected hit of one random span, k=4 = of 4 random spans, k=16 = any of the 16. Same hit rule, exclusion, P1 and bootstrap. O-lens rows repeated from above (any of 5 layers, AR-ranked).


### end of descriptor

| reader | n | needed | associated | P1 [95%] {seed range} | share of the O-lens gap reproduced |
|---|---|---|---|---|---|
| O-lens L44, unranked (random spans), k=1 | 258 | | | +0.414 [+0.361, +0.465] | |
| O-lens L56, unranked (random spans), k=1 | 258 | | | +0.380 [+0.320, +0.439] | |
| text-only continuation, k=1 | 258 | 0.083 | 0.021 | +0.062 [+0.049, +0.078] {+0.057, +0.072} | 17% of +0.373 |
| O-lens k=1, any of 5 layers | 258 | 0.829 | 0.456 | +0.373 [+0.318, +0.429] | |
| O-lens L44, unranked (random spans), k=4 | 258 | | | +0.428 [+0.375, +0.481] | |
| O-lens L56, unranked (random spans), k=4 | 258 | | | +0.380 [+0.321, +0.438] | |
| text-only continuation, k=4 | 258 | 0.250 | 0.068 | +0.181 [+0.153, +0.212] {+0.166, +0.212} | 68% of +0.266 |
| O-lens k=4, any of 5 layers | 258 | 0.880 | 0.614 | +0.266 [+0.217, +0.313] | |
| O-lens L44, unranked (random spans), k=16 | 258 | | | +0.355 [+0.302, +0.410] | |
| O-lens L56, unranked (random spans), k=16 | 258 | | | +0.318 [+0.265, +0.370] | |
| text-only continuation, k=16 | 258 | 0.576 | 0.187 | +0.389 [+0.340, +0.438] {+0.333, +0.473} | 255% of +0.152 |
| O-lens k=16, any of 5 layers | 258 | 0.912 | 0.760 | +0.152 [+0.114, +0.194] | |

### last token of prompt

| reader | n | needed | associated | P1 [95%] {seed range} | share of the O-lens gap reproduced |
|---|---|---|---|---|---|
| O-lens L44, unranked (random spans), k=1 | 257 | | | +0.174 [+0.133, +0.219] | |
| O-lens L56, unranked (random spans), k=1 | 257 | | | +0.298 [+0.245, +0.352] | |
| text-only continuation, k=1 | 257 | 0.048 | 0.017 | +0.031 [+0.023, +0.041] {+0.027, +0.034} | 8% of +0.372 |
| O-lens k=1, any of 5 layers | 257 | 0.536 | 0.163 | +0.372 [+0.320, +0.428] | |
| O-lens L44, unranked (random spans), k=4 | 257 | | | +0.232 [+0.186, +0.280] | |
| O-lens L56, unranked (random spans), k=4 | 257 | | | +0.376 [+0.323, +0.429] | |
| text-only continuation, k=4 | 257 | 0.162 | 0.062 | +0.100 [+0.080, +0.119] {+0.088, +0.107} | 26% of +0.385 |
| O-lens k=4, any of 5 layers | 257 | 0.682 | 0.297 | +0.385 [+0.328, +0.443] | |
| O-lens L44, unranked (random spans), k=16 | 257 | | | +0.267 [+0.216, +0.322] | |
| O-lens L56, unranked (random spans), k=16 | 257 | | | +0.392 [+0.335, +0.448] | |
| text-only continuation, k=16 | 257 | 0.442 | 0.191 | +0.252 [+0.201, +0.301] {+0.241, +0.272} | 76% of +0.332 |
| O-lens k=16, any of 5 layers | 257 | 0.790 | 0.458 | +0.332 [+0.278, +0.387] | |

Summary (post hoc): the like-for-like comparison is one read with random spans (text-only vs the O-lens "unranked" rows at one layer). Per span, a reader with the text but no activation reproduces about 15% of the O-lens's needed-minus-associated gap at the end of the descriptor (+.06 vs +.41 at L44, +.38 at L56) and about 10% at the last token (+.03 vs +.30 at L56, +.17 at L44). With all 16 spans pooled it reproduces all of the gap at the descriptor (+.39 vs +.36 / +.32) and about two thirds at the last token (+.25 vs +.39 at L56). The difference is in rate: a text continuation names the needed bridge in .08 (descriptor) / .05 (last token) of its spans, against about .8 / .5 for the O-lens's top span. So most of the gap is what the text implies; the activation makes the O-lens state it almost every time. Text-only spans: .hf27/o8/textonly_twohop_hub.jsonl. The benchmark text-only control was not run (about 2.7 GPU-hours, not cheap; stopped to release GPU 0).
