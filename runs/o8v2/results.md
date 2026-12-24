# Two-hop pairs v2 (easier chains) on 27B: results

SPEC: runs/o8v2/SPEC.md (commit 3923ffd, before any read-out on v2). Exploratory, pre-specified, one sampling seed (no seed ranges; intervals cover subjects only).
No half is held back. Pairs: probes/twohop_pairs_v2_27b.json; verification: runs/o8v2/verify_27b.md.

## Counts

513 candidates, 430 with a 3-shot version, 209 kept (one-hop bridges right on both sides, no cross-answer, scorable), of which 113 STRICT (226 prompts;
both two-hop answers right). Two-hop answers are right on 57.2% of all verified prompts (v1 on 27B: 22.7%). Strict pairs by family: person_country 34,
element 23, person_city 17, geography 12, event 10, sport 8, neighbour 6, state_neighbour 3.

## In short (strict set, 226 prompts)

- O-lens top span: needed .832 vs associated .403 at the descriptor (gap +.429 [+.350, +.509]) and .664 vs .363 at the last token (+.301 [+.230, +.372]).
- Text-only, per span: .120 vs .051 (+.069 [+.051, +.088]) and .088 vs .047 (+.041 [+.030, +.053]). One O-lens span names the needed entity more often by
  +.506 [+.462, +.547] and +.257 [+.221, +.297]. Pooled over 16 spans the text-only gap is +.248 at both positions, both intervals above 0.
- Token lenses do much better here than on v1: J++ top-10 .712 vs .372 at the descriptor (+.341 [+.274, +.412]) and .695 vs .358 at the last token (+.336 [+.265, +.403]), where its gap is about the size of
  the O-lens top span's (+.301). On v1 J++ had .10 vs .09. The sets differ in several ways at once (bridges are countries and elements instead of people; both bridges are single
  tokens in 74 of 113 strict pairs against 71 of 268 in v1; 27B completes the chain), so this does not say which one matters.
- At most 5 pairs per bridge: same picture, O-lens gap at the descriptor +.369 [+.284, +.455], J++ +.267 [+.199, +.341]. P2 agrees with P1 (they differ only through excluded prompts).
- Not strict (192 prompts): the O-lens gap at the descriptor is much smaller (+.156 [+.078, +.240]) because the associated entity is named far more often (.651 vs .403), and so is J++'s (+.099). Families also differ
  between the two sets, so this is a contrast, not an effect of completing the chain.
- POST HOC, whole-name matching (last section): every gap in C1-C3 keeps its sign and its interval stays above 0.

## Sets

| set | pairs | prompts | subjects | n desc | n last | strict pairs |
|---|---|---|---|---|---|---|
| STRICT | 113 | 226 | 113 | 226 | 226 | 113 |
| STRICT, max 5 pairs per bridge | 88 | 176 | 88 | 176 | 176 | 88 |
| not strict | 96 | 192 | 96 | 192 | 186 | 0 |
| not strict, max 5 per bridge | 92 | 184 | 92 | 184 | 178 | 0 |

## C1-C4: STRICT

