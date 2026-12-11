# Task 4 SPEC: probability targets (fixed before any benchmark scoring)

Plan: /workspace/fleet/projects/o-lens/PLAN_task4_probability_targets.md. Code: scripts/t4/ (t4_fit.py, t4_collect33.py).
Model Qwen3.5-9B, read layers 4..28 step 4. Lenses: .hf27/t4/lenses/9b/. Fit logs: runs/t4/fits/.

## Fit
- A d x d map per layer (+ constant for the ridge start), read through the model's final norm + unembedding, times a learned output temperature.
- Loss: KL(target || lens softmax over the WHOLE vocabulary) (= cross-entropy minus target entropy), batches of 256.
- Adam, Task 1 numerics (lr 3e-3 x std(start W), eval every 50 steps, patience 6, max 3,000 steps), early stopping on validation rows.
- Data, ids, validation rule: Task 1 (runs/x1/ids_train_9b.json; validation = min(20% of n, 2,000) examples, by example, seed 0).
- Starts: `ridge` = Task 1's ridge stage (penalty chosen by validation KL against Task 1's top-10 target, same for every form);
  `jpp` = the released J++ matrix, no constant (b = 0, not trained).
- `--prox λ`: adds λ ||W - W_start||²_F / ||W_start||²_F; early stopping on validation KL + that term.

## Targets
| form | target |
|---|---|
| none | full distribution softmax(z/T) |
| tokens | f4 token rule (no letter/digit, special/added, "@", "&", "<", ">") removed, renormalised |
| words | tokens, then each scorer word group (auto/filters.py group_ids_of) merged onto its most probable member in the row |
| top10 | tokens, top 10 kept, renormalised (Task 1 recipe at T = 1) |
- T = top1: one-hot on the top token the form allows (limit T -> 0).
- next_33: Task 1 stored only a word-masked top 50. New store (t4_collect33.py, .hf27/t4/9b/last4/, same chunks and rows):
  top 512 tokens of the UNMASKED mean over the token and the next 32 of the model's next-token distributions (T = 1).
  Temperature on next_33 = p^(1/T) on that support. Coverage of the top 512 is logged (limit: truncation, matters most at T = 4).

## Settings
| setting | input | target | starts |
|---|---|---|---|
| J-lens side | activation at a text token (last4 collection: last prefix token + 4 random earlier) | next_same (model's next-token distribution at the same token); next_33 (average over that token and the next 32) | jpp free; jpp + prox (λ below); ridge |
| A-lens side | same inputs (Task 1's A-lens recipe) | model's answer distribution after "Unstated word:" (asked) | ridge |

Prox weight λ: chosen ONCE on pool validation rows only (never benchmark items): sweep λ in {1, 10, 100, 1000, 10000} (smoke test: λ = 1 barely changes the drift) on next_same, form none, T = 1,
jpp start, n = all, layers 8, 16, 24; λ = the largest value that keeps >= 80% of the free fit's reduction of mean validation KL from the J++ start (the first-written rule, 'within 2% of the free fit', gives λ = 1, which drifts as far as the free fit: 0.31 vs 0.33). Chosen value: **λ = 100** (drift ||W-W0||/||W0|| = 0.07; runs/t4/prox_sweep.md).

Implementation note: fits run several configurations per process (scripts/t4/t4_fitm.py = t4_fit.py with --cfg), data read from the pod's RAM mirror /dev/shm/olens/x1 (identical files).
Smoke test: form top10, T = 1, ridge start, asked n = 1,024, layer 16 reproduces Task 1's map__asked__n1024__ce validation KL (6.8777 vs 6.8777).

## Experiments (data n = all = 96,991 examples, last4 inputs, unless said)
- (i) simple: form none, T = 1. A-lens side: n = all and n = 1,024 (Task 1's 'all' token collection at 1,024).
  J-lens side: {next_same, next_33} x {jpp free, jpp prox, ridge} at all. 8 fits.
- (ii) forms {none, tokens, words, top10} x read-time filter {none, f1 benchmark filter, f4 full filter}. Both settings
  (J-lens side: start jpp prox and jpp free, target next_same and next_33 — trimmed to jpp prox if time runs out; A-lens: ridge).
  Extra measures, no read-time filter: share of top-10 slots taken by junk tokens (fail the f4 token rule) and by repeated forms of
  a word already higher in the list (scorer groups); computed on the pool's validation rows (fit log).
- (iii) T in {0.25, 0.5, 1, 2, 4, top1} on forms none and tokens, both settings (J-lens side with the jpp prox start, next_same first).

## Scores
Task 1's rule: auto/evaluate.py through scripts/x1/x1_score.sh, held-out items, dev / test / pooled, top-10 primary, top-1 secondary,
mean over layers, per task; f4 and f1 runs (no filter = the f4 run's unfiltered CSV). Run names `t4_9b_<lens stem>`.
Paired bootstrap (x1_table.py diff) against the starting map (released J++ = x1_9b_ref_jpp; Task 1 ridge maps) and against Task 1's
top-10 recipe (map__asked__nall__ce, map__next_same__nall__ce, map__next_33__nall__ce).
Reference rows: A-lens 61.2 / 33.0; tuned lens 20.2 / 5.8; J++ 60.1 / 38.1; logit lens 33.5 (f4 pooled).
Off-benchmark: agreement on the pool's validation rows (fit log) and scripts/x1/x1_offbench.py where it applies.
Reading: 30 fixed items, scripts/x1/x1_reading_dump.py, batch t4, 6-8 lenses.

## Expectations (copied from the plan, written in advance)
- A-lens side: CE beat ridge on 9B; it removed junk first guesses; top-k and temperature sweeps were flat on dev; merging word forms did not help under the full filter.
- J-lens side: maps trained on next-token distributions from a J-lens start fell far below their start (45.6 -> 21.3) and became next-token predictors.
- So: (i) hurts the J-lens side unless held near J++; (ii) fit-time filtering closes most of the no-filter vs full-filter gap on the A-lens side, less on the J-lens side; (iii) small effects.

No verdict thresholds. Nothing is tuned on scored items.

## Amendment (11 Dec 00:55Z, before any next_33 lens is fitted or scored)
- The unmasked next_33 store collects at ~1 chunk of 500 pool ids per 5 min on the shared GPU (full store: ~14 h). next_33 fits therefore use
  **n = 16,384** (the first 16,384 training ids, last4 inputs; its chunks are collected first). Reference rows for next_33 become Task 1's
  map__next_33__n16384__{ridge,ce}. next_same and asked stay at n = all. The rest of the store keeps being collected; nothing else changes.
- J++ start rows are the released J++ (x1_9b_ref_jpp). Scoring uses the coordinator's load-once batch scorer (verified identical to auto/evaluate.py);
  run names `t4_9b_<lens file stem>`.
