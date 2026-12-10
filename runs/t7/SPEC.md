# Task 7 SPEC: why is the A-lens so good? (fixed before any new benchmark scoring)

Lenses: A = trained A-lens `map__asked__nall__ce` (const on unless said); A98 = old A-lens (w9 98k); Jrel = released J++ (`ref__released_jpp`); Jour = `jpp_experts__next_all__n256`.
Scoring: `scripts/x1/x1_score.sh` (auto/evaluate.py, held-out, full filter f4; f1 only if time), run stems `t7_9b_*`, tables with `x1_table.py` (paired bootstrap, its defaults).
No verdict thresholds. Nothing chosen or tuned on benchmark items. Every number reported, whatever its direction.

## W1 where it wins and loses (existing runs, no GPU)  -- done before this SPEC, script scripts/t7/t7_w1.py
- Unit = (item, concept), hit = best rank over 7 layers <= 10. Counts both/only-A/only-J/neither per task; per-layer top-10 share; layers-in-top-10 per concept.
- Reading dump batch t7w1: 12 gained (A top 10, Jrel not) and 12 lost (reverse), item-level best rank, largest |log rank ratio|.

## W2 prior or input?
- Scores: A const on; A const off (`X1_CONST=0`; note b_file = b - m_x W, so "off" also drops the centring); constant-only lens (`map__asked__nall__const`); shuffled-answer lens (`map__asked__nall__ce_shuf`); Jrel + A's constant.
- Jrel + A const: out = h W_J^T + s_l b_A[l], s_l = median ||h W_J^T|| / median ||h W_A^T + b_A|| over pool validation ids 0..1999 (last prefix token) per layer, so the constant has the same relative weight it has inside the A-lens. Candidate file auto/candidates/t7_*.py or an INTERFACE lens file.
- Top-20 word groups (f4) of unembed(b_A[l]) at layers 12, 20, 24, 28.
- Missing variant files are fitted with the unchanged fitter recipe (n = all, last4 inputs) into .hf27/t7/lenses/9b/.

## W3 is asking the model needed?
- Two new maps, unchanged recipe (ridge c by val KL -> CE, n = all valid ids of ids_train_9b, last4 inputs, same validation rule), fitter copy scripts/t7/t7_fit_maps.py.
- Targets (no question, no model output), from runs/x1/pool_100k.json: (a) contwords = content tokens of cont_ids; (b) prefwords = content tokens of prefix_ids.
- Content token = passes f4 (auto/filters.py excluded_ids, artifacts/bench/qwen3.5-9b.pt) and its f4 word group is not among the 300 most frequent groups of the prefix tokens of training ids (fixed once, scripts/t7/t7_words.py).
- Distribution: uniform over up to 10 distinct content groups (one token each): continuation = first 10 in order, prefix = last 10 (nearest the read position). Example dropped from that fit if < 3.
- Ridge-stage target state (needed by the unchanged recipe): mean of the unit-RMS unembedding rows of those tokens. CE stage as recipe (KL to the uniform list).
- Score both, const on and off. Reading dump t7w3 on the 30 fixed items (runs/x1/reading_items.json) beside A.

## W4 what does it read?
- (a) Layer transfer, A and Jrel: read layer L with the map of layer L' for (L->L') in 24->20, 24->28, 20->24, 12->24 (other layers native; one run each, 8 runs). Reported: layer-L top-10 / top-1 share from the run's per-row ranks, beside the native layer-L share.
- (b) No benchmark: at layers 12, 20, 24, 28, effective rank (exp entropy of normalised squared SVs) and #SVs for 90% of squared norm, for A and Jrel; on pool val ids 0..1999 (last prefix token): cosine between outputs before final norm, overlap of f4 top-10 word groups, share of A-output variance (centred over passages) in the span of Jrel's top-256 left singular (output) directions, and the reverse. Script scripts/t7/t7_w4b.py.
- (c) Input subspace: A with input projected onto the top-256 / top-1024 right singular directions of Jrel per layer (W_A P_k); Jrel projected onto A's (4 runs). Constants as in each lens.

Outputs: runs/t7/results.md (10-line summary; one section per check ending with one sentence on what it says about why the A-lens works), runs/t7/reading_notes.md.
