# Two-hop needed vs associated on 27B: half B, read once (with half A beside it)

SPEC: runs/o8/SPEC_halfB.md, committed (cf3b172, one gate number corrected in 3923ffd) before any half-B output. Code: scripts/o8hb/. Half B: 139 pairs,
278 prompts, one pair per subject. n is 278 at the end of the descriptor and 276 at the last token (2 prompts dropped by the next-token rule).
3 seeds x 16 spans per cell for both samplers. Gap = share of prompts naming the needed person minus share naming the associated one; brackets are
95% bootstrap intervals over subjects; braces are the lowest and highest seed. "Person" here also covers the few country, state and company bridges.

## In short

- C1, O-lens top span at the end of the descriptor: half B needed .770, associated .458, gap +.312 [+.258, +.368]; interval above 0. Half A had
  +.389 [+.328, +.447]. The gap is smaller on half B, mostly because the associated person is named more often (.458 vs .402).
- C2, the same at the last token: .502 vs .135, gap +.367 [+.316, +.417]; interval above 0 (half A +.375).
- C3, text only: a single continuation names the needed person in .091 (descriptor) and .049 (last token) of spans, the associated one in .027 and .027; gaps
  +.063 [+.050, +.078] and +.022 [+.013, +.029], both intervals above 0. One O-lens span names the needed person in .603 and .275: O-lens
  minus text-only is +.512 [+.470, +.553] and +.226 [+.187, +.263], both intervals above 0.
- C3, pooled over 16 spans: the text-only gap is +.362 [+.324, +.403] and +.208 [+.164, +.252]. So, as on half A, which person the descriptor points to can
  be recovered from the text alone when 16 continuations are pooled; the O-lens differs in how often a single span says it.
- C4, token lenses: all six half-B intervals are above 0, but the gaps are small (+.022 to +.072) and the needed person is in the top 10
  on .098 to .335 of prompts. J++ is the unstable one: its half-A intervals include 0 at both positions and its half-B intervals lie just above 0
  (lower ends +.007 and +.004). Pooled A + B it is +.017 [+.006, +.030] at the descriptor and +.006 [-.015, +.028] at the last token.

## Sets

| set | pairs | prompts | subjects | n desc | n last | strict pairs |
|---|---|---|---|---|---|---|
| half A | 129 | 258 | 129 | 258 | 257 | 7 |
| half B | 139 | 278 | 139 | 278 | 276 | 14 |
| A+B | 268 | 536 | 268 | 536 | 533 | 21 |

## C1-C4, half A and half B

