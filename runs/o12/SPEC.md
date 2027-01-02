# o12: the released recipe trained on per-token asked answers (written before any o12 training)
Text: the worked-examples question of o11 (`shots`) at the same 174,772 o10 cuts, greedy. Echo check passed first: with every word already in the passage removed, its own-token score is .649 [.609, .686] (from .677; l3 .542).
| arm | AR | text |
|---|---|---|
| SHOTS | released AR, fine-tuned (o10 recipe: 2 layers per cut, 338 steps) | worked examples |
| SHOTS_SCR | from scratch, 12 layers per cut, about 1.0M pairs, one pass, batch 512, lr 1e-4 | worked examples |
| NEXT_SCR | from scratch, same | next words |
| SHOTS_kl0.1 | as SHOTS; RL pull .1 instead of .005 | worked examples |
Reader (new LoRA, 271 steps of 1,024) and RL (150 steps, 8x64) exactly as o10. Rows with a junk SHOTS answer leave all o12 arms. Reference from o10: NEXT, ASKL (the old question).
Primary: SHOTS minus ASKL, reader before RL, WSB association_hard (does a per-token question train a better reader?). Second: SHOTS minus NEXT after RL, same test. Third: SHOTS_SCR minus NEXT_SCR after RL (fair AR: neither starts from next words).
Also the 327 items, poetry, and for every AR the share of held-out activations on which next words beat the asked answer.
Counts against the idea: SHOTS reader not above ASKL's; or SHOTS not above NEXT after RL with either AR.
Limits set in advance: one seed; Sonnet judges; a from-scratch AR here sees about 1/110 of the authors' 118M pairs, and their own short-run AR was weak, so SCR arms can only be compared with each other.

Amendment 1 (before any training): prep also drops answers that start by commenting on the cut itself (incomplete, typo, unfinished, truncated, cut off, missing word), about 1% of rows.

Amendment 2 (before any training): the quoted text in the question is the last 10 words but at most 24 tokens. Without the cap, languages without spaces quoted the whole passage and overflowed. Answers already made with an unchanged quote were kept, the rest redone.

Actual sizes: 174,772 cuts, 11,179 dropped (8,715 answers over 48 tokens, 2,217 opening with a comment, 247 other) -> 163,593 rows in every o12 arm, mean 15.5 tokens. SHOTS AR 162,400 pairs, 317 steps (o10: 338); SCR ARs 974,400 pairs, 1,903 steps; reader about 254 steps (o10: 271). So o12 arms see about 6% fewer pairs than o10's.
Start values, held-out cosine: released AR on SHOTS text .775 (o10: ASKL text .742, next words .842); from-scratch ARs .000 and .005, as they should be.

## Result 1 (1 Jan 14:20Z): readers before RL, WSB association_hard, 8 blind Sonnet judges (sonnet_judge_readers.json)
NEXT 62 [48, 74], SHOTS 54 [40, 68], ASKL 48 [34, 62], control 4. Primary contrast SHOTS - ASKL = +6 [-6, +18]: right direction, not established. SHOTS - NEXT = -8 [-20, +4].
Readouts: task words 44% (ASKL 71, NEXT 32), prompt content words covered 26% (15, 26), words per item 1,099 (703, 1,040).
Judge 00 returned no quotes, which explains most of the 19 unverified quotes. o12 saw about 6% fewer pairs than o10.

## Result 2 (1 Jan 18:15Z): after 150 RL steps, WSB association_hard, 15 blind Sonnet judges, all quotes verified (sonnet_judge_rl.json)
SHOTS 78 [66, 90], SHOTS_kl0.1 76 [64, 88], NEXT 78 [66, 88], ASKL 66 [52, 78], control 0.
Second contrast SHOTS - NEXT = 0 [-10, +10]: not above next words, so the pre-set bar is not met; a tie. SHOTS - ASKL = +12 [+2, +24] after RL. SHOTS_kl0.1 - ASKL = +10 [0, +20].
327 items: SHOTS_kl0.1 38.6 all / 17.2 hard / 47.3 one / 80.2 of 16; minus NEXT +3.4 [1.7, 5.3] / +6.1 [3.1, 9.6] / +0.5 [-1.6, 2.7] / +6.5 [4.0, 9.2]. SHOTS (KL .005) pending.
Words per WSB item: SHOTS 2,730, SHOTS_kl0.1 1,484, NEXT 3,270, ASKL 2,370.

Amendment 3 (2 Jan, after Result 2, before these runs): next words with the stronger pull (NEXT_kl0.1, seeds 0 and 1) and a second RL seed of SHOTS_kl0.1. Question fixed in advance: is SHOTS_kl0.1 better than NEXT_kl0.1 on the 327 items (first 10 words, all and hard) and at least level on WSB association? Same readers as before, so the seeds cover RL only, not the reader or the AR.