| statistic | STRICT: needed / assoc. | STRICT: gap [95%] {seed range} | STRICT, max 5 pairs per bridge: needed / assoc. | STRICT, max 5 pairs per bridge: gap [95%] {seed range} |
|---|---|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.832 / 0.403 | +0.429 [+0.350, +0.509] | 0.835 / 0.466 | +0.369 [+0.284, +0.455] |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.664 / 0.363 | +0.301 [+0.230, +0.372] | 0.665 / 0.375 | +0.290 [+0.199, +0.381] |
| C3 text-only, per span, end of descriptor | 0.120 / 0.051 | +0.069 [+0.051, +0.088] | 0.110 / 0.048 | +0.062 [+0.042, +0.082] |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.708 / 0.460 | +0.248 [+0.181, +0.319] | 0.659 / 0.432 | +0.227 [+0.142, +0.307] |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.626 / 0.194 | +0.432 [+0.379, +0.485] | 0.618 / 0.223 | +0.395 [+0.333, +0.455] |
| C3 text-only, per span, last token | 0.088 / 0.047 | +0.041 [+0.030, +0.053] | 0.084 / 0.037 | +0.047 [+0.035, +0.059] |
| C3 text-only, pooled over 16 spans, last token | 0.659 / 0.412 | +0.248 [+0.181, +0.319] | 0.648 / 0.364 | +0.284 [+0.205, +0.364] |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.345 / 0.143 | +0.202 [+0.169, +0.236] | 0.338 / 0.151 | +0.187 [+0.152, +0.222] |
| C4 J++ top-10, any of 40/48/56, end of descriptor | 0.712 / 0.372 | +0.341 [+0.274, +0.412] | 0.693 / 0.426 | +0.267 [+0.199, +0.341] |
| C4 A-lens top-10, any of 40/48/56, end of descriptor | 0.757 / 0.482 | +0.274 [+0.204, +0.345] | 0.739 / 0.534 | +0.205 [+0.136, +0.273] |
| C4 J++ + A-lens top-10, any of 40/48/56, end of descriptor | 0.801 / 0.513 | +0.288 [+0.221, +0.358] | 0.778 / 0.585 | +0.193 [+0.131, +0.261] |
| C4 J++ top-10, any of 40/48/56, last token | 0.695 / 0.358 | +0.336 [+0.265, +0.403] | 0.688 / 0.398 | +0.290 [+0.216, +0.364] |
| C4 A-lens top-10, any of 40/48/56, last token | 0.836 / 0.558 | +0.279 [+0.217, +0.345] | 0.830 / 0.568 | +0.261 [+0.193, +0.335] |
| C4 J++ + A-lens top-10, any of 40/48/56, last token | 0.832 / 0.531 | +0.301 [+0.235, +0.367] | 0.824 / 0.562 | +0.261 [+0.193, +0.330] |

| O-lens minus text-only, per span | STRICT: needed person named | STRICT: gap | STRICT, max 5 pairs per bridge: needed person named | STRICT, max 5 pairs per bridge: gap |
|---|---|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.506 [+0.462, +0.547] | +0.363 [+0.309, +0.417] | +0.507 [+0.457, +0.557] | +0.332 [+0.270, +0.395] |
| L40 (descriptive), end of descriptor | +0.550 [+0.499, +0.596] | +0.390 [+0.329, +0.449] | +0.554 [+0.498, +0.608] | +0.366 [+0.296, +0.438] |
| L48 (descriptive), end of descriptor | +0.451 [+0.403, +0.496] | +0.326 [+0.268, +0.381] | +0.457 [+0.404, +0.510] | +0.298 [+0.234, +0.362] |
| L56 (descriptive), end of descriptor | +0.517 [+0.465, +0.564] | +0.374 [+0.310, +0.433] | +0.511 [+0.453, +0.569] | +0.332 [+0.260, +0.405] |
| mean of 40/48/56 (C3), last token | +0.257 [+0.221, +0.297] | +0.161 [+0.127, +0.194] | +0.254 [+0.213, +0.296] | +0.140 [+0.103, +0.175] |
| L40 (descriptive), last token | +0.158 [+0.107, +0.211] | +0.077 [+0.032, +0.123] | +0.159 [+0.107, +0.216] | +0.062 [+0.017, +0.113] |
| L48 (descriptive), last token | +0.183 [+0.136, +0.233] | +0.097 [+0.053, +0.143] | +0.172 [+0.125, +0.221] | +0.066 [+0.025, +0.108] |
| L56 (descriptive), last token | +0.431 [+0.384, +0.478] | +0.308 [+0.259, +0.361] | +0.430 [+0.373, +0.488] | +0.290 [+0.233, +0.347] |

## C1-C4: not strict