| statistic | half A: needed / assoc. | half A: gap [95%] {seed range} | half B: needed / assoc. | half B: gap [95%] {seed range} |
|---|---|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.791 / 0.402 | +0.389 [+0.328, +0.447] {+0.368, +0.407} | 0.770 / 0.458 | +0.312 [+0.258, +0.368] {+0.295, +0.338} |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.490 / 0.115 | +0.375 [+0.323, +0.428] {+0.362, +0.397} | 0.502 / 0.135 | +0.367 [+0.316, +0.417] {+0.333, +0.384} |
| C3 text-only, per span, end of descriptor | 0.083 / 0.021 | +0.062 [+0.049, +0.078] {+0.057, +0.072} | 0.091 / 0.027 | +0.063 [+0.050, +0.078] {+0.054, +0.075} |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.576 / 0.187 | +0.389 [+0.340, +0.438] {+0.333, +0.473} | 0.582 / 0.219 | +0.362 [+0.324, +0.403] {+0.320, +0.421} |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.610 / 0.217 | +0.392 [+0.341, +0.444] {+0.389, +0.396} | 0.603 / 0.269 | +0.334 [+0.288, +0.382] {+0.327, +0.338} |
| C3 text-only, per span, last token | 0.048 / 0.017 | +0.031 [+0.023, +0.041] {+0.027, +0.034} | 0.049 / 0.027 | +0.022 [+0.013, +0.029] {+0.019, +0.025} |
| C3 text-only, pooled over 16 spans, last token | 0.442 / 0.191 | +0.252 [+0.201, +0.301] {+0.241, +0.272} | 0.419 / 0.211 | +0.208 [+0.164, +0.252] {+0.185, +0.239} |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.283 / 0.049 | +0.234 [+0.194, +0.275] {+0.228, +0.240} | 0.275 / 0.067 | +0.208 [+0.171, +0.244] {+0.208, +0.208} |
| C4 J++ top-10, any of 40/48/56, end of descriptor | 0.085 / 0.074 | +0.012 [-0.004, +0.027] | 0.122 / 0.101 | +0.022 [+0.007, +0.040] |
| C4 A-lens top-10, any of 40/48/56, end of descriptor | 0.295 / 0.260 | +0.035 [+0.004, +0.070] | 0.335 / 0.263 | +0.072 [+0.029, +0.112] |
| C4 J++ + A-lens top-10, any of 40/48/56, end of descriptor | 0.186 / 0.140 | +0.047 [+0.012, +0.081] | 0.205 / 0.151 | +0.054 [+0.025, +0.086] |
| C4 J++ top-10, any of 40/48/56, last token | 0.078 / 0.093 | -0.016 [-0.047, +0.016] | 0.098 / 0.072 | +0.025 [+0.004, +0.051] |
| C4 A-lens top-10, any of 40/48/56, last token | 0.311 / 0.233 | +0.078 [+0.031, +0.122] | 0.283 / 0.225 | +0.058 [+0.018, +0.098] |
| C4 J++ + A-lens top-10, any of 40/48/56, last token | 0.202 / 0.152 | +0.051 [+0.016, +0.089] | 0.188 / 0.141 | +0.047 [+0.011, +0.083] |

| O-lens minus text-only, per span | half A: needed person named | half A: gap | half B: needed person named | half B: gap |
|---|---|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.527 [+0.486, +0.565] | +0.330 [+0.281, +0.380] | +0.512 [+0.470, +0.553] | +0.270 [+0.226, +0.317] |
| L40 (descriptive), end of descriptor | +0.524 [+0.479, +0.567] | +0.346 [+0.292, +0.397] | +0.528 [+0.483, +0.571] | +0.308 [+0.256, +0.359] |
| L48 (descriptive), end of descriptor | +0.506 [+0.461, +0.548] | +0.326 [+0.273, +0.378] | +0.493 [+0.445, +0.539] | +0.269 [+0.219, +0.318] |
| L56 (descriptive), end of descriptor | +0.550 [+0.504, +0.594] | +0.318 [+0.260, +0.375] | +0.516 [+0.470, +0.559] | +0.234 [+0.185, +0.288] |
| mean of 40/48/56 (C3), last token | +0.234 [+0.192, +0.278] | +0.202 [+0.164, +0.243] | +0.226 [+0.187, +0.263] | +0.186 [+0.151, +0.222] |
| L40 (descriptive), last token | +0.164 [+0.123, +0.209] | +0.130 [+0.092, +0.173] | +0.187 [+0.146, +0.227] | +0.141 [+0.103, +0.179] |
| L48 (descriptive), last token | +0.245 [+0.197, +0.294] | +0.209 [+0.166, +0.252] | +0.243 [+0.199, +0.286] | +0.201 [+0.161, +0.242] |
| L56 (descriptive), last token | +0.294 [+0.240, +0.349] | +0.267 [+0.214, +0.320] | +0.248 [+0.204, +0.289] | +0.217 [+0.171, +0.260] |

## C1-C4, pooled A + B

