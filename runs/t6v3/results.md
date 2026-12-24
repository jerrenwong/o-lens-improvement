# Task 6, set v3: results

Read once on 2026-12-24 under `SPEC.md` (commit 1ad1945, made before the read-out). Qwen3.5-9B. All tables: `tables.md`; numbers: `results.json`; examples: `examples.md`.

## Result

- **The v2 pattern is confirmed at the last token.** On chains the model completes, all four lenses show the needed bridge more often than the associated one (K1 and K2), for completed prompts and strict pairs, with subjects or with bridges as bootstrap clusters.
- **It is nearly all layer 28**, with a smaller part at layer 24.
- **`jpp+A` shows it most** (0.545 vs 0.194). `jlens` shows it least on this set (0.131 vs 0.077), and mainly on chemical symbols.
- **Where the model does not complete the chain, the gap is much smaller** (`jpp` +0.044 against +0.284).
- **The descriptor position (K3) does not give robust support.** Both bridges are shown there about equally often. The gaps are small, and every interval over needed bridges includes 0.
- **The first letter alone does not explain it** (post hoc 2): an unrelated bridge of the same type and with the same initial is hit on 2-6% of the prompts, against 38-51% for the needed one (`jpp`, `A`, `jpp+A`). For `jlens` on letter prompts both rates are tiny.
- So the lens separates the two bridges only once the prompt asks for the second hop. This is evidence that the needed bridge is readable while the model answers. It is not proof that the model uses it.

## Counts

| | v2 (exploratory) | v3 (confirmation) |
|---|---|---|
| kept pairs | 98 | 680 of 1,362 candidates |
| completed prompts (primary unit) | 45 | 1,111 |
| strict pairs (co-primary) | 13 | 475 |
| not completed prompts | 151 | 249 |

1,008 of the 1,111 completed prompts ask for a first letter ("has a name that starts with the letter"), 103 ask for a fact (88 of them chemical symbols). v3 is much larger, but it mostly tests a new and easier kind of second hop.

## K1-K3

Share of prompts with the needed / the associated bridge in the top 10, and the difference. First interval: clusters are subjects. Second: clusters are needed bridges.

**Completed prompts (n 1,111; K3 1,110)**

| | lens | needed / associated | difference [subjects] | [needed bridges] |
|---|---|---|---|---|
| K1 last token, any layer | jpp | 0.411 / 0.128 | +0.284 [+0.256, +0.310] | [+0.214, +0.357] |
| | A | 0.457 / 0.224 | +0.233 [+0.209, +0.258] | [+0.144, +0.313] |
| | jpp+A | 0.545 / 0.194 | +0.351 [+0.321, +0.382] | [+0.274, +0.424] |
| | jlens | 0.131 / 0.077 | +0.053 [+0.040, +0.067] | [+0.034, +0.073] |
| K2 last token, layer 28 | jpp | 0.410 / 0.121 | +0.290 [+0.263, +0.317] | [+0.220, +0.363] |
| | A | 0.422 / 0.171 | +0.251 [+0.226, +0.277] | [+0.175, +0.326] |
| | jpp+A | 0.545 / 0.183 | +0.362 [+0.332, +0.392] | [+0.287, +0.433] |
| | jlens | 0.121 / 0.055 | +0.066 [+0.051, +0.082] | [+0.042, +0.092] |
| K3 descriptor, any layer | jpp | 0.799 / 0.754 | +0.045 [+0.028, +0.061] | [-0.044, +0.129] |
| | A | 0.796 / 0.723 | +0.074 [+0.056, +0.092] | [-0.012, +0.154] |
| | jpp+A | 0.823 / 0.775 | +0.049 [+0.033, +0.065] | [-0.035, +0.123] |
| | jlens | 0.695 / 0.652 | +0.042 [+0.023, +0.062] | [-0.053, +0.129] |

**Strict pairs (475 pairs, 950 prompts)**

| | jpp | A | jpp+A | jlens |
|---|---|---|---|---|
| K1 | +0.278 [+0.251, +0.307] | +0.228 [+0.201, +0.255] | +0.339 [+0.305, +0.371] | +0.044 [+0.031, +0.059] |
| K2 | +0.286 [+0.260, +0.316] | +0.248 [+0.220, +0.275] | +0.351 [+0.318, +0.382] | +0.063 [+0.046, +0.080] |
| K3 | +0.005 [-0.005, +0.017] | +0.035 [+0.022, +0.048] | +0.018 [+0.007, +0.029] | +0.012 [-0.003, +0.026] |