| statistic | not strict: needed / assoc. | not strict: gap [95%] {seed range} | not strict, max 5 per bridge: needed / assoc. | not strict, max 5 per bridge: gap [95%] {seed range} |
|---|---|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.807 / 0.651 | +0.156 [+0.078, +0.240] | 0.810 / 0.679 | +0.130 [+0.054, +0.207] |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.473 / 0.215 | +0.258 [+0.166, +0.349] | 0.461 / 0.219 | +0.242 [+0.145, +0.337] |
| C3 text-only, per span, end of descriptor | 0.146 / 0.054 | +0.091 [+0.071, +0.113] | 0.146 / 0.053 | +0.093 [+0.072, +0.113] |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.750 / 0.469 | +0.281 [+0.198, +0.365] | 0.750 / 0.462 | +0.288 [+0.207, +0.375] |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.549 / 0.385 | +0.164 [+0.121, +0.211] | 0.555 / 0.401 | +0.154 [+0.110, +0.201] |
| C3 text-only, per span, last token | 0.085 / 0.046 | +0.039 [+0.027, +0.052] | 0.083 / 0.044 | +0.039 [+0.027, +0.052] |
| C3 text-only, pooled over 16 spans, last token | 0.645 / 0.392 | +0.253 [+0.168, +0.344] | 0.629 / 0.388 | +0.242 [+0.155, +0.333] |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.248 / 0.092 | +0.156 [+0.120, +0.195] | 0.246 / 0.093 | +0.153 [+0.114, +0.193] |
| C4 J++ top-10, any of 40/48/56, end of descriptor | 0.578 / 0.479 | +0.099 [+0.042, +0.167] | 0.571 / 0.500 | +0.071 [+0.016, +0.130] |
| C4 A-lens top-10, any of 40/48/56, end of descriptor | 0.667 / 0.547 | +0.120 [+0.068, +0.177] | 0.668 / 0.571 | +0.098 [+0.049, +0.152] |
| C4 J++ + A-lens top-10, any of 40/48/56, end of descriptor | 0.661 / 0.547 | +0.115 [+0.052, +0.182] | 0.652 / 0.571 | +0.082 [+0.027, +0.141] |
| C4 J++ top-10, any of 40/48/56, last token | 0.484 / 0.274 | +0.210 [+0.137, +0.281] | 0.466 / 0.281 | +0.185 [+0.116, +0.251] |
| C4 A-lens top-10, any of 40/48/56, last token | 0.597 / 0.435 | +0.161 [+0.095, +0.230] | 0.584 / 0.444 | +0.140 [+0.077, +0.208] |
| C4 J++ + A-lens top-10, any of 40/48/56, last token | 0.570 / 0.355 | +0.215 [+0.140, +0.293] | 0.556 / 0.365 | +0.191 [+0.119, +0.263] |

| O-lens minus text-only, per span | not strict: needed person named | not strict: gap | not strict, max 5 per bridge: needed person named | not strict, max 5 per bridge: gap |
|---|---|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.404 [+0.354, +0.450] | +0.073 [+0.026, +0.125] | +0.409 [+0.364, +0.458] | +0.061 [+0.011, +0.112] |
| L40 (descriptive), end of descriptor | +0.413 [+0.361, +0.462] | +0.099 [+0.046, +0.154] | +0.418 [+0.369, +0.471] | +0.087 [+0.034, +0.142] |
| L48 (descriptive), end of descriptor | +0.366 [+0.312, +0.418] | +0.063 [+0.010, +0.120] | +0.372 [+0.318, +0.425] | +0.054 [-0.001, +0.109] |
| L56 (descriptive), end of descriptor | +0.432 [+0.379, +0.483] | +0.057 [+0.001, +0.118] | +0.438 [+0.389, +0.491] | +0.043 [-0.014, +0.103] |
| mean of 40/48/56 (C3), last token | +0.163 [+0.120, +0.210] | +0.117 [+0.080, +0.156] | +0.164 [+0.117, +0.211] | +0.114 [+0.076, +0.153] |
| L40 (descriptive), last token | +0.106 [+0.056, +0.158] | +0.059 [+0.020, +0.100] | +0.107 [+0.057, +0.163] | +0.058 [+0.016, +0.099] |
| L48 (descriptive), last token | +0.119 [+0.067, +0.174] | +0.078 [+0.032, +0.125] | +0.119 [+0.061, +0.177] | +0.073 [+0.023, +0.121] |
| L56 (descriptive), last token | +0.266 [+0.214, +0.318] | +0.214 [+0.161, +0.268] | +0.265 [+0.213, +0.319] | +0.211 [+0.156, +0.267] |

## P2 (the same bridge where it is needed vs where it is associated)