| statistic | A+B: needed / assoc. | A+B: gap [95%] {seed range} |
|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.780 / 0.431 | +0.349 [+0.310, +0.389] {+0.341, +0.353} |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.497 / 0.126 | +0.371 [+0.335, +0.409] {+0.347, +0.390} |
| C3 text-only, per span, end of descriptor | 0.087 / 0.024 | +0.063 [+0.053, +0.074] {+0.056, +0.073} |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.579 / 0.204 | +0.375 [+0.343, +0.408] {+0.326, +0.446} |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.606 / 0.244 | +0.362 [+0.328, +0.397] {+0.360, +0.363} |
| C3 text-only, per span, last token | 0.049 / 0.022 | +0.026 [+0.020, +0.032] {+0.023, +0.029} |
| C3 text-only, pooled over 16 spans, last token | 0.430 / 0.201 | +0.229 [+0.196, +0.264] {+0.212, +0.255} |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.279 / 0.058 | +0.220 [+0.193, +0.249] {+0.218, +0.223} |
| C4 J++ top-10, any of 40/48/56, end of descriptor | 0.104 / 0.088 | +0.017 [+0.006, +0.030] |
| C4 A-lens top-10, any of 40/48/56, end of descriptor | 0.315 / 0.261 | +0.054 [+0.028, +0.082] |
| C4 J++ + A-lens top-10, any of 40/48/56, end of descriptor | 0.196 / 0.146 | +0.050 [+0.030, +0.075] |
| C4 J++ top-10, any of 40/48/56, last token | 0.088 / 0.083 | +0.006 [-0.015, +0.028] |
| C4 A-lens top-10, any of 40/48/56, last token | 0.296 / 0.229 | +0.068 [+0.037, +0.098] |
| C4 J++ + A-lens top-10, any of 40/48/56, last token | 0.195 / 0.146 | +0.049 [+0.025, +0.073] |

| O-lens minus text-only, per span | A+B: needed person named | A+B: gap |
|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.519 [+0.490, +0.548] | +0.299 [+0.265, +0.334] |
| L40 (descriptive), end of descriptor | +0.526 [+0.494, +0.557] | +0.327 [+0.292, +0.363] |
| L48 (descriptive), end of descriptor | +0.499 [+0.467, +0.533] | +0.296 [+0.259, +0.335] |
| L56 (descriptive), end of descriptor | +0.532 [+0.499, +0.566] | +0.274 [+0.236, +0.316] |
| mean of 40/48/56 (C3), last token | +0.230 [+0.200, +0.261] | +0.194 [+0.167, +0.223] |
| L40 (descriptive), last token | +0.176 [+0.145, +0.207] | +0.136 [+0.108, +0.165] |
| L48 (descriptive), last token | +0.244 [+0.210, +0.278] | +0.205 [+0.175, +0.238] |
| L56 (descriptive), last token | +0.270 [+0.235, +0.307] | +0.241 [+0.207, +0.278] |

## Descriptive (not confirmatory)