- Over needed bridges, K1 and K2 on strict pairs stay above 0 for all lenses; K3 includes 0 for all lenses.
- **Same bridge, needed vs on the other prompt of its pair** (completed prompts): K1 +0.285 / +0.238 / +0.353 / +0.056 for `jpp` / `A` / `jpp+A` / `jlens`, so K1 is not caused by one kind of name being shown more. K3 shrinks to +0.005 / +0.043 / +0.020 / +0.023.

## Completed against not completed (K1)

| lens | completed (n 1,111) | not completed (n 249) | same families, post hoc: completed minus not completed |
|---|---|---|---|
| jpp | +0.284 [+0.256, +0.310] | +0.044 [+0.012, +0.079] | +0.189 [+0.135, +0.246] |
| A | +0.233 [+0.209, +0.258] | +0.072 [+0.037, +0.108] | +0.143 [+0.087, +0.199] |
| jpp+A | +0.351 [+0.321, +0.382] | +0.120 [+0.072, +0.168] | +0.220 [+0.136, +0.304] |
| jlens | +0.053 [+0.040, +0.067] | +0.020 [+0.004, +0.038] | +0.035 [+0.017, +0.056] |

The last column was added after the read-out: 11 families with at least 5 prompts of each kind, weighted by their not completed prompts (n 203).

## Is it a step toward the answer, or a neighbour of it?

K3 was meant to answer this and does not. Three other rows speak against the plain "neighbour" reading, all at the last token on completed prompts:

| lens | needed | shortcut prompt | shortcut, same answer (n 59) | unrelated bridge of the same type (post hoc, n 510) | bridge named in the prompt |
|---|---|---|---|---|---|
| jpp | 0.411 | 0.001 | 0.000 | 0.012 | 0.574 |
| A | 0.457 | 0.080 | 0.017 | 0.031 | 0.754 |
| jpp+A | 0.545 | 0.048 | 0.017 | 0.033 | 0.805 |
| jlens | 0.131 | 0.012 | 0.000 | 0.008 | 0.185 |

- **Shortcut:** the same second relation asked about an unrelated bridge. Our bridge almost never appears, also when the answer is the same letter. So "words that start with the answer" do not explain the needed rate.
- **Same type:** another country when the prompt says "the country that ...". Also rare, so naming the type is not enough; the word must also fit the subject. (On these 510 prompts the needed rates are 0.378 / 0.388 / 0.520 / 0.061.)
- **Still open:** the subject and the type word together may bring the bridge up without the model using it for the answer. Only an intervention can settle that.

## Post hoc 2: first-letter control

Asked for after the results above were known. The worry: 1,008 of the 1,111 completed prompts are answered with the first letter of the needed bridge, and the associated bridge always starts with another letter.
A lens that shows words beginning with the letter the model is about to write would then give the K1 gap without reading the bridge.

**What it shows**

- **(a) K1 on letter prompts is not explained by the first letter.** An unrelated bridge of the same type with the same initial is hit on 2-6% of the prompts, the needed bridge on 38-51% (`jpp`, `A`, `jpp+A`).
  `jlens` is the exception in size: 3.6% against 1.5%, so up to about 40% of its already very small rate on letter prompts could be a letter effect.
- **(b) No completed letter prompt has an associated bridge with the needed bridge's initial**, because the candidate generator dropped pairs with equal answers. The split cannot be made.
- **(c) On the fact chains K1 and K2 stay above 0 and K3 does not**, but this is not a letter-free test: 88 of the 103 are chemical symbols, and 73 of those 88 start with the bridge's own first letter. Without symbols only 15 prompts remain, below the minimum of 20, so there is no table for them.
- **Not excluded:** a word may need to fit both the subject and the letter to be shown. Same-initial decoys are unrelated to the subject, so (a) rules out the letter alone, not letter and subject together.

**How.** For each completed letter prompt: bridges of other pairs of the same family and the same descriptor type (for example, other home cities), no token shared with either bridge of the pair, one entry per name, sorted by pair id,
the first 3 with the needed bridge's initial and the first 3 with another initial. The rate is the mean over a prompt's decoys. 668 of the 1,008 prompts (456 subjects) have at least one same-initial decoy (287 have one, 188 two, 193 three); 340 have none.
The prompts were read again on the GPU at the last token; needed and associated ranks are identical to the stored ones. Script: `scripts/t6v3/posthoc2_letter.py`; numbers: `posthoc2.json`.

### (a) Same-initial decoys

**Completed letter prompts with at least one same-initial decoy (n 668)**