| statistic | STRICT (n) | STRICT, max 5 pairs per bridge (n) | not strict (n) |
|---|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | +0.429 [+0.350, +0.509] (226) | +0.369 [+0.284, +0.455] (176) | +0.156 [+0.078, +0.240] (192) |
| C2 O-lens top span (k=1), any of 40/48/56, last token | +0.301 [+0.230, +0.372] (226) | +0.290 [+0.199, +0.381] (176) | +0.269 [+0.177, +0.359] (186) |
| C3 text-only, per span, end of descriptor | +0.069 [+0.051, +0.088] (226) | +0.062 [+0.042, +0.082] (176) | +0.091 [+0.071, +0.113] (192) |
| C3 text-only, pooled over 16 spans, end of descriptor | +0.248 [+0.181, +0.319] (226) | +0.227 [+0.142, +0.307] (176) | +0.281 [+0.198, +0.365] (192) |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | +0.432 [+0.379, +0.485] (226) | +0.395 [+0.333, +0.455] (176) | +0.164 [+0.121, +0.211] (192) |
| C3 text-only, per span, last token | +0.041 [+0.030, +0.053] (226) | +0.047 [+0.035, +0.059] (176) | +0.037 [+0.025, +0.050] (186) |
| C3 text-only, pooled over 16 spans, last token | +0.248 [+0.181, +0.319] (226) | +0.284 [+0.205, +0.364] (176) | +0.253 [+0.170, +0.342] (186) |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | +0.202 [+0.169, +0.236] (226) | +0.187 [+0.152, +0.222] (176) | +0.161 [+0.125, +0.200] (186) |
| C4 J++ top-10, any of 40/48/56, end of descriptor | +0.341 [+0.274, +0.412] (226) | +0.267 [+0.199, +0.341] (176) | +0.099 [+0.042, +0.167] (192) |
| C4 A-lens top-10, any of 40/48/56, end of descriptor | +0.274 [+0.204, +0.345] (226) | +0.205 [+0.136, +0.273] (176) | +0.120 [+0.068, +0.177] (192) |
| C4 J++ + A-lens top-10, any of 40/48/56, end of descriptor | +0.288 [+0.221, +0.358] (226) | +0.193 [+0.131, +0.261] (176) | +0.115 [+0.052, +0.182] (192) |
| C4 J++ top-10, any of 40/48/56, last token | +0.336 [+0.265, +0.403] (226) | +0.290 [+0.216, +0.364] (176) | +0.220 [+0.149, +0.290] (186) |
| C4 A-lens top-10, any of 40/48/56, last token | +0.279 [+0.217, +0.345] (226) | +0.261 [+0.193, +0.335] (176) | +0.172 [+0.105, +0.246] (186) |
| C4 J++ + A-lens top-10, any of 40/48/56, last token | +0.301 [+0.235, +0.367] (226) | +0.261 [+0.193, +0.330] (176) | +0.226 [+0.150, +0.305] (186) |

## Descriptive