| statistic | half A: needed / assoc. | half A: gap [95%] {seed range} | half B: needed / assoc. | half B: gap [95%] {seed range} |
|---|---|---|---|---|
| O-lens k=4, any of 40/48/56, end of descriptor | 0.868 / 0.550 | +0.318 [+0.264, +0.370] {+0.310, +0.329} | 0.854 / 0.607 | +0.247 [+0.195, +0.295] {+0.219, +0.263} |
| O-lens k=16, any of 40/48/56, end of descriptor | 0.906 / 0.712 | +0.194 [+0.152, +0.236] {+0.186, +0.205} | 0.896 / 0.757 | +0.139 [+0.102, +0.177] {+0.133, +0.147} |
| O-lens k=1, L40, end of descriptor | 0.628 / 0.207 | +0.421 [+0.362, +0.479] {+0.395, +0.453} | 0.621 / 0.264 | +0.357 [+0.299, +0.416] {+0.327, +0.406} |
| O-lens per span (unranked), L40, end of descriptor | 0.607 / 0.199 | +0.409 [+0.353, +0.462] {+0.406, +0.411} | 0.619 / 0.247 | +0.372 [+0.321, +0.423] {+0.364, +0.377} |
| O-lens k=16, L40, end of descriptor | 0.854 / 0.492 | +0.362 [+0.306, +0.419] {+0.360, +0.364} | 0.847 / 0.571 | +0.276 [+0.224, +0.327] {+0.259, +0.306} |
| O-lens k=1, L48, end of descriptor | 0.610 / 0.204 | +0.406 [+0.344, +0.470] {+0.388, +0.422} | 0.588 / 0.251 | +0.337 [+0.279, +0.397] {+0.313, +0.381} |
| O-lens per span (unranked), L48, end of descriptor | 0.589 / 0.201 | +0.388 [+0.333, +0.443] {+0.382, +0.399} | 0.584 / 0.252 | +0.332 [+0.282, +0.381] {+0.319, +0.342} |
| O-lens k=16, L48, end of descriptor | 0.844 / 0.522 | +0.322 [+0.267, +0.377] {+0.298, +0.341} | 0.842 / 0.622 | +0.219 [+0.170, +0.271] {+0.201, +0.230} |
| O-lens k=1, L56, end of descriptor | 0.628 / 0.248 | +0.380 [+0.314, +0.444] {+0.360, +0.399} | 0.608 / 0.314 | +0.294 [+0.235, +0.354] {+0.273, +0.320} |
| O-lens per span (unranked), L56, end of descriptor | 0.633 / 0.253 | +0.380 [+0.320, +0.439] {+0.374, +0.383} | 0.606 / 0.309 | +0.298 [+0.247, +0.351] {+0.297, +0.299} |
| O-lens k=16, L56, end of descriptor | 0.851 / 0.534 | +0.318 [+0.265, +0.370] {+0.314, +0.326} | 0.843 / 0.616 | +0.227 [+0.176, +0.278] {+0.216, +0.241} |
| text-only, k=4, end of descriptor | 0.250 / 0.068 | +0.181 [+0.153, +0.212] {+0.166, +0.212} | 0.257 / 0.082 | +0.175 [+0.150, +0.201] {+0.157, +0.204} |
| J++ top-10, L40, end of descriptor | 0.062 / 0.047 | +0.016 [+0.004, +0.031] | 0.094 / 0.090 | +0.004 [+0.000, +0.011] |
| J++ top-10, L48, end of descriptor | 0.066 / 0.050 | +0.016 [+0.004, +0.031] | 0.090 / 0.083 | +0.007 [+0.000, +0.018] |
| J++ top-10, L56, end of descriptor | 0.078 / 0.066 | +0.012 [-0.004, +0.027] | 0.104 / 0.090 | +0.014 [-0.004, +0.032] |
| A-lens top-10, L40, end of descriptor | 0.202 / 0.155 | +0.047 [+0.016, +0.081] | 0.212 / 0.180 | +0.032 [+0.000, +0.068] |
| A-lens top-10, L48, end of descriptor | 0.178 / 0.159 | +0.019 [-0.012, +0.050] | 0.194 / 0.155 | +0.040 [+0.014, +0.068] |
| A-lens top-10, L56, end of descriptor | 0.260 / 0.209 | +0.050 [+0.019, +0.085] | 0.284 / 0.223 | +0.061 [+0.022, +0.101] |
| J++ + A-lens top-10, L40, end of descriptor | 0.105 / 0.089 | +0.016 [-0.008, +0.039] | 0.140 / 0.115 | +0.025 [+0.007, +0.050] |
| J++ + A-lens top-10, L48, end of descriptor | 0.105 / 0.078 | +0.027 [+0.004, +0.054] | 0.129 / 0.104 | +0.025 [+0.007, +0.047] |
| J++ + A-lens top-10, L56, end of descriptor | 0.178 / 0.120 | +0.058 [+0.027, +0.093] | 0.183 / 0.129 | +0.054 [+0.025, +0.083] |
| O-lens k=4, any of 40/48/56, last token | 0.611 / 0.252 | +0.359 [+0.307, +0.415] {+0.331, +0.377} | 0.635 / 0.262 | +0.373 [+0.318, +0.426] {+0.362, +0.391} |
| O-lens k=16, any of 40/48/56, last token | 0.746 / 0.387 | +0.359 [+0.303, +0.413] {+0.335, +0.377} | 0.769 / 0.435 | +0.335 [+0.281, +0.385] {+0.330, +0.341} |
| O-lens k=1, L40, last token | 0.237 / 0.054 | +0.183 [+0.137, +0.230] {+0.167, +0.202} | 0.281 / 0.068 | +0.214 [+0.166, +0.258] {+0.199, +0.228} |
| O-lens per span (unranked), L40, last token | 0.213 / 0.051 | +0.162 [+0.124, +0.204] {+0.155, +0.172} | 0.236 / 0.073 | +0.163 [+0.124, +0.203] {+0.160, +0.167} |
| O-lens k=16, L40, last token | 0.512 / 0.249 | +0.263 [+0.213, +0.315] {+0.233, +0.304} | 0.523 / 0.264 | +0.258 [+0.210, +0.308] {+0.228, +0.286} |
| O-lens k=1, L48, last token | 0.304 / 0.052 | +0.252 [+0.204, +0.300] {+0.233, +0.288} | 0.306 / 0.063 | +0.243 [+0.191, +0.291] {+0.225, +0.254} |
| O-lens per span (unranked), L48, last token | 0.294 / 0.053 | +0.241 [+0.197, +0.284] {+0.240, +0.242} | 0.292 / 0.070 | +0.223 [+0.180, +0.264] {+0.222, +0.225} |
| O-lens k=16, L48, last token | 0.568 / 0.245 | +0.323 [+0.271, +0.376] {+0.311, +0.331} | 0.597 / 0.263 | +0.333 [+0.282, +0.381] {+0.312, +0.348} |
| O-lens k=1, L56, last token | 0.367 / 0.043 | +0.324 [+0.265, +0.385] {+0.323, +0.327} | 0.322 / 0.051 | +0.272 [+0.218, +0.322] {+0.250, +0.293} |
| O-lens per span (unranked), L56, last token | 0.342 / 0.044 | +0.298 [+0.245, +0.352] {+0.289, +0.305} | 0.297 / 0.058 | +0.238 [+0.194, +0.282] {+0.233, +0.241} |
| O-lens k=16, L56, last token | 0.621 / 0.230 | +0.392 [+0.335, +0.448] {+0.381, +0.401} | 0.605 / 0.238 | +0.367 [+0.312, +0.422] {+0.351, +0.377} |
| text-only, k=4, last token | 0.162 / 0.062 | +0.100 [+0.080, +0.119] {+0.088, +0.107} | 0.162 / 0.080 | +0.081 [+0.063, +0.099] {+0.074, +0.093} |
| J++ top-10, L40, last token | 0.043 / 0.035 | +0.008 [-0.016, +0.027] | 0.062 / 0.047 | +0.014 [-0.004, +0.036] |
| J++ top-10, L48, last token | 0.039 / 0.039 | +0.000 [-0.023, +0.027] | 0.047 / 0.033 | +0.014 [-0.004, +0.040] |
| J++ top-10, L56, last token | 0.062 / 0.062 | +0.000 [-0.023, +0.027] | 0.072 / 0.054 | +0.018 [+0.000, +0.040] |
| A-lens top-10, L40, last token | 0.202 / 0.140 | +0.062 [+0.027, +0.098] | 0.196 / 0.170 | +0.025 [-0.007, +0.058] |
| A-lens top-10, L48, last token | 0.167 / 0.136 | +0.031 [-0.004, +0.067] | 0.170 / 0.141 | +0.029 [-0.004, +0.065] |
| A-lens top-10, L56, last token | 0.237 / 0.167 | +0.070 [+0.031, +0.110] | 0.196 / 0.138 | +0.058 [+0.018, +0.098] |
| J++ + A-lens top-10, L40, last token | 0.121 / 0.093 | +0.027 [+0.000, +0.054] | 0.105 / 0.105 | +0.000 [-0.025, +0.025] |
| J++ + A-lens top-10, L48, last token | 0.117 / 0.117 | +0.000 [-0.027, +0.027] | 0.127 / 0.091 | +0.036 [+0.007, +0.069] |
| J++ + A-lens top-10, L56, last token | 0.136 / 0.097 | +0.039 [+0.004, +0.074] | 0.123 / 0.083 | +0.040 [+0.007, +0.073] |