| | lens | needed | associated | same-initial decoy | other-initial decoy | needed minus same-initial [subjects] | [needed bridges] | same-initial minus other-initial |
|---|---|---|---|---|---|---|---|---|
| any layer | jpp | 0.391 | 0.069 | 0.019 | 0.013 | +0.371 [+0.335, +0.412] | [+0.280, +0.461] | +0.006 [-0.004, +0.017] |
| any layer | A | 0.383 | 0.174 | 0.056 | 0.041 | +0.327 [+0.285, +0.368] | [+0.229, +0.426] | +0.015 [-0.002, +0.032] |
| any layer | jpp+A | 0.507 | 0.129 | 0.048 | 0.034 | +0.460 [+0.419, +0.501] | [+0.367, +0.545] | +0.014 [-0.004, +0.030] |
| any layer | jlens | 0.036 | 0.004 | 0.015 | 0.001 | +0.021 [+0.009, +0.035] | [+0.009, +0.035] | +0.014 [+0.005, +0.023] |
| layer 28 | jpp | 0.391 | 0.069 | 0.019 | 0.013 | +0.371 [+0.335, +0.412] | [+0.280, +0.461] | +0.006 [-0.004, +0.017] |
| layer 28 | A | 0.364 | 0.117 | 0.051 | 0.012 | +0.313 [+0.271, +0.354] | [+0.215, +0.412] | +0.039 [+0.023, +0.055] |
| layer 28 | jpp+A | 0.507 | 0.129 | 0.048 | 0.034 | +0.460 [+0.419, +0.501] | [+0.367, +0.545] | +0.014 [-0.004, +0.030] |
| layer 28 | jlens | 0.031 | 0.003 | 0.015 | 0.001 | +0.016 [+0.006, +0.030] | [+0.006, +0.029] | +0.014 [+0.005, +0.023] |

**Per family, any layer: needed / same-initial decoy** (families with at least 20 such prompts)

| family | n | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| landmark | 208 | 0.40 / 0.00, +0.399 [+0.320, +0.476] | 0.41 / 0.00, +0.406 [+0.331, +0.483] | 0.53 / 0.00, +0.529 [+0.450, +0.610] | 0.01 / 0.00, +0.014 [+0.000, +0.032] |
| city_continent | 87 | 0.71 / 0.01, +0.701 [+0.624, +0.782] | 0.57 / 0.03, +0.546 [+0.446, +0.650] | 0.77 / 0.05, +0.724 [+0.630, +0.818] | 0.01 / 0.00, +0.011 [+0.000, +0.037] |
| team | 79 | 0.19 / 0.00, +0.186 [+0.110, +0.272] | 0.33 / 0.13, +0.203 [+0.079, +0.322] | 0.41 / 0.03, +0.380 [+0.276, +0.491] | 0.00 / 0.00, +0.000 [+0.000, +0.000] |
| us_landmark | 74 | 0.50 / 0.07, +0.432 [+0.333, +0.532] | 0.39 / 0.10, +0.291 [+0.182, +0.399] | 0.57 / 0.16, +0.408 [+0.272, +0.533] | 0.03 / 0.03, +0.000 [-0.041, +0.041] |
| city_river | 60 | 0.33 / 0.00, +0.333 [+0.241, +0.424] | 0.30 / 0.00, +0.300 [+0.207, +0.391] | 0.38 / 0.00, +0.383 [+0.293, +0.468] | 0.03 / 0.00, +0.033 [+0.000, +0.085] |
| company | 53 | 0.06 / 0.00, +0.057 [+0.000, +0.122] | 0.11 / 0.00, +0.113 [+0.037, +0.204] | 0.25 / 0.00, +0.245 [+0.132, +0.373] | 0.00 / 0.00, +0.000 [+0.000, +0.000] |
| mountain | 27 | 0.48 / 0.00, +0.481 [+0.292, +0.667] | 0.67 / 0.04, +0.630 [+0.375, +0.840] | 0.70 / 0.04, +0.667 [+0.407, +0.880] | 0.00 / 0.00, +0.000 [+0.000, +0.000] |
| us_city_river | 22 | 0.68 / 0.27, +0.409 [+0.227, +0.591] | 0.77 / 0.59, +0.182 [+0.045, +0.348] | 0.77 / 0.59, +0.182 [+0.045, +0.348] | 0.55 / 0.36, +0.182 [+0.000, +0.381] |

Decoy rates are highest in the two US families (`us_city_river`, `us_landmark`). A likely reason, not tested: their pools are other US states, cities and rivers, which are closer to the subject.

