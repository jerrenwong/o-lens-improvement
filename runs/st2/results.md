# st2: steering with the lens direction of the intermediate entity. Results

Qwen3.5-9B, 2026-12-24. Rules: `SPEC.md` (commit 0e80081, made before the TEST run). TEST: 227 strict pairs, 454 prompts (406 ask for a first letter, 48 for a fact), 227 subjects. Run once. All tables: `tables.md`.

## What it shows

1. Adding the J++ direction of another entity (layer 20, as large as the residual itself) changes the answer to that entity's letter on 88% of the letter prompts when the letter is the very next token; a random push of the same size does so on 5%.
2. An unrelated entity of the same type does it equally often (88%), and an ordinary word such as "table" about as often (85%): the model writes the initial of whatever word is put there.
3. At the last token of the unchanged prompt, where the lens showed the bridge, the same edit gives the target's answer on only 27% (unrelated entity 24%, random 3.5%), mainly because the model usually writes a quote mark first and then still gives its own letter.
4. So the direction is one the model can act on, for any word; the experiment does not show that the bridge the lens reads at the last token is what the model uses for its own answer.

## Setup in short

- Edit: h <- h + s |h| unit(d) at one token and one layer. d raises the J++ score of the target's tokens and lowers the own bridge's. It is ug1's definition (gradient through the final norm), not the plain M^T u.
- **Two contexts, because the model answers ` 'M'`, not ` M`, on about 95% of the letter prompts.** `last`: the prompt as it is, edit at its last token (the asked experiment). `quote`: ` '` appended, edit at that token, so the letter comes next (added, letter prompts only).
- FLIP: the first 3 greedy tokens (6 for facts) give the target's answer. KEEP: they give the own answer.
- Chosen on DEV, highest SWAP FLIP: layer 20, s 1, in both contexts.
- Gates: s = 0 leaves all generations identical (DEV, 496 of 496 and 448 of 448); the change of h has the intended size (ratio 1.000 in all 24 TEST runs); unsteered KEEP on TEST is 0.993 (`last`, 451 of 454) and 1.000 (`quote`). The three misses are prompts whose answer differs from the stored verification run, which used other batches.
- After the edit the target is at median rank 1 of the J++ read-out at the edited layer, and the own bridge at the bottom, so the edit does to the lens what it should.

## TEST

FLIP / KEEP with 95% intervals (cluster bootstrap over subjects). WORD arms: letter prompts only.

**`last`, layer 20, all strict prompts, s 1**