## Strict pairs, A + B together (descriptive; half A alone had too few)

| set | pairs | prompts | subjects | n desc | n last | strict pairs |
|---|---|---|---|---|---|---|
| strict A+B | 21 | 42 | 21 | 42 | 41 | 21 |

| statistic | strict A+B: needed / assoc. | strict A+B: gap [95%] {seed range} |
|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.833 / 0.524 | +0.310 [+0.198, +0.437] {+0.238, +0.357} |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.805 / 0.350 | +0.455 [+0.317, +0.595] {+0.415, +0.537} |
| C3 text-only, per span, end of descriptor | 0.139 / 0.067 | +0.072 [+0.049, +0.096] {+0.060, +0.082} |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.690 / 0.333 | +0.357 [+0.238, +0.476] {+0.310, +0.405} |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.678 / 0.260 | +0.418 [+0.324, +0.518] {+0.415, +0.422} |
| C3 text-only, per span, last token | 0.110 / 0.068 | +0.042 [-0.017, +0.082] {+0.040, +0.044} |
| C3 text-only, pooled over 16 spans, last token | 0.659 / 0.325 | +0.333 [+0.208, +0.452] {+0.268, +0.463} |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.613 / 0.164 | +0.449 [+0.342, +0.549] {+0.442, +0.454} |
| C4 J++ top-10, any of 40/48/56, end of descriptor | 0.524 / 0.476 | +0.048 [+0.000, +0.119] |
| C4 A-lens top-10, any of 40/48/56, end of descriptor | 0.643 / 0.571 | +0.071 [+0.000, +0.143] |
| C4 J++ + A-lens top-10, any of 40/48/56, end of descriptor | 0.595 / 0.548 | +0.048 [-0.048, +0.143] |
| C4 J++ top-10, any of 40/48/56, last token | 0.561 / 0.390 | +0.171 [+0.025, +0.333] |
| C4 A-lens top-10, any of 40/48/56, last token | 0.707 / 0.537 | +0.171 [+0.026, +0.310] |
| C4 J++ + A-lens top-10, any of 40/48/56, last token | 0.634 / 0.561 | +0.073 [-0.050, +0.190] |