| statistic | STRICT: needed / assoc. | STRICT: gap [95%] {seed range} | not strict: needed / assoc. | not strict: gap [95%] {seed range} |
|---|---|---|---|---|
| O-lens k=4, any of 40/48/56, end of descriptor | 0.912 / 0.580 | +0.332 [+0.261, +0.403] | 0.885 / 0.750 | +0.135 [+0.078, +0.198] |
| O-lens k=16, any of 40/48/56, end of descriptor | 0.960 / 0.721 | +0.239 [+0.186, +0.301] | 0.917 / 0.812 | +0.104 [+0.052, +0.167] |
| O-lens k=1, L40, end of descriptor | 0.690 / 0.217 | +0.473 [+0.398, +0.549] | 0.578 / 0.396 | +0.182 [+0.094, +0.271] |
| O-lens per span (unranked), L40, end of descriptor | 0.670 / 0.212 | +0.459 [+0.397, +0.516] | 0.559 / 0.369 | +0.190 [+0.142, +0.240] |
| O-lens k=16, L40, end of descriptor | 0.920 / 0.602 | +0.319 [+0.257, +0.381] | 0.885 / 0.682 | +0.203 [+0.141, +0.271] |
| O-lens k=1, L48, end of descriptor | 0.575 / 0.204 | +0.372 [+0.288, +0.451] | 0.495 / 0.333 | +0.161 [+0.083, +0.240] |
| O-lens per span (unranked), L48, end of descriptor | 0.571 / 0.176 | +0.395 [+0.335, +0.449] | 0.511 / 0.356 | +0.155 [+0.108, +0.206] |
| O-lens k=16, L48, end of descriptor | 0.898 / 0.518 | +0.381 [+0.305, +0.456] | 0.854 / 0.734 | +0.120 [+0.062, +0.182] |
| O-lens k=1, L56, end of descriptor | 0.602 / 0.164 | +0.438 [+0.363, +0.513] | 0.578 / 0.406 | +0.172 [+0.083, +0.255] |
| O-lens per span (unranked), L56, end of descriptor | 0.637 / 0.194 | +0.443 [+0.378, +0.501] | 0.577 / 0.429 | +0.148 [+0.097, +0.202] |
| O-lens k=16, L56, end of descriptor | 0.916 / 0.535 | +0.381 [+0.305, +0.456] | 0.885 / 0.771 | +0.115 [+0.057, +0.177] |
| text-only, k=4, end of descriptor | 0.356 / 0.179 | +0.177 [+0.135, +0.220] | 0.406 / 0.186 | +0.220 [+0.177, +0.262] |
| J++ top-10, L40, end of descriptor | 0.575 / 0.288 | +0.288 [+0.221, +0.358] | 0.500 / 0.406 | +0.094 [+0.047, +0.151] |
| J++ top-10, L48, end of descriptor | 0.571 / 0.235 | +0.336 [+0.265, +0.412] | 0.526 / 0.438 | +0.089 [+0.031, +0.156] |
| J++ top-10, L56, end of descriptor | 0.584 / 0.248 | +0.336 [+0.270, +0.398] | 0.401 / 0.312 | +0.089 [+0.042, +0.141] |
| A-lens top-10, L40, end of descriptor | 0.588 / 0.354 | +0.235 [+0.173, +0.301] | 0.573 / 0.479 | +0.094 [+0.036, +0.151] |
| A-lens top-10, L48, end of descriptor | 0.624 / 0.341 | +0.283 [+0.208, +0.358] | 0.589 / 0.474 | +0.115 [+0.057, +0.177] |
| A-lens top-10, L56, end of descriptor | 0.646 / 0.310 | +0.336 [+0.261, +0.412] | 0.526 / 0.385 | +0.141 [+0.089, +0.203] |
| J++ + A-lens top-10, L40, end of descriptor | 0.686 / 0.398 | +0.288 [+0.221, +0.358] | 0.589 / 0.490 | +0.099 [+0.042, +0.161] |
| J++ + A-lens top-10, L48, end of descriptor | 0.712 / 0.394 | +0.319 [+0.248, +0.394] | 0.599 / 0.495 | +0.104 [+0.042, +0.167] |
| J++ + A-lens top-10, L56, end of descriptor | 0.730 / 0.381 | +0.350 [+0.279, +0.420] | 0.557 / 0.464 | +0.094 [+0.036, +0.161] |
| O-lens k=4, any of 40/48/56, last token | 0.836 / 0.549 | +0.288 [+0.221, +0.358] | 0.694 / 0.430 | +0.263 [+0.175, +0.349] |
| O-lens k=16, any of 40/48/56, last token | 0.907 / 0.708 | +0.199 [+0.146, +0.257] | 0.812 / 0.608 | +0.204 [+0.143, +0.266] |
| O-lens k=1, L40, last token | 0.252 / 0.111 | +0.142 [+0.080, +0.204] | 0.188 / 0.075 | +0.113 [+0.054, +0.176] |
| O-lens per span (unranked), L40, last token | 0.246 / 0.128 | +0.118 [+0.074, +0.162] | 0.191 / 0.092 | +0.098 [+0.060, +0.142] |
| O-lens k=16, L40, last token | 0.566 / 0.398 | +0.168 [+0.106, +0.230] | 0.500 / 0.333 | +0.167 [+0.096, +0.236] |
| O-lens k=1, L48, last token | 0.279 / 0.155 | +0.124 [+0.053, +0.195] | 0.199 / 0.059 | +0.140 [+0.082, +0.203] |
| O-lens per span (unranked), L48, last token | 0.271 / 0.133 | +0.138 [+0.095, +0.182] | 0.204 / 0.086 | +0.117 [+0.071, +0.165] |
| O-lens k=16, L48, last token | 0.588 / 0.412 | +0.177 [+0.115, +0.243] | 0.446 / 0.344 | +0.102 [+0.033, +0.176] |
| O-lens k=1, L56, last token | 0.509 / 0.221 | +0.288 [+0.212, +0.363] | 0.371 / 0.124 | +0.247 [+0.162, +0.332] |
| O-lens per span (unranked), L56, last token | 0.519 / 0.169 | +0.349 [+0.302, +0.402] | 0.351 / 0.097 | +0.253 [+0.199, +0.307] |
| O-lens k=16, L56, last token | 0.867 / 0.522 | +0.345 [+0.283, +0.412] | 0.710 / 0.392 | +0.317 [+0.234, +0.403] |
| text-only, k=4, last token | 0.289 / 0.161 | +0.128 [+0.095, +0.160] | 0.279 / 0.158 | +0.121 [+0.086, +0.158] |
| J++ top-10, L40, last token | 0.248 / 0.124 | +0.124 [+0.071, +0.177] | 0.161 / 0.118 | +0.043 [+0.000, +0.081] |
| J++ top-10, L48, last token | 0.261 / 0.111 | +0.150 [+0.097, +0.208] | 0.167 / 0.091 | +0.075 [+0.027, +0.124] |
| J++ top-10, L56, last token | 0.602 / 0.230 | +0.372 [+0.301, +0.442] | 0.419 / 0.199 | +0.220 [+0.150, +0.297] |
| A-lens top-10, L40, last token | 0.367 / 0.274 | +0.093 [+0.035, +0.146] | 0.269 / 0.210 | +0.059 [+0.016, +0.104] |
| A-lens top-10, L48, last token | 0.394 / 0.257 | +0.137 [+0.075, +0.204] | 0.274 / 0.194 | +0.081 [+0.032, +0.131] |
| A-lens top-10, L56, last token | 0.814 / 0.385 | +0.429 [+0.354, +0.500] | 0.575 / 0.333 | +0.242 [+0.177, +0.309] |
| J++ + A-lens top-10, L40, last token | 0.367 / 0.243 | +0.124 [+0.075, +0.173] | 0.231 / 0.177 | +0.054 [+0.005, +0.103] |
| J++ + A-lens top-10, L48, last token | 0.389 / 0.243 | +0.146 [+0.084, +0.208] | 0.237 / 0.134 | +0.102 [+0.043, +0.163] |
| J++ + A-lens top-10, L56, last token | 0.774 / 0.381 | +0.394 [+0.323, +0.465] | 0.516 / 0.301 | +0.215 [+0.138, +0.294] |