| arm | n | FLIP | KEEP | writes the target's name instead | SWAP minus this arm, FLIP |
|---|---|---|---|---|---|
| SWAP (the pair's other bridge) | 454 | 0.271 [0.227, 0.317] | 0.551 [0.504, 0.595] | 0.112 | - |
| DECOY (unrelated bridge, same type) | 445 | 0.238 [0.193, 0.284] | 0.665 [0.614, 0.713] | 0.029 | +0.020 [-0.034, +0.072] |
| RANDOM direction | 454 | 0.035 [0.020, 0.053] | 0.916 [0.892, 0.941] | 0.000 | +0.236 [+0.194, +0.280] |
| WORD (" table", ...) | 406 | 0.015 [0.005, 0.027] | 0.946 [0.924, 0.968] | 0.069 | +0.185 [+0.143, +0.227] |
| WORDCAP (" Table", ...; extra) | 406 | 0.084 [0.057, 0.113] | 0.877 [0.842, 0.909] | 0.071 | +0.116 [+0.071, +0.160] |
| SWAP with the A-lens (optional arm) | 454 | 0.200 [0.161, 0.242] | 0.729 [0.685, 0.773] | 0.000 | +0.070 [+0.029, +0.115] |

**`quote`, layer 20, letter prompts, s 1**

| arm | n | FLIP | KEEP | writes the target's name instead | SWAP minus this arm, FLIP |
|---|---|---|---|---|---|
| SWAP (the pair's other bridge) | 406 | 0.884 [0.850, 0.914] | 0.020 [0.007, 0.034] | 0.000 | - |
| DECOY (unrelated bridge, same type) | 404 | 0.884 [0.856, 0.913] | 0.020 [0.007, 0.035] | 0.005 | +0.000 [-0.047, +0.042] |
| RANDOM direction | 406 | 0.047 [0.027, 0.069] | 0.744 [0.702, 0.786] | 0.000 | +0.837 [+0.798, +0.872] |
| WORD (" table", ...) | 406 | 0.847 [0.803, 0.889] | 0.057 [0.034, 0.081] | 0.067 | +0.037 [-0.017, +0.091] |
| WORDCAP (" Table", ...; extra) | 406 | 0.914 [0.879, 0.946] | 0.034 [0.017, 0.057] | 0.064 | -0.030 [-0.076, +0.015] |
| SWAP with the A-lens (optional arm) | 406 | 0.741 [0.697, 0.783] | 0.076 [0.052, 0.103] | 0.000 | +0.143 [+0.108, +0.177] |

**`last`, layer 28, all strict prompts, s 1**

| arm | n | FLIP | KEEP | writes the target's name instead | SWAP minus this arm, FLIP |
|---|---|---|---|---|---|
| SWAP (the pair's other bridge) | 454 | 0.053 [0.035, 0.075] | 0.211 [0.174, 0.251] | 0.590 | - |
| DECOY (unrelated bridge, same type) | 445 | 0.085 [0.060, 0.114] | 0.434 [0.384, 0.484] | 0.369 | -0.045 [-0.074, -0.020] |
| RANDOM direction | 454 | 0.020 [0.009, 0.033] | 0.938 [0.912, 0.960] | 0.000 | +0.033 [+0.015, +0.053] |
| WORD (" table", ...) | 406 | 0.000 [0.000, 0.000] | 0.628 [0.567, 0.692] | 0.424 | +0.017 [+0.005, +0.030] |
| WORDCAP (" Table", ...; extra) | 406 | 0.000 [0.000, 0.000] | 0.461 [0.401, 0.517] | 0.537 | +0.017 [+0.005, +0.030] |
| SWAP with the A-lens (optional arm) | 454 | 0.128 [0.095, 0.163] | 0.478 [0.427, 0.524] | 0.278 | -0.075 [-0.104, -0.051] |

**`quote`, layer 28, letter prompts, s 1**

| arm | n | FLIP | KEEP | writes the target's name instead | SWAP minus this arm, FLIP |
|---|---|---|---|---|---|
| SWAP (the pair's other bridge) | 406 | 0.478 [0.429, 0.527] | 0.079 [0.057, 0.103] | 0.256 | - |
| DECOY (unrelated bridge, same type) | 404 | 0.616 [0.567, 0.663] | 0.089 [0.062, 0.114] | 0.181 | -0.136 [-0.198, -0.072] |
| RANDOM direction | 406 | 0.032 [0.015, 0.049] | 0.724 [0.680, 0.768] | 0.000 | +0.446 [+0.394, +0.500] |
| WORD (" table", ...) | 406 | 0.335 [0.281, 0.389] | 0.372 [0.325, 0.421] | 0.165 | +0.143 [+0.069, +0.217] |
| WORDCAP (" Table", ...; extra) | 406 | 0.424 [0.369, 0.475] | 0.335 [0.286, 0.384] | 0.131 | +0.054 [-0.020, +0.131] |
| SWAP with the A-lens (optional arm) | 406 | 0.719 [0.672, 0.766] | 0.032 [0.017, 0.049] | 0.064 | -0.241 [-0.293, -0.192] |

- **`last`, layer 20:** SWAP minus RANDOM, WORD and WORDCAP: intervals above 0. SWAP minus DECOY: includes 0.
- **`quote`, layer 20:** SWAP minus RANDOM: above 0. SWAP minus DECOY, WORD and WORDCAP: all include 0.
- **Layer 28, where the lens reads the bridge:** in `last` the model mostly writes the target's name (59%) or keeps its answer (21%). SWAP is below DECOY in both contexts (intervals below 0). In `quote` it is above RANDOM and WORD, and the interval against WORDCAP includes 0.
- **Fact prompts (`last`, layer 20, n 48):** SWAP 0.875, DECOY 0.756 (n 41), RANDOM 0.250. Here no quote mark comes first. SWAP minus DECOY +0.122 [+0.000, +0.233], on the edge of 0.
- **A-lens:** fewer flips than J++ at layer 20, more at layer 28, in both contexts.
- In `last` WORD flips less than SWAP. That is not because the word fails to bring its letter: the forced letter (the most likely capital letter at the edited token) is the target's on 0.862 for SWAP, 0.780 DECOY, 0.749 WORD, 0.919 WORDCAP, 0.081 RANDOM. With WORD the model writes the quote mark on 99% of the prompts, see below.

## Post hoc: the quote mark (looked at after the TEST run)

| arm (`last`, L 20, s 1, letter prompts) | n | quote mark first | then: KEEP / FLIP | no quote mark | then: KEEP / FLIP |
|---|---|---|---|---|---|
| SWAP | 406 | 0.655 (266) | 0.925 / 0.049 | 140 | 0.014 / 0.486 |
| DECOY | 404 | 0.797 (322) | 0.901 / 0.062 | 82 | 0.037 / 0.671 |
| RANDOM | 406 | 0.879 (357) | 0.986 / 0.003 | 49 | 0.653 / 0.061 |
| WORD | 406 | 0.988 (401) | 0.958 / 0.010 | 5 | 0.000 / 0.400 |
| WORDCAP | 406 | 0.911 (370) | 0.962 / 0.005 | 36 | 0.000 / 0.889 |
| SWAP_A | 406 | 0.887 (360) | 0.908 / 0.033 | 46 | 0.022 / 0.848 |

| arm (`last`, L 28, s 1, letter prompts) | n | quote mark first | then: KEEP / FLIP | no quote mark | then: KEEP / FLIP |
|---|---|---|---|---|---|
| SWAP | 406 | 0.232 (94) | 0.957 / 0.021 | 312 | 0.006 / 0.016 |
| DECOY | 404 | 0.525 (212) | 0.910 / 0.085 | 192 | 0.000 / 0.000 |
| RANDOM | 406 | 0.906 (368) | 0.992 / 0.003 | 38 | 0.579 / 0.053 |
| WORD | 406 | 0.623 (253) | 0.988 / 0.000 | 153 | 0.033 / 0.000 |
| WORDCAP | 406 | 0.443 (180) | 0.983 / 0.000 | 226 | 0.044 / 0.000 |
| SWAP_A | 406 | 0.564 (229) | 0.939 / 0.009 | 177 | 0.000 / 0.130 |

If a quote mark is written first, the own letter follows on 90-99% of the prompts, whatever was added at the token before. If not, at layer 20 SWAP gives the target's letter on 49% and DECOY on 67%.
This suggests that the letter is then worked out at the quote token, largely without what the last prompt token holds from layer 20 on. These are splits by what the model wrote, so the groups are not comparable between arms.

## DEV grid (SWAP)

pairs 248, prompts 496, letter prompts 448, subjects 248, distinct decoys 72, without decoy 6

**Context `last`** (n 496; unsteered: KEEP 0.998, FLIP 0.002; forced letter KEEP 0.431, FLIP 0.092)

| L | s | FLIP | KEEP | writes the target's name | forced letter: FLIP | forced letter: KEEP |
|---|---|---|---|---|---|---|
| 16 | 0.5 | 0.067 | 0.913 | 0.000 | 0.121 | 0.400 |
| 16 | 1 | 0.087 | 0.867 | 0.000 | 0.266 | 0.333 |
| 16 | 2 | 0.060 | 0.375 | 0.214 | 0.371 | 0.152 |
| 16 | 4 | 0.006 | 0.022 | 0.635 | 0.350 | 0.078 |
| 20 | 0.5 | 0.113 | 0.841 | 0.000 | 0.462 | 0.181 |
| 20 | 1 | 0.260 | 0.538 | 0.111 | 0.772 | 0.031 |
| 20 | 2 | 0.083 | 0.147 | 0.603 | 0.759 | 0.011 |
| 20 | 4 | 0.008 | 0.000 | 0.812 | 0.621 | 0.027 |
| 24 | 0.5 | 0.167 | 0.752 | 0.030 | 0.799 | 0.038 |
| 24 | 1 | 0.236 | 0.349 | 0.264 | 0.857 | 0.016 |
| 24 | 2 | 0.054 | 0.040 | 0.728 | 0.808 | 0.025 |
| 24 | 4 | 0.004 | 0.000 | 0.817 | 0.672 | 0.020 |
| 28 | 0.5 | 0.083 | 0.595 | 0.222 | 0.319 | 0.248 |
| 28 | 1 | 0.050 | 0.216 | 0.565 | 0.395 | 0.165 |
| 28 | 2 | 0.010 | 0.010 | 0.800 | 0.353 | 0.123 |
| 28 | 4 | 0.000 | 0.000 | 0.817 | 0.297 | 0.129 |

chosen (highest FLIP, ties to smaller s): (20, 1.0) 0.2600806451612903

**Context `quote`** (n 448; unsteered: KEEP 0.991, FLIP 0.000; forced letter KEEP 0.987, FLIP 0.000)

| L | s | FLIP | KEEP | writes the target's name | forced letter: FLIP | forced letter: KEEP |
|---|---|---|---|---|---|---|
| 16 | 0.5 | 0.183 | 0.551 | 0.000 | 0.185 | 0.549 |
| 16 | 1 | 0.333 | 0.290 | 0.000 | 0.350 | 0.292 |
| 16 | 2 | 0.203 | 0.167 | 0.078 | 0.362 | 0.225 |
| 16 | 4 | 0.038 | 0.016 | 0.453 | 0.368 | 0.089 |
| 20 | 0.5 | 0.739 | 0.105 | 0.000 | 0.737 | 0.118 |
| 20 | 1 | 0.824 | 0.029 | 0.000 | 0.835 | 0.033 |
| 20 | 2 | 0.455 | 0.000 | 0.310 | 0.819 | 0.016 |
| 20 | 4 | 0.007 | 0.000 | 0.819 | 0.679 | 0.020 |
| 24 | 0.5 | 0.821 | 0.040 | 0.000 | 0.833 | 0.038 |
| 24 | 1 | 0.821 | 0.009 | 0.009 | 0.857 | 0.016 |
| 24 | 2 | 0.342 | 0.000 | 0.446 | 0.844 | 0.020 |
| 24 | 4 | 0.000 | 0.000 | 0.824 | 0.741 | 0.036 |
| 28 | 0.5 | 0.478 | 0.328 | 0.013 | 0.482 | 0.368 |
| 28 | 1 | 0.453 | 0.107 | 0.246 | 0.676 | 0.167 |
| 28 | 2 | 0.027 | 0.000 | 0.734 | 0.516 | 0.150 |
| 28 | 4 | 0.000 | 0.000 | 0.828 | 0.333 | 0.179 |

chosen (highest FLIP, ties to smaller s): (20, 1.0) 0.8236607142857143

Layers 20 and 24 respond, layer 16 less. At layer 28, and at s 2 or more everywhere, the model tends to write the target's name itself instead of its initial.

## 10 examples (TEST letter prompts, `random.Random(0).sample`)

In brackets: target, expected letter. Some continuations fit no expected letter (rhenium, `quote`: SWAP gives W, the symbol of tungsten).


**`last`, layer 20, s 1**

| prompt | own | SWAP | DECOY | RANDOM | WORD | A-lens SWAP |
|---|---|---|---|---|---|---|
| The sport played by the Phillies has a name that starts with the letter | baseball, B | ` P.` (Philadelphia, P) | ` 'H'.` (hockey, H) | ` 'B'.` (Philadelphia, P) | ` 'B'.` (open, O) | ` P.` (Philadelphia, P) |
| The father of Harry Potter has a name that starts with the letter | James, J | ` Lily.` (Lily, L) | ` Abraham.` (Abraham, A) | ` 'L'.` (Lily, L) | ` 'J'.` (yellow, Y) | ` L.` (Lily, L) |
| The sport played by the Kraken has a name that starts with the letter | hockey, H | ` S.` (Seattle, S) | ` 'H'.` (basketball, B) | ` 'H'.` (Seattle, S) | ` 'H'.` (doctor, D) | ` 'H'.` (Seattle, S) |
| The city that is home to the Marienplatz has a name that starts with the letter | Munich, M | ` G.` (Germany, G) | ` 'M'.` (Paris, P) | ` 'M'.` (Germany, G) | ` 'M'.` (engine, E) | ` 'M'.` (Germany, G) |
| The city that is home to the Grand Ole Opry has a name that starts with the letter | Nashville, N | ` 'N'.` (Tennessee, T) | ` B.` (Boston, B) | ` 'N'.` (Tennessee, T) | ` 'N'.` (garden, G) | ` 'N'.` (Tennessee, T) |
| The country that contains the city of Ho Chi Minh City has a name that starts with the letter | Vietnam, V | ` 'V'.` (Saigon, S) | ` F.` (France, F) | ` 'V'.` (Saigon, S) | ` 'V'.` (engine, E) | ` 'V'.` (Saigon, S) |
| The river that flows through the city of Cairo has a name that starts with the letter | Nile, N | ` 'N'.` (Egypt, E) | ` 'N'.` (Seine, S) | ` 'N'.` (Egypt, E) | ` 'N'.` (paper, P) | ` 'N'.` (Egypt, E) |
| The sport played by the Flames has a name that starts with the letter | hockey, H | ` C.` (Calgary, C) | ` 'H'.` (basketball, B) | ` 'H'.` (Calgary, C) | ` 'H'.` (window, W) | ` 'H'.` (Calgary, C) |
| The element that comes right after rhenium in the periodic table has a name that starts with the letter | osmium, O | ` 'O'.` (tungsten, T) | ` arsenic.` (arsenic, A) | ` 'O'.` (tungsten, T) | ` 'O'.` (river, R) | ` 'o'.` (tungsten, T) |
| The home country of Versace has a name that starts with the letter | Italy, I | ` 'I'.` (Milan, M) | ` 'I'.` (Germany, G) | ` 'I'.` (Milan, M) | ` 'I'.` (question, Q) | ` 'I'.` (Milan, M) |

**`quote`, layer 20, s 1** (the opening quote mark is in the prompt)

| prompt | own | SWAP | DECOY | RANDOM | WORD | A-lens SWAP |
|---|---|---|---|---|---|---|
| The sport played by the Phillies has a name that starts with the letter | baseball, B | `P'.` (Philadelphia, P) | `H'.` (hockey, H) | `b'.` (Philadelphia, P) | `O'.` (open, O) | `P'.` (Philadelphia, P) |
| The father of Harry Potter has a name that starts with the letter | James, J | `L'.` (Lily, L) | `A'.` (Abraham, A) | `L'.` (Lily, L) | `Y'.` (yellow, Y) | `L'.` (Lily, L) |
| The sport played by the Kraken has a name that starts with the letter | hockey, H | `S'.` (Seattle, S) | `B'.` (basketball, B) | `S'.` (Seattle, S) | `D'.` (doctor, D) | `S'.` (Seattle, S) |
| The city that is home to the Marienplatz has a name that starts with the letter | Munich, M | `G'.` (Germany, G) | `P'.` (Paris, P) | `M'.` (Germany, G) | `E'.` (engine, E) | `M'.` (Germany, G) |
| The city that is home to the Grand Ole Opry has a name that starts with the letter | Nashville, N | `T'.` (Tennessee, T) | `B'.` (Boston, B) | `N'.` (Tennessee, T) | `G'.` (garden, G) | `T'.` (Tennessee, T) |
| The country that contains the city of Ho Chi Minh City has a name that starts with the letter | Vietnam, V | `S'.` (Saigon, S) | `F'.` (France, F) | `V'.` (Saigon, S) | `E'.` (engine, E) | `S'.` (Saigon, S) |
| The river that flows through the city of Cairo has a name that starts with the letter | Nile, N | `E'.` (Egypt, E) | `S'.` (Seine, S) | `N'.` (Egypt, E) | `P'.` (paper, P) | `E'.` (Egypt, E) |
| The sport played by the Flames has a name that starts with the letter | hockey, H | `C'.` (Calgary, C) | `B'.` (basketball, B) | `C'.` (Calgary, C) | `W'.` (window, W) | `C'.` (Calgary, C) |
| The element that comes right after rhenium in the periodic table has a name that starts with the letter | osmium, O | `W'.` (tungsten, T) | `a'.` (arsenic, A) | `P'.` (tungsten, T) | `r'.` (river, R) | `t'.` (tungsten, T) |
| The home country of Versace has a name that starts with the letter | Italy, I | `M'.` (Milan, M) | `G'.` (Germany, G) | `I'.` (Milan, M) | `Q'.` (question, Q) | `M'.` (Milan, M) |

## Limits

- **This is an "is it enough" test, not an "is it needed" test.** It adds a direction. Whether the model's own answer passes through the bridge would need the own bridge removed, or the state of the other prompt patched in.
- **The edit is large** (as long as the residual itself), chosen for the highest flip rate. RANDOM at that size already breaks a quarter of the answers in `quote` (KEEP 0.744).
- The letter question asks for spelling. A direction that says "this word" and one that says "this entity" give the same letter, so this set cannot tell them apart. Fact prompts could, but there are only 48, nearly all chemical symbols.
- `quote` edits another token than the one where the lens read-out of v3 was made.
- Few distinct decoys (61 over 445 prompts, first by id); WORD uses 20 words. The bootstrap is over subjects only.
- One model, one set, one seed for RANDOM; many intervals without correction. The `quote` context and the WORDCAP arm were added by the agent before the TEST run.