### (c) Facts only

**Facts only: completed prompts**

| statistic | lens | needed / associated | difference [subjects] | [needed bridges] | n |
|---|---|---|---|---|---|
| K1 | jpp | 0.883 / 0.699 | +0.184 [+0.117, +0.253] | [+0.080, +0.315] | 103 |
| K1 | A | 0.971 / 0.903 | +0.068 [+0.020, +0.127] | [+0.009, +0.125] | 103 |
| K1 | jpp+A | 0.971 / 0.835 | +0.136 [+0.075, +0.206] | [+0.052, +0.256] | 103 |
| K1 | jlens | 0.981 / 0.777 | +0.204 [+0.139, +0.272] | [+0.101, +0.302] | 103 |
| K2 | jpp | 0.874 / 0.621 | +0.252 [+0.176, +0.324] | [+0.116, +0.405] | 103 |
| K2 | A | 0.971 / 0.757 | +0.214 [+0.136, +0.297] | [+0.122, +0.333] | 103 |
| K2 | jpp+A | 0.971 / 0.718 | +0.252 [+0.178, +0.327] | [+0.143, +0.409] | 103 |
| K2 | jlens | 0.951 / 0.553 | +0.398 [+0.320, +0.476] | [+0.250, +0.563] | 103 |
| K3 | jpp | 0.748 / 0.728 | +0.019 [-0.028, +0.068] | [-0.224, +0.274] | 103 |
| K3 | A | 0.825 / 0.777 | +0.049 [+0.000, +0.098] | [-0.167, +0.259] | 103 |
| K3 | jpp+A | 0.816 / 0.767 | +0.049 [-0.010, +0.110] | [-0.184, +0.299] | 103 |
| K3 | jlens | 0.670 / 0.689 | -0.019 [-0.075, +0.032] | [-0.261, +0.250] | 103 |

**Facts only: strict pairs**

| statistic | lens | needed / associated | difference [subjects] | [needed bridges] | n |
|---|---|---|---|---|---|
| K1 | jpp | 0.896 / 0.719 | +0.177 [+0.115, +0.240] | [+0.071, +0.307] | 96 |
| K1 | A | 0.979 / 0.917 | +0.062 [+0.021, +0.125] | [+0.000, +0.118] | 96 |
| K1 | jpp+A | 0.979 / 0.854 | +0.125 [+0.062, +0.198] | [+0.044, +0.242] | 96 |
| K1 | jlens | 0.979 / 0.781 | +0.198 [+0.135, +0.271] | [+0.085, +0.301] | 96 |
| K2 | jpp | 0.896 / 0.635 | +0.260 [+0.198, +0.333] | [+0.127, +0.421] | 96 |
| K2 | A | 0.979 / 0.760 | +0.219 [+0.135, +0.302] | [+0.128, +0.333] | 96 |
| K2 | jpp+A | 0.979 / 0.740 | +0.240 [+0.167, +0.312] | [+0.136, +0.390] | 96 |
| K2 | jlens | 0.969 / 0.562 | +0.406 [+0.323, +0.490] | [+0.252, +0.584] | 96 |
| K3 | jpp | 0.760 / 0.760 | +0.000 [-0.042, +0.042] | [-0.260, +0.274] | 96 |
| K3 | A | 0.833 / 0.792 | +0.042 [+0.000, +0.094] | [-0.184, +0.282] | 96 |
| K3 | jpp+A | 0.833 / 0.781 | +0.052 [+0.000, +0.104] | [-0.198, +0.318] | 96 |
| K3 | jlens | 0.677 / 0.708 | -0.031 [-0.083, +0.010] | [-0.271, +0.247] | 96 |


## Where it holds

| second hop | n | jpp | A | jpp+A | jlens |
|---|---|---|---|---|---|
| letter, K1 | 1,008 | +0.294 [+0.266, +0.321] | +0.250 [+0.224, +0.278] | +0.373 [+0.342, +0.405] | +0.038 [+0.025, +0.052] |
| fact, K1 | 103 | +0.184 [+0.117, +0.253] | +0.068 [+0.020, +0.127] | +0.136 [+0.075, +0.206] | +0.204 [+0.139, +0.272] |