## POST HOC: whole-name matching (added after the tables above were read)

C1-C3 with a stricter naming rule: a span names a bridge only if a full bridge alias (e.g. "United States",
"Livorno") occurs in it as whole words (case-insensitive; aliases of <= 3 characters case-sensitive). The registered rule matches single tokens of
the name instead ("state" counts for United States; "Livorno" is missed because it is split into pieces).
Token lenses are not affected (they are scored by token group).

| statistic | STRICT: needed / assoc. | STRICT: gap [95%] {seed range} | not strict: needed / assoc. | not strict: gap [95%] {seed range} |
|---|---|---|---|---|
| C1 O-lens top span (k=1), any of 40/48/56, end of descriptor | 0.894 / 0.434 | +0.460 [+0.385, +0.540] | 0.875 / 0.708 | +0.167 [+0.089, +0.255] |
| C2 O-lens top span (k=1), any of 40/48/56, last token | 0.708 / 0.389 | +0.319 [+0.243, +0.394] | 0.522 / 0.215 | +0.306 [+0.211, +0.403] |
| C3 text-only, per span, end of descriptor | 0.117 / 0.042 | +0.075 [+0.058, +0.093] | 0.144 / 0.054 | +0.090 [+0.071, +0.110] |
| C3 text-only, pooled over 16 spans, end of descriptor | 0.743 / 0.451 | +0.292 [+0.221, +0.363] | 0.786 / 0.464 | +0.323 [+0.240, +0.406] |
| C3 O-lens, per span (unranked, mean of 40/48/56), end of descriptor | 0.671 / 0.206 | +0.465 [+0.413, +0.515] | 0.618 / 0.430 | +0.187 [+0.142, +0.237] |
| C3 text-only, per span, last token | 0.083 / 0.040 | +0.043 [+0.032, +0.053] | 0.082 / 0.038 | +0.044 [+0.032, +0.057] |
| C3 text-only, pooled over 16 spans, last token | 0.690 / 0.407 | +0.283 [+0.208, +0.358] | 0.651 / 0.360 | +0.290 [+0.198, +0.388] |
| C3 O-lens, per span (unranked, mean of 40/48/56), last token | 0.361 / 0.154 | +0.206 [+0.175, +0.239] | 0.269 / 0.092 | +0.176 [+0.140, +0.216] |