| O-lens minus text-only, per span | strict A+B: needed person named | strict A+B: gap |
|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.539 [+0.438, +0.640] | +0.346 [+0.258, +0.442] |
| mean of 40/48/56 (C3), last token | +0.504 [+0.394, +0.605] | +0.407 [+0.320, +0.492] |

## Limits

- 27B completes both chains on only 21 of the 268 pairs, so this set mainly tests which entity a descriptor refers to, not a computed second hop.
- The text-only reader is a sampler of continuations, not the best possible text-only guesser; a model asked directly "who is this?" might name the person far more often (not measured here).
- C1/C2 take the best of 16 spans by AR score at each of three layers, a selection the text-only reader does not get. The like-for-like comparison is the per-span one in C3.
- Half A was read on other GPUs (H100) and with batch 1. On this pod the half-A base pass gives slightly different token-lens ranks (top-10 membership
  equal in 9,262 of 9,288); this alone moved the half-A J++ descriptor gap from +.012 [-.004, +.027] to +.016 [+.004, +.031]. The half-A columns here are the stored December numbers.
- The seed ranges cover sampling only; the intervals cover subjects only. Pairs come from the same generator and families as half A, so this confirms the result on new
  subjects, not on a new kind of prompt.

- The registered naming rule matches single tokens of a name ("Steven", "Michael"), so it can miss a full surname that is split into pieces and can count a shared common word. The post hoc section at the end
  repeats C1-C3 with whole-name matching: all half-B gaps stay above 0 (C1 +.357 [+.302, +.415], C2 +.425 [+.373, +.479]).

## Deviations from the SPEC

- The text-only runs (gate and half B) used torch's non-cuDNN attention kernels, because cuDNN recompiled for every prompt length. Text-only gate on the first 20 half-A pairs
  (80 cells, 3 seeds): needed / associated per span .103 / .015 at the descriptor (stored .110 / .009) and .047 / .007 at the last token (stored .058 / .009).
- Nothing else. The O-lens pool ran exactly as specified (24 activations per call, 3 seeds, 5,004 cells, 80,064 spans, none empty, no template tokens).

Files: .hf27/o8hb/halfB/{base.json, acts.pt, pool_scored.jsonl, text.jsonl} (hub volume), numbers in runs/o8/step0_twohop_halfB.json.

