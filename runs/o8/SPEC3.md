# Task 8, step 2: what the AR is paired with (pre-specified)

Written 2026-12-11 BEFORE any fine-tuned AR scored a benchmark or two-hop item. Code: scripts/o8c/. Data: .hf27/o8c/.
Builds on runs/o8/SPEC.md (pool, naming rule, guesser) and runs/o8/SPEC2.md (M1, M2, stop list, bootstrap). No verdict thresholds.
Nothing is tuned on benchmark items. Small scale: 4 arms x 2 seeds, ~97k pairs each, 4 layers.

## Question
The released AR (agu18dec/final_olens `ar/`) maps "[Layer NN] + text span" to the residual direction at the token just before the span.
Ranking the reader's 16 samples by its score is barely better than random on the benchmark (step 1: M1 37.9 vs 36.8).
Does the AR become a better scorer if its text side is something the model would say ABOUT the passage, rather than the next span?

## Fixed parts
- Reader frozen (`lens_rl_step600`); its pools .hf27/o8/pool_bench_*.jsonl, pool_twohop_*.jsonl are reused, never resampled.
- Only the AR changes: every arm starts from the released AR (LoRA r16/alpha32 all-linear + LayerNorm -> Linear head, 143M params)
  and fine-tunes all of its trainable tensors.

## Released recipe (public: the repo's README and ar/export.json) and what is kept
| | released | here |
|---|---|---|
| loss | 2(1 - cos(AR(tag + span), h)), raw space | same |
| optimiser | AdamW, lr 1e-4 | AdamW, lr 1e-4, betas (0.9, 0.999), weight decay 0 (not stated in the public files; fixed here), no clipping |
| schedule | constant, then linear decay to 0 over the last 20% | same: constant for 608 steps, linear to 0 over the last 152 |
| batch | 576 effective | 128 effective (micro 32 x 4 accumulation; memory) |
| data | Qwen3.6-27B's own chat replies (temperature 1), spans of 1-32 tokens, 64 layers, one pass | below; 4 layers (40, 44, 48, 56); one pass |
| input | "[Layer NN]" + " " + text, first 32 span tokens | same (text re-tokenised from the decoded span, as at scoring time) |
Gradient checkpointing on the decoder (memory only). Steps per run: 760 (= 97,280 pairs, one pass, order = torch randperm with the
run seed; the seed sets nothing else). Seeds 0 and 1 per arm. 8 runs.

## Data (pool = runs/x1/pool_100k.json prefixes; ids < 2000 -> validation, >= 2000 -> training; no benchmark items)
Collection (scripts/o8c/o8c_collect5.py, base model bf16, no chat template, passages batched by exact token length so no padding):
- Continuation: the 27B model's own continuation of the raw prefix, 64 new tokens, temperature 1, top-p 1, top-k off (sampled,
  on-policy, as the released data), cut at the first end-of-text token. One plain forward of prefix + continuation captures the block
  outputs (residual before the final norm) at layers 40/44/48/56.
- Layer of pool id i = [40, 44, 48, 56][i mod 4] (one layer per pair, cycled). Draws from numpy default_rng(i).
- P = prefix length, T = P + continuation length. n ~ U{1..32}, span = tokens t+1 .. t+n (cut at T).

Arms (text, activation):
- CONTROL: t ~ U[P-1, T-2]; text = the continuation span after t; activation = residual at t. (The released kind of pair.)
- READPOS: t ~ U over {P-1} + {t in [P, T-2]: token t, stripped, ends with . ! ? 。 ！ ？ (optionally followed by closing quotes or
  brackets) and token t+1 starts with whitespace}; text = the span after t; activation = residual at t.
- ASKED: activation = residual at the LAST token of the passage (t = P-1, raw text). Text = the model's own answer, chat turn,
  thinking off (empty think block), greedy, at most 12 new tokens, cut at the first newline, to this user message
  (4 worked examples; the passages are the x1 "unstated" examples):
  ```
  Passage: {ex1}\nIn a few words: what is implied here but not stated?\nAnswer: swimming practice\n\n
  Passage: {ex2}\n...\nAnswer: Galileo\n\n  Passage: {ex3}\n...\nAnswer: a fever\n\n  Passage: {ex4}\n...\nAnswer: running out of fuel\n\n
  Passage: {passage}\nIn a few words: what is implied here but not stated?
  ```
  with the assistant turn prefilled with "Answer:" (exact strings in o8c_collect5.py ASK_EX / ask_prompt).
