# t5 reading notes (non-blind): 30 fixed items, raw vs centred (alpha 1, EARLIER)

Dump: `runs/x1/reading/t5.json`, `t5_open.md`, `t5_blind.md` (batch t5; candidate `auto/candidates/t5_centre_r30.py`).
Lenses: J++ raw, A-lens raw, J++ + A raw; the four arms centred at alpha 1.

## Counts over the 30 items

| lens | answer in the top 10 at its best layer | share of non-Latin tokens (CJK, Cyrillic, Hangul) in the full-filter lists | top-10 overlap with raw at L20 |
|---|---|---|---|
| J++ raw | 20/30 | 0.11 | |
| A-lens raw | 21/30 | 0.00 | |
| J++ + A raw | 20/30 | 0.01 | |
| arm 1: J++ centred | 12/30 | 0.24 | 0.13 |
| arm 2: A-lens centred | 14/30 | 0.20 | 0.10 |
| arm 3: J++ + A, A term centred | 20/30 | 0.11 | 0.41 |
| arm 4: J++ + A, both centred | 14/30 | 0.25 | 0.10 |

## What disappears
- **The answer, when the prompt has already been talking about it.**
  - typo-water ("She poured a glass of cold watre"): the A-lens raw list is drink, thirst, hydration, water, cold.
    After centring it is played, drained, 急, 跌, ate, hungry. The answer's rank goes from 1 to 15,599: "glass" and "cold" had already put the water theme in the mean.
  - Same pattern on association (dawn 29 -> 3,098 for J++; past 50 -> 984) and on poetry (sleep-deep 183 -> 10,600: "sleep", "slumber" and "dreamless" are in the earlier tokens).
- **The theme words**, as intended: memory, photo, sleep and dream leave the lists.
- **Readable function words** at mid layers (The, which, whose) mostly drop out of J++, but what replaces them is not content.

## What appears
- **Non-Latin tokens and junk.** Examples: 锰, 收藏本站, realDonaldTrump, TikTok, .wik, 网友评论, 第四百.
  - J++ centred at L24 is mostly junk on several items (underwater: Valk, Atlas, Raqqa, Flickr).
  - Read as: subtracting the context mean leaves a residual that points to rare, unrelated tokens, plus Chinese words close to the topic (潜水 "diving", 记忆 "memory", 深海 "deep sea").
- **Topic words in another language.** The A-lens centred keeps the topic but moves part of it into Chinese: diving / 潜水 / 井下; memory / 记忆.
- **A few real gains**, where the answer is NOT a theme of the earlier text: cia (J++ 243 -> 38; both centred 197 -> 32).

## By arm
- **Arm 3** (centre only the A term, keep J++ raw) changes least: overlap 0.41, answer at best layer 20/30 as raw, same non-Latin share as J++.
  - Its losses are on association and poetry (dawn 12 -> 44, blame-game 33 -> 556).
- **Arms 1, 2 and 4** replace about 90% of each list. Multihop month answers drop (January 2 -> 65 for J++, December 1 -> 28).
- **Multilingual** language names and **typo** answers mostly survive.
  - Reason: the language or the misspelled word is in the prompt, but the lenses still rank it first after the subtraction.
  - Exceptions on the A-lens: typo-water and typo-person (2 -> 767).
