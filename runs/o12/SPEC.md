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
