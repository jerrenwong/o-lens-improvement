# Task 6, set v3: results

Read once on 2026-12-24 under `SPEC.md` (commit 1ad1945, made before the read-out). Qwen3.5-9B. All tables: `tables.md`; numbers: `results.json`; examples: `examples.md`.

## Result

- **The v2 pattern is confirmed at the last token.** On chains the model completes, all four lenses show the needed bridge more often than the associated one (K1 and K2), for completed prompts and strict pairs, with subjects or with bridges as bootstrap clusters.
- **It is nearly all layer 28**, with a smaller part at layer 24.
- **`jpp+A` shows it most** (0.545 vs 0.194). `jlens` shows it least on this set (0.131 vs 0.077), and mainly on chemical symbols.
- **Where the model does not complete the chain, the gap is much smaller** (`jpp` +0.044 against +0.284).
- **The descriptor position (K3) does not give robust support.** Both bridges are shown there about equally often. The gaps are small, and every interval over needed bridges includes 0.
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
