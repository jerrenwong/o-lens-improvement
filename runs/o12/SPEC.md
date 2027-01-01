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