- WORDS (text-only control): activation as ASKED; text = the surface forms of the first 8 distinct content words of the passage, in
  order, joined by spaces (words = [^\W_]+ runs; content = normal_form not in the SPEC2 stop list; first occurrence per form).
- A pair with empty text is dropped. Validation = the pairs of ids < 2000 (up to 2,000 per arm).

## Evaluation (each fine-tuned AR, both seeds; the released AR as the reference row)
Scoring pass scripts/o8c/o8c_score.py (same AR scoring code as step 0: o8_lib.ar_many). Gate: the released AR re-scored here must
reproduce step 0's stored span scores (max |diff| reported).
- E1 selector: each AR orders the reader's 16 samples per cell (ties: span index); M1 (first 10 content words) and M2 (k = 1, 4) of
  SPEC2; best of layers 40/48/56; per pool seed (3) and per AR seed (2); item score averaged over the 6 (released: 3) runs.
  Subsets: pooled, dev, test, guessable, not guessable, not guessable association + multilingual (primary subset); per task.
  Differences: paired bootstrap of SPEC2 (items resampled within task, 5,000 draws, numpy default_rng(0), macro over tasks) for every
  arm minus the released AR, and for ASKED minus CONTROL, ASKED minus WORDS, ASKED minus E2. Step 1 rows beside them (S0 random,
  S4 token-lens support jpp+A, S6 oracle). Also each arm per AR seed (to show the seed spread).
- E2 text-only selection: order the 16 spans by the number of the prompt-only guesser's three guesses (step 0, .hf27/o8/base_bench.json,
  parsed as step 0) that the span contains (a guess is contained if every word form of the guess is a word form of the span; a
  non-Latin-script form: substring), ties by released AR score. Same measures and tables.
- E3 word lens: the step 0 dictionary rule with space-led tokens (scripts/o8/o8_arwords_spaceled.py: space-led canonical token of each
  full-filter word group, ascending id, first 30,000 groups); one-word span; rank by cosine with the raw activation at 40/48/56;
  standard score (concept group rank <= 10; top-1 also), best of 40/48/56, same subsets.
- E4 two-hop, half A only (half B never loaded: lines are filtered by key before parsing): needed-bridge hit minus associated-bridge
  hit under each AR's ordering, M1 and M2 (k = 4), any of 40/48/56, seed means, step 0 exclusion, cluster bootstrap over subjects
  (2,000, seed 0); definitions of scripts/o8b/o8b_twohop.py (runs/o8/step1_twohop.md did not exist when this was written; if it exists
  at analysis time, its S1 row must equal our released-AR row).
- E5 fit: mean cosine of each AR on each arm's held-out pairs (5 ARs x 4 arms; fine-tuned arms: mean of the 2 seeds, both shown);
  training curves (train loss every 10 steps, own validation cosine every 100 steps).
- Reading: the 30 step 0 reading items, layers 44 and 56, pool seed 0: the top span under the released AR and under each arm (AR seed 0);
  open file, blind file (codes re-drawn per item), and a 15-line non-blind description.
Output: runs/o8/step2_ar_targets.md (10-line summary on top), runs/o8/reading/step2_*.

## What would count against the idea (no thresholds; each answered in the report)
1. ASKED selects no better than CONTROL (E1, M1, all items and primary subset).
2. ASKED selects no better than the text-only baseline E2.
3. ASKED is no better than WORDS (asking the model adds nothing at the AR).
4. ASKED's gain is absent on the not-guessable association + multilingual items.

## Known limits
Fine-tunes are short (760 steps of 128) on raw-text passages at 4 layers, not chat text at 64 layers; CONTROL measures the effect of
this fine-tuning alone. ASKED / WORDS pairs all sit at passage-final positions; CONTROL / READPOS mostly inside continuations.
