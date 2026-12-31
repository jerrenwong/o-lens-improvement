# o10: the released O-lens recipe, with asked answers in place of next words
Written 2026-12-30 before any o10 model was trained or scored. Follows the public model card and export.json files of agu18dec/final_olens.

Two full pipelines on the same conversations, cuts, layers, order and steps. Only the TEXT paired with an activation differs:
- **NEXT**: the reply's next 1-32 tokens after the cut (length uniform), as released.
- **ASK**: the model's answer when stopped at the cut and asked (wording v3 of o9 unless the chat pilot shows it fails).

| stage | released | here |
|---|---|---|
| data | Qwen3.6-27B replies (T=1, thinking off) to WildChat turns, split by hash of the first user turn | same source and split rule, new sample; far fewer |
| AR | from the base model, 118M pairs, lr 1e-4 | **starts from the released `ar/`** (both arms), true residual at the cut, all 64 layers, loss 2(1-cos), lr 1e-4, last 20% decay |
| reader (inverter) | **new LoRA**, AR-predicted vector -> text, 1.2M crops, lr 3e-4, cross-entropy | same, **new LoRA**, vectors predicted by that arm's own AR, fewer examples |
| RL | GRPO, true residuals, 8 activations x 64 samples, <=128 tokens, lr 5e-5, KL .005 to the inverter, reward = centred FVE through the frozen AR, 600 steps | same settings and reward with that arm's own AR, 150 steps first |

Deviation that matters: the AR is fine-tuned, not trained from zero (118M pairs are out of reach). The released AR already knows next words, so this favours NEXT.
Data splits by conversation: AR 50%, reader 40%, RL 5%, eval 5%.

## Scoring (fixed)
1. 327 J-lens items, as o9: concept in the first 10 content words (M1), one whole sample (k1), all 16 (k16); all items and the 99 hard ones; best of layers 40/48/56.
2. WorkspaceBench association_hard and poetry, blind Sonnet judges, as o9 round 1 (layers 40/44/48/56, one sample per position).
3. Own-AR and other-AR reconstruction (centred FVE) on held-out activations, for both arms.
Primary contrast: ASK minus NEXT after RL, association_hard. Secondary: each against the released RL600, whose AR saw ~150x more pairs; ASK after RL minus ASK before RL.
Reported whichever way it goes. The 327 items have been used many times: exploratory.
Counts against the idea: ASK not above NEXT on association_hard after RL, or RL making ASK worse.

## Settled from the pilot (58 chat cuts, read by hand, before any training)
Question wording v3. The alternative v4 mostly repeated the next words. Rows whose answer is empty, has no letter/digit, or did not finish in 24 tokens are dropped from BOTH arms.
60,000 conversations, up to 4 cuts each.

## Amendment, before any training (2026-12-30 ~22:45Z)
The authors' span-length ablation (`olens-ablations`, section 12) shows 1-token training spans wreck the lens (16.4 vs 57.4 for 128). Asked answers average ~2 words, so length would be confounded. Three arms:
- **NEXT**: next 1-32 tokens.
- **ASKL** (new primary, length-matched): asked for a comma-separated list of up to five unstated ideas, most important first (wording l3, pilot mean 15.7 tokens vs ~16.5 for NEXT).
- **ASKS**: the short asked answer (v3).
Primary contrast: ASKL minus NEXT after RL on association_hard. ASKS minus NEXT is secondary. Rows with a junk answer in either asked arm are dropped from all arms.
Each cut is used at 4 random layers of 64. AR: ~480k pairs, batch 512. Reader: ~384k pairs, batch 1,024. RL reward (c^2-|mu|^2)/(1-|mu|^2).

## Actual sizes, fixed before scoring (2026-12-31 00:25Z)
174,772 cuts (collection aimed for ~240k: 31k cuts missed relabelling because of volume lag, 13.5k dropped as junk). AR: 173,452 pairs (2 layers per cut), 338 steps. Reader: ~278k pairs, ~271 steps of 1,024. RL: 150 steps.
WorkspaceBench readouts for every o10 lens and for the released RL150, RL600 and inverter use one decoding: up to 128 tokens, template tokens banned, NO minimum length. The released settings force 24 tokens, which would push the asked arms past their natural end.
Same-length reference: released RL150.

## Added 2026-12-31 06:45Z, after the pre-RL readers were scored and before any post-RL score
RL pulls both asked arms back to next-word text. Cause checked on 1,500 held-out activations: each arm's AR, asked ones included, gives the true next words a higher reward than the true asked answer on 85-97% of activations (ASKL's own AR: next words .174, asked list .085, someone else's list -.038).
Extra, exploratory arm: ASKL RL with KL .1 instead of .005 (ASKL_kl0.1), all else equal. It was chosen after seeing the drift, so it is not a pre-registered comparison. The planned runs continue unchanged.
