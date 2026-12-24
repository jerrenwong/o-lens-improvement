# st2: steering with the lens direction of the intermediate entity. Rules fixed before the TEST half is run

Written 2026-12-24 after the DEV half and before any TEST prompt was run. Question: is the direction that the J++ lens reads as "the bridge" one the model acts on when it writes the answer? Qwen3.5-9B.

## Units
- Strict pairs of `probes/twohop_pairs_v3.json` (both chains completed, 475 pairs, 950 prompts). Split by md5 of the lower-cased subject, first hex digit even = DEV (248 pairs), odd = TEST (227 pairs). All pairs are used.
- About 90% of the prompts ask for a first letter ("letter prompts"); the rest ask for a fact, nearly all chemical symbols ("fact prompts").

## Edit
- One forward pass over the prompt; at one token and the output of one block L: h <- h + s |h| unit(d). Later generated tokens are not edited (they see the edited token through the cache).
- **d follows ug1, not the plain M^T u:** the gradient, at the clean h, of [mean J++ readout logit of the target's scorable tokens - the same for the own bridge], through the readout unembed(final norm(J++ h)). It differs from M^T(u_target - u_own) by the final norm's weights and by the removal of the part along J++ h.

## Contexts (a detail that had to be fixed)
On about 95% of the letter prompts the model writes a quote mark (` '`) first and the letter second. The letter is then written from the quote token, which is not the edited one. So there are two contexts:
1. **`last`**: as asked. Prompt unchanged, edit at its last token (where the lens showed the bridge), greedy continuation.
2. **`quote`**: ` '` is appended to the prompt and the edit is made at that token, so the next token is the letter itself. Letter prompts only. Added after seeing the 9B continuations, before any TEST run.

## Outcomes
- **FLIP**: the continuation gives the target's answer; **KEEP**: it gives the own answer. Matcher of the verification step (`pair_match`: whole word, exact case for one- and two-letter answers) on the first 3 greedy tokens (6 for fact prompts, whose answers can be several tokens). In `quote` the quote mark is put back before matching.
- For WORD arms a lower-case initial also counts (in favour of the control).
- **Writes the target's name**: the target's name is in the 6 tokens. Counted apart; it is not a FLIP.
- **Forced letter**: the most likely of the 26 capital letters in the next-token distribution at the edited token (tokens that are one capital letter, quote marks and spaces ignored; probabilities summed). In `last` this asks which letter would come if a letter came next; the unsteered model gives the own letter on only 43% there, so it is a weak read-out in `last`.
- Change of log p of the target's and the own letter, same token sets, against the unsteered run.

## Arms (same L and s)
1. **SWAP**: target = the pair's other bridge.
2. **DECOY**: first bridge by pair id with the same family, descriptor type and second relation; no shared name or scorable token; answer and initial differ from both of the pair's. Scored against the decoy's answer. Prompts without a decoy are left out of this arm. "First by id" gives few distinct decoys (72 on DEV).
3. **RANDOM**: one random direction per prompt (seed 0), same norm. FLIP against the pair's other answer.
4. **WORD**: same construction for a common noun or adjective: table, music, river, window, paper, kitchen, garden, shoulder, doctor, blanket, engine, village, number, forest, yellow, journey, animal, question, open, hammer. Pair index mod 20; if the initial is that of either answer or bridge, the next word in the list. Letter prompts only, scored against the word's initial.
5. **WORDCAP** (extra): the same words capitalised, because bridges are capitalised.
6. **SWAP_A** (optional arm): SWAP with the A-lens readout unembed(final norm(m(h))) in place of J++.

## Choice of L and s
DEV, SWAP, all strict prompts of the context, L in {16, 20, 24, 28}, s in {0.5, 1, 2, 4}: highest FLIP, ties to smaller s, separately per context.
**Chosen: `last` L 20, s 1; `quote` L 20, s 1.** On TEST every arm is run once there and once at L 28 with the same s.
In `quote` L 20 / s 1 is ahead of L 24 / s 0.5 by one prompt.

## Statistics
FLIP and KEEP per arm, and SWAP minus each control on the prompts where both arms are defined, with 95% cluster bootstrap over subjects (2,000, seed 0). No correction for the number of intervals. 10 example prompts: `random.Random(0).sample` of the TEST letter prompts.

## Already seen when this was written
- The whole DEV grid (below), the sanity gates, and all arms on the first 30 DEV pairs as a code check (at `last` L 24 s 1, and `quote` L 20 s 0.5). There DECOY and WORD already moved the forced letter as often as SWAP did. No TEST prompt has been steered.
- Gates on DEV: with s = 0 the hook gives identical generations on 496 of 496 and 448 of 448 prompts; |change of h| / |h| equals s to within 0.001. Unsteered KEEP: `last` 0.998 (495 of 496; the miss gave a different letter in the stored verification run, which used other batches), `quote` 0.991 (444 of 448).

## Reading, fixed now
- SWAP above RANDOM: the lens direction moves the answer, more than a push of the same size.
- DECOY and WORD as high as SWAP: the model spells out whatever word is written in this direction. Then SWAP shows that the direction can be used, not that the bridge in it is what the model used in the unsteered run.

## DEV grid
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