- `jlens` depends on the kind of chain: 0.98 needed on facts, 0.04 on letters, where its list is single letters. On facts it has the largest gap.
- Of the 13 families with at least 20 completed prompts, K1 is above 0 (interval) in 13 for `jpp`, 10 for `A`, 11 for `jpp+A` and 3 for `jlens`. Without the largest family (landmark) the results do not change.
- Without the 75 prompts whose answer letter is also the subject's first letter: K1 +0.286 / +0.228 / +0.349 / +0.052, unchanged.
- Last token, difference at layers 20 / 24 / 28: `jpp` +0.01 / +0.03 / +0.29, `A` +0.03 / +0.14 / +0.25, `jpp+A` +0.03 / +0.06 / +0.36, `jlens` 0.00 / +0.03 / +0.07.

## v2, v3 and pooled

v2 is exploratory, v3 is the confirmation. Pooled numbers include v2, are descriptive, and are almost the v3 numbers because v3 has 96% of the prompts.

| completed prompts | lens | v2 (n 45) | v3 (n 1,111) | pooled (n 1,156) |
|---|---|---|---|---|
| K1 | jpp | +0.178 [+0.064, +0.318] | +0.284 [+0.256, +0.310] | +0.279 [+0.253, +0.304] |
| | A | +0.111 [+0.022, +0.234] | +0.233 [+0.209, +0.258] | +0.228 [+0.205, +0.252] |
| | jpp+A | +0.200 [+0.068, +0.348] | +0.351 [+0.321, +0.382] | +0.345 [+0.315, +0.375] |
| | jlens | +0.156 [+0.000, +0.312] | +0.053 [+0.040, +0.067] | +0.057 [+0.043, +0.072] |
| K2 | jpp | +0.222 [+0.089, +0.367] | +0.290 [+0.263, +0.317] | +0.287 [+0.260, +0.313] |
| | A | +0.222 [+0.071, +0.390] | +0.251 [+0.226, +0.277] | +0.250 [+0.226, +0.275] |
| | jpp+A | +0.244 [+0.100, +0.404] | +0.362 [+0.332, +0.392] | +0.357 [+0.328, +0.387] |
| | jlens | +0.267 [+0.116, +0.432] | +0.066 [+0.051, +0.082] | +0.074 [+0.057, +0.092] |
| K3 | jpp | +0.178 [+0.048, +0.319] | +0.045 [+0.028, +0.061] | +0.050 [+0.034, +0.067] |
| | A | +0.067 [-0.023, +0.167] | +0.074 [+0.056, +0.092] | +0.074 [+0.056, +0.091] |
| | jpp+A | +0.156 [+0.020, +0.310] | +0.049 [+0.033, +0.065] | +0.053 [+0.036, +0.070] |
| | jlens | +0.178 [+0.044, +0.326] | +0.042 [+0.023, +0.062] | +0.048 [+0.029, +0.067] |

Strict pairs in the same layout: `tables.md`. The descriptor gap seen in v2 for `jpp`, `jpp+A` and `jlens` is much smaller in v3.

## 15 strict pairs, one reader who is not blind (`examples.md`)

1. At the last token, layer 28, `jpp+A` has the needed bridge in its top 10 on 21 of the 30 prompts and the associated bridge on 6.
2. On letter prompts the top of every list is about the question itself ("letter", "alphabet", "capital"), and the bridge comes after it, if at all.
3. The clearest cases are the compounds (covellite: "copper" first on one prompt, "sulfur" first on the other), and for these layer 24 already shows it.
4. Often the list holds several words of the right type, for example Mississippi, Tennessee, Georgia and Alabama for the state of the Ryman Auditorium, so a reader without the answer could not always pick the bridge.
5. On other completed chains the bridge is absent (both prompts for Tencent, the rivers of Trier, Kyiv and Wuhan), so a missing bridge does not mean the model fails.

## Checks

- The analysis code reproduces the stored v2 estimates; interval ends differ by at most 0.021 (another order of the clusters in the resampling).
- K1 and K2 computed again with plain loops: identical to three decimals for all lenses.
- `jpp+A` with weight 0 equals `jpp` everywhere. The five old items do not match exactly (0 of 5, as on 10 Dec and today for v2); ranks differ by a few percent and stay on the same side of 10.

## Limits

- **One agent wrote the pairs, chose the kinds of chain by completion rate, wrote the rules and ran the analysis.** Facts were not checked against a source. No lens output was used in these choices.
- **91% of completed prompts end in a first letter.** The fact chains are nearly all chemical symbols; capitals, languages and currencies stay too rare to test (3 completed prompts).
- **Mostly places and teams.** Bridges repeat (Africa 37 times); the bootstrap over bridges covers this only in part.
- Any-of-7-layers and top 10 are generous criteria. One model. 24 intervals without correction.
- Completing a chain does not show that the model went through the bridge.
