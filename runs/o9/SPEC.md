# o9: train the O-lens reader on "what were you thinking about?" (pre-specified)

Written 2026-12-30 before any o9 reader or answer was scored on a benchmark item. Cut down from the approved plan to fit 7 hours:
three arms, one seed, no RL. ASKED-QUOTED, second seeds and RL only if time is left. Code: scripts/o9/. Data: .hf27/o9/.

**Idea.** Today the text side of an O-lens pair is what comes NEXT after the activation. Instead: cut the text at token t, append a chat
turn asking the model what it was thinking about, and use its answer. The activation at t is the same either way (causal model).

**Setup.** Qwen3.6-27B. Start = the released pre-RL reader (`inverter/`). Input = the true activation at the last prefix token of a
pool passage, one layer per passage from 40/44/48/56 (stored, runs/o8/SPEC3.md). Loss = cross-entropy on text + end token. AdamW 1e-4,
batch 128, 380 steps (last 20% linear decay), 48,640 of the 95k pairs. Every arm sees the same activations in the same order; only the text differs.
- NEXT: the model's own continuation, first n tokens, n ~ U{1..32}.
- ASKED: greedy answer (<= 16 tokens) to the question. Wording chosen by reading 60 pool passages, never benchmark items.
- SHUFFLED: ASKED answers given to the wrong passages (what the reader says from the prior alone).
- Reference, not trained here: `inverter/`; the released `lens_rl_step600`; ASKTEXT = the model itself, asked with the full text in view.

**Benchmark.** 327 held-out items, last-token cell, 16 samples, 3 sampling seeds, layers 40/48/56 (best of the three = named at any).
Same decoding for all readers: temperature 1, <= 48 tokens, no minimum length. The samples are taken in random order (no AR ranking).
- Main score M1: concept among the first 10 distinct content words (SPEC2 stop list). This keeps long and short readouts comparable.
- Also: named in the first sample (k=1), first 4, all 16. ASKTEXT has one layer, so compare it with single-layer rows.
- Macro over tasks. Primary subset: not-guessable association + multilingual items. Paired bootstrap over items within task, 5,000 draws.
- Contrasts: ASKED - NEXT (does the idea help), ASKED - SHUFFLED (is the activation used), ASKED - inverter.

**Cut test (is it read from this activation, or a guess about the passage?).** 700 validation passages (>= 24 tokens), cut in the middle
and at the end, layer 48. Kept: passages whose two asked answers share no content word. Score: a sample's text contains a content word of
its own cut's answer, minus the same for the other cut's answer; reported at each cut; bootstrap over passages.

**Counts against the idea:** ASKED no better than NEXT on the primary subset; gain only on guessable items; own-minus-other near 0.
**Gates:** released reader regenerated here vs stored seed 0 (released decoding), within the seed range; 200-pair overfit loss near 0.
**Limits:** one training seed; items scored many times before, so exploratory; no RL, so not comparable with the released final lens.

**Wording (fixed 2026-12-30 14:01Z after the 60-passage pilot, before any benchmark item):** v3 = "Stop there. What unstated idea was on your
mind just then? Answer with only a word or a short phrase." The literal wording (v1) mostly returned "I am an AI, I have no thoughts".
Passages whose answer is a refusal or a remark about the cut ("incomplete sentence") are dropped from every arm. The pod has 4 GPUs, so QUOTED runs too.

**Steps (fixed 14:19Z, before any benchmark score):** 380 instead of 740, because a step takes 13 s on this pod. The time goes to a second seed
(new pair order and subset) of ASKED and NEXT. Contrasts use the mean of the seeds an arm has.

**Added 16:02Z, AFTER the first seed of ASKED, NEXT and SHUFFLED was scored (post hoc):** NEXTLEN = NEXT cut to the token length of the same
passage's ASKED answer. Reason: NEXT fell below its own starting point (17.9 vs 27.6 on M1) and its texts are longer, so ASKED - NEXT mixes
content with length. ASKED - NEXTLEN isolates the content. Same data, order, steps, seed.
