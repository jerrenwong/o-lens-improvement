# x1 on Qwen3.5-2B: does section J of FINDINGS hold? (11 Dec)

Held-out 2B items: 109 dev + 108 test = 217. Full filter f4, pooled, top-10 / top-1 in %. Tables: `runs/x1/2b/table3_plateau.md`, `curves.md`, `table1_n{64,128,256}.md`.
Gate: J++ baseline (authors' recipe, 96 prompts; artifacts/baselines/jpp_prefit.pt) through the x1 path matches the registered numbers. Test f4 36.2 / 18.0 and test f1 31.5 / 17.7 (= w1_2b_JPP0_f4_test, w1_2b_JPP0_f1_test). Dev f1 52.5 / 29.4 (= jpp_2b). The fast path and the batch scorer give the same results.
Recipe as on 9B. Two differences:
- Jacobian fits ran at rpp 16.
- The pool is the 9B-tokenised pool (the tokenizers are identical).
- The 2B id list has its own validity drop.

| # | 9B finding | 2B | numbers on 2B |
|---|---|---|---|
| J1 | Jacobian lenses do not need more data | holds | 64 / 128 / 256: single next 39.2 / 39.9 / 39.6; experts next 44.0 / 42.2 / 42.3; single asked 27.2 / 24.9 / 26.2; experts asked 36.0 / 38.3 / 37.2. Two draws of 128 differ by -1.8 to +6.4 (experts asked +5.6 [1.6, 10.4], experts asked_reply +6.4 [3.2, 10.4]: fit noise of the experts form is larger than on 9B) |
| J2 | Trained maps need 16k-100k examples | holds (crossover earlier) | A-lens 6.2 / 7.0 / 18.5 / 21.4 / 30.0 / 36.3 / 43.9 / 45.3 at 64 ... all |
| J3 | For a trained map the target decides | holds | next_same all 21.2 / 5.0 (= logit lens 21.7); asked all 45.3 / 18.9; difference +24.1 [17.0, 30.5] |
| J4 | For Jacobian lenses the target matters little | does not hold: on 2B, asked is worse | asked minus next at 256: single -13.4 [-21.4, -5.9] (test half -7.3 [-16.5, +2.0]); experts -5.1 [-11.3, +1.4] |
| J5 | The question wording is not what helps | holds, stronger | asked minus "Next word:" at 256: single -8.2 [-12.9, -3.8] (test -8.4 [-15.0, -2.3]); experts -5.8 [-13.0, +0.8]. At 128: single -11.0 |
| J6 | A chat layout gives a single matrix the association task | does not hold (weakly) | association: single plain 0.0; single asked 8.5, nextword 7.3, reply 1.2; experts plain 1.2-4.9. 2B association is near 0 for every Jacobian lens; the A-lens 98k reaches 24.4 |
| J7 | The 8 experts help most on plain text | does not hold (reversed) | experts minus single, top-10: next +2.7 [-4.2, 8.9]; asked +11.1 [5.0, 17.0]. Top-1: +4.7 / +6.5 |
| J8 | Our J++ on our text matches the published lens on top-10 | holds (2B baseline is authors' recipe, 96 prompts, not published) | experts next_all 256 42.0 / 24.6 vs 45.8 / 25.0; -3.9 [-10.5, +2.5] top-10, -0.3 top-1 |
| J9 | Trained A-lens beats AJ++ on top-10, not top-1; level with J++ | holds | AJ++ experts 256 minus A-lens all: top-10 -8.0 [-14.1, -1.9] (test -2.9 [-11.1, +4.8]); top-1 +2.3 [-2.6, 6.4]. A-lens all minus J++ experts own horizon +3.3 [-2.6, 9.4]; minus J++ baseline -0.6 [-7.9, 6.7] |
| J10 | Crossover at about 16k examples | holds, earlier: about 1k-4k | A-lens minus AJ++ experts 256: n1024 -7.2 [-14.8, +0.8] (first interval to include 0); n4096 -0.9 [-8.0, 5.9]; n16384 +6.6; all +8.0 [1.9, 14.1]. AJ++ is weak on 2B (37.2), so the bar is lower |
| J11 | "Reply:" equals "Unstated word:" | does not hold: "Reply:" is better | asked minus reply at 256: single -9.2 [-14.7, -3.5]; experts -4.2 [-9.5, +0.9] top-10, -5.1 [-8.7, -2.0] top-1 |
| J12 | Six pre-specified contrasts | see `table3_plateau.md` | map asked-next +24.1 [17.0, 30.5]; single asked-next -13.4 [-21.4, -5.9]; experts asked-next -5.1 [-11.3, 1.4]; experts-single next +2.7 [-4.2, 8.9]; experts-single asked +11.1 [5.0, 17.0]; AJ++ experts - A-lens -8.0 [-14.1, -1.9] |

Extra numbers:
- Trained map asked minus "Next word:": all +3.2 [-4.8, 10.9]; 16k +4.0 [-3.3, 11.2]. On 9B this was +15.6, so J13 is weaker on 2B.
- On 2B, "Next word:" answers the true next word only 2.7% of the time, and gives the same word as "Unstated word:" 24% of the time (runs/x1/2b/label_agree_nextword_2b.json).
- New trained A-lens (all) vs the old 98k A-lens: 45.3 vs 51.1, difference -5.8 [-11.7, -0.7]. On 9B: -2.3.

Limits:
- One fit per cell, plus two draws at 128.
- 217 items. Dev and test differ a lot on 2B: J++ baseline 55.5 dev vs 36.2 test.
- The expert weights are fitted on the 52 labelled FIT items.

## Reading dump (table256_2b, 30 held-out 2B items, layers 9 / 15 / 18 / 21; `reading/table256_2b_open.md`)

Accepted answer in the top-10 at the best layer, out of 30 items:

| lens | count |
|---|---|
| map asked all | 18 |
| J++ baseline | 18 |
| experts asked_nextword | 18 |
| experts next_end | 17 |
| experts next_all | 17 |
| single next_end | 16 |
| experts asked | 15 |
| single asked_nextword | 14 |
| single asked | 13 |
| logit lens | 12 |
| map next_same all | 10 |
| map asked n256 | 5 |

What the lists show:
1. Plain-text Jacobian lenses (next_end, next_all) and the tuned lens print sentence starters at the late layers ("The", "She", "It", "Suddenly", "Meanwhile"). These are next words.
2. Jacobian lenses fitted through a chat prompt never print sentence starters. At L18 / L21 they often collapse into fragments: single letters, "the", digits, a "time / 时间" cluster.
3. AJ++ 8 experts at L18 prints Chinese or mixed-script tokens on 26 of 30 items, against 13-15 for the plain-text lenses. Its late layers are the worst of the Jacobian lenses.
4. At L9 the chat-layout Jacobian lenses do name scene words ("darkness", "pressure", "pain" for "underwater"). Their best layer is therefore often early.
5. The trained A-lens (all) gives clean, on-topic word lists at every read layer ("darkness, fog, depth, pressure"). It never prints fragments or other scripts.
6. The starved A-lens (256 examples) gives real but unrelated words; it names the answer on only 5 items.
7. The model's own next token on these prompts is mostly "\n" / "The" / "She". The plain-text lenses copy this habit.
8. The pattern of misses is the same as on 9B: next words for plain-text lenses, fragments for chat-layout Jacobians, scene words for the trained A-lens.
9. On 2B the chat-layout Jacobian lenses also lose many hits at late layers. This fits their low scores (J4, J11).
10. The CJK counts above include multilingual items whose answers are Chinese, so they overstate junk for every lens; the logit lens has CJK on all 30.