## POST HOC: whole-name matching (added after the tables above were read)

C1-C3 with a stricter naming rule: a span names a bridge only if a full bridge alias (e.g. "United States",
"Livorno") occurs in it as whole words (case-insensitive; aliases of <= 3 characters case-sensitive). The registered rule matches single tokens of
the name instead ("state" counts for United States; "Livorno" is missed because it is split into pieces).
Token lenses are not affected (they are scored by token group).

| statistic | half A: needed / assoc. | half A: gap [95%] {seed range} | half B: needed / assoc. | half B: gap [95%] {seed range} |
|---|---|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.866 / 0.424 | +0.442 [+0.377, +0.503] {+0.419, +0.453} | 0.853 / 0.495 | +0.357 [+0.302, +0.415] {+0.338, +0.381} |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.516 / 0.092 | +0.424 [+0.370, +0.481] {+0.412, +0.432} | 0.537 / 0.112 | +0.425 [+0.373, +0.479] {+0.388, +0.449} |
| C3 text-only, per span, end of descriptor | 0.082 / 0.013 | +0.069 [+0.056, +0.085] {+0.065, +0.074} | 0.076 / 0.013 | +0.063 [+0.052, +0.076] {+0.055, +0.073} |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.571 / 0.136 | +0.435 [+0.388, +0.484] {+0.388, +0.500} | 0.589 / 0.144 | +0.445 [+0.404, +0.486] {+0.417, +0.486} |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.671 / 0.235 | +0.436 [+0.381, +0.486] {+0.431, +0.439} | 0.656 / 0.284 | +0.372 [+0.324, +0.420] {+0.365, +0.378} |
| C3 text-only, per span, last token | 0.043 / 0.010 | +0.033 [+0.027, +0.042] {+0.030, +0.035} | 0.039 / 0.010 | +0.028 [+0.024, +0.033] {+0.027, +0.031} |
| C3 text-only, pooled over 16 spans, last token | 0.432 / 0.118 | +0.314 [+0.270, +0.358] {+0.311, +0.315} | 0.397 / 0.129 | +0.268 [+0.225, +0.311] {+0.246, +0.308} |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.301 / 0.041 | +0.261 [+0.220, +0.302] {+0.254, +0.267} | 0.295 / 0.059 | +0.236 [+0.198, +0.275] {+0.235, +0.237} |

| O-lens minus text-only, per span | half A: needed person named | half A: gap | half B: needed person named | half B: gap |
|---|---|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.589 [+0.552, +0.624] | +0.366 [+0.314, +0.415] | +0.580 [+0.543, +0.616] | +0.309 [+0.261, +0.358] |
| L40 (descriptive), end of descriptor | +0.588 [+0.544, +0.630] | +0.386 [+0.332, +0.439] | +0.598 [+0.555, +0.639] | +0.353 [+0.299, +0.407] |
| L48 (descriptive), end of descriptor | +0.572 [+0.529, +0.612] | +0.362 [+0.306, +0.414] | +0.557 [+0.513, +0.601] | +0.305 [+0.253, +0.354] |
| L56 (descriptive), end of descriptor | +0.608 [+0.562, +0.651] | +0.351 [+0.290, +0.409] | +0.583 [+0.541, +0.623] | +0.268 [+0.215, +0.325] |
| mean of 40/48/56 (C3), last token | +0.258 [+0.216, +0.302] | +0.227 [+0.187, +0.268] | +0.256 [+0.214, +0.297] | +0.208 [+0.171, +0.246] |
| L40 (descriptive), last token | +0.181 [+0.137, +0.229] | +0.145 [+0.105, +0.190] | +0.211 [+0.166, +0.255] | +0.155 [+0.116, +0.197] |
| L48 (descriptive), last token | +0.267 [+0.218, +0.317] | +0.232 [+0.188, +0.276] | +0.264 [+0.217, +0.311] | +0.212 [+0.170, +0.256] |
| L56 (descriptive), last token | +0.327 [+0.270, +0.382] | +0.305 [+0.250, +0.359] | +0.295 [+0.244, +0.342] | +0.255 [+0.206, +0.306] |