## Result 3 (2 Jan 00:18Z): reconstructor from scratch, 15 blind Sonnet judges, all quotes verified (sonnet_judge_scratch.json)
WSB association: RL150 SHOTS_SCR 54 [40, 68], RL150 NEXT_SCR 52 [38, 66], readers INV SHOTS_SCR 46 [32, 60], INV NEXT_SCR 48 [34, 62], control 0.
Third contrast SHOTS_SCR - NEXT_SCR after RL = +2 [-6, +12]: a tie, not above next words.
327 items after RL: SHOTS_SCR 37.2 all / 15.6 hard / 45.0 one / 68.8 of 16; NEXT_SCR 26.2 / 5.6 / 34.2 / 68.4. Difference +11.0 [8.5, 13.5] / +10.0 [6.7, 13.5] / +10.8 [8.2, 13.5] / +0.4 [-3.1, 3.8].
SHOTS with the released AR (KL .005), 327 items after RL: 38.4 / 12.0 / 50.9 / 75.3; minus NEXT +3.2 [1.3, 5.1] / +1.0 [-1.9, 4.5] / +4.1 [2.0, 6.4] / +1.6 [-0.8, 4.2].
Held-out AR cosine: SHOTS_SCR .789, NEXT_SCR .812, SHOTS (released AR fine-tuned) .810.
Verdict on the pre-set bar: SHOTS is not above NEXT on WSB after RL with either AR. The gain is on the 327 items.

## Result 4 (2 Jan): what each AR rewards, 1,500 held-out activations (cross.py)
Share where the true next words score above the per-token answer (all layers / 32-59): released 88 / 91, NEXT 92 / 93, SHOTS (released AR fine-tuned) 78 / 80, SHOTS_SCR 43 / 45, NEXT_SCR 88 / 91.
Mean reward of next words vs answer: released .214 / .023, SHOTS .224 / .125, SHOTS_SCR .064 / .069. So fine-tuning the released AR does not remove its preference for next words; training from scratch on the answers does, at the cost of a much weaker AR.

## Result 5 (2 Jan 03:50Z): the stronger pull on both, two RL seeds each, 327 items (WSB round o12e pending)
First 10 words all / hard / one / of 16: SHOTS_kl0.1 38.6 / 17.2 / 47.3 / 80.2 and seed 1 40.3 / 20.6 / 49.1 / 81.9; NEXT_kl0.1 31.1 / 7.5 / 33.7 / 71.0 and seed 1 31.5 / 7.9 / 35.0 / 71.6.
SHOTS - NEXT, seeds averaged: +8.1 [6.4, 9.9] / +11.2 [8.2, 14.5] / +13.8 [12.0, 15.7] / +9.8 [7.4, 12.3]. Intervals cover items only; the seeds cover RL only.
The pull hurts next words: NEXT_kl0.1 - NEXT = -3.9 [-5.2, -2.7] / -3.3 / -12.4 / -2.4.
Old question with the same pull (ASKL_kl0.1, o10): 41.1 / 21.1 / 45.2 / 76.4, so the new question is not better than the old one on first 10 words here.

## Result 6 (2 Jan): stronger pull on both, WSB association, 15 blind Sonnet judges, all quotes verified (sonnet_judge_pull.json, wsb_pooled.json)
SHOTS_kl0.1 76 [64, 88] and seed 1 70 [58, 82]; NEXT_kl0.1 58 [44, 72] and seed 1 64 [50, 76]; control 0.
Seeds averaged: SHOTS 73 [62, 84], NEXT 61 [48, 73], difference +12 [3, 22] (bootstrap over questions; seeds cover RL only). Amendment 3's question: yes on both tests.
But the stronger pull costs next words: against NEXT at its normal pull (78, judged in round o12c) SHOTS_kl0.1 is -5 [-14, +4]. Best against best, WSB is level within noise and the 327 items favour SHOTS (39.4 / 18.9 / 81.0 of 16 against 35.2 / 11.1 / 73.7).
Words per WSB question: SHOTS_kl0.1 1,484 and 1,502; NEXT_kl0.1 1,352 and 1,366; NEXT 3,270.

## Conclusion
1. Same training, same pull: asking about the current token beats next words on both tests (two RL seeds).
2. Each at its best pull: level on WSB, better on the 327 items, in less than half the words.
3. The pre-set bar (above NEXT on WSB at the released pull) was not met with either AR.
4. Old question vs new: level on first 10 words of the 327 items; the new one is ahead on WSB after RL (78 against 66, +12 [2, 24]).
Limits: one reader and one AR per arm; 50 WSB questions; Sonnet judges; the NEXT and ASKL arms come from o10 with about 6% more pairs; the 327 items have been scored many times.