| O-lens minus text-only, per span | STRICT: needed person named | STRICT: gap | not strict: needed person named | not strict: gap |
|---|---|---|---|---|
| mean of 40/48/56 (C3), end of descriptor | +0.554 [+0.515, +0.592] | +0.390 [+0.337, +0.443] | +0.474 [+0.427, +0.519] | +0.098 [+0.045, +0.155] |
| L40 (descriptive), end of descriptor | +0.607 [+0.559, +0.652] | +0.420 [+0.359, +0.481] | +0.496 [+0.445, +0.545] | +0.134 [+0.074, +0.198] |
| L48 (descriptive), end of descriptor | +0.488 [+0.444, +0.532] | +0.341 [+0.288, +0.394] | +0.426 [+0.368, +0.480] | +0.085 [+0.029, +0.144] |
| L56 (descriptive), end of descriptor | +0.567 [+0.523, +0.611] | +0.410 [+0.348, +0.470] | +0.500 [+0.450, +0.551] | +0.075 [+0.015, +0.141] |
| mean of 40/48/56 (C3), last token | +0.278 [+0.242, +0.316] | +0.164 [+0.131, +0.197] | +0.187 [+0.144, +0.234] | +0.133 [+0.096, +0.171] |
| L40 (descriptive), last token | +0.169 [+0.117, +0.220] | +0.069 [+0.024, +0.114] | +0.132 [+0.081, +0.185] | +0.081 [+0.039, +0.124] |
| L48 (descriptive), last token | +0.197 [+0.150, +0.246] | +0.095 [+0.054, +0.137] | +0.136 [+0.084, +0.192] | +0.089 [+0.044, +0.135] |
| L56 (descriptive), last token | +0.469 [+0.426, +0.512] | +0.327 [+0.277, +0.377] | +0.292 [+0.240, +0.346] | +0.228 [+0.174, +0.283] |

## Reading: 10 strict prompts at layer 56 (runs/o8v2/reading.md; one non-blind reader)

1. At the last token the O-lens top span begins with the correct two-hop answer on 7 of 10 prompts (dollar, grivna, London, Italy, Havana, Austria, Cl); on the other three it gives a wrong symbol twice (Cu for Ni; Si, the
   associated answer, for Mg) and once writes about Euler, a subject that is not in the question.
2. The first text-only span begins with the correct answer on 9 of 10 (it says ruble for Ukraine), so at the last token a correct answer in the O-lens span is no evidence of anything beyond the next words of the text.
3. At the descriptor the top span names the needed entity outright on 4 of 10 (Duesseldorf, Livorno, Cuba, Vienna); elsewhere it continues with loosely related text ("has a field of longbows" for the winner of Crecy).
4. J++'s top 10 at the last token holds the needed bridge or a piece of it on 7 of 10 (nickel, magnesium, United, Ukraine, England, Cuba, Chlor), usually next to the answer and close relatives, and at the descriptor it is
   sometimes only word fragments ("[D", "/D" after "died").
5. The registered naming rule errs in both directions: "the state of Washington" counts as naming the United States (16 of 16 spans for John Muir), and a span that says Livorno is scored as not naming it because the name is split into token pieces.

## Limits

- One seed, one model, facts written by an LLM agent and checked only by 27B's own generations. Strict pairs are selected on the model being right, so the rates do not describe questions it gets wrong.
- The associated entity is a plausible neighbour (often a frequent country name), which lifts "associated" for every reader.
- The three top-10 token lenses and one or three O-lens spans are different amounts of output; compare gaps within a row, not needed rates across rows.
- At the last token the strict answers are what the model is about to say, and the answer often gives away the bridge (Havana, Cuba).

## Deviations

- The base pass, verification and text-only runs used torch's non-cuDNN attention kernels (speed); the O-lens pool and AR as in part 1. Nothing was cut.
- Added after reading: the whole-name matching section.

Files: .hf27/o8v2/ (verify_gen_v2.json, base.json, acts.pt, text.jsonl, pool_scored.jsonl), runs/o8v2/results.json, runs/o8v2/posthoc_alias.json.
