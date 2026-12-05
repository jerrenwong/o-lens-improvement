# mp1: multi-position A-lens at full scale (pre-registered)

Written 2026-12-05, before any mp1 data or evaluation number exists. Code: `scripts/mp1/`.

## Variants (no grid search)

| | rows | target |
|---|---|---|
| V0 | 98k x 1 (last token) | current A-lens U, `.hf27/w9/maps/E_9b_spec_lin_ce_98k.pt` (reference) |
| V1 | 50k x 5 | ph1u as it exists (`.hf27/ph1/maps/9b_ph1u.pt`) |
| V2 | ~98k x 5 | uncentred: T_p (as ph1u) |
| V3 | ~98k x 5 | half-centred: T_p - 0.5 x mean_q T_q |
| V4 | ~98k x 5 | fully centred: T_p - mean_q T_q (= ph1c recipe) |

- Rows: passages 0..99,999 of `runs/w9/prefixes_100k.json`; 4 truncation slots (ph1 rule, same seed) + full slot. Passages 0..49,999 reuse the ph1 collection; 50,000..99,999 are collected with the same code (`ph1_collect.py`, full slot reused from the stored U answers).
- Split as ph1: val = passages 0..999 (early stopping and ridge penalty only), **test = 1000..1999 (never used for fitting)**, train = 2000+.
- Fit: unchanged ph1 recipe (ridge init, CE refinement, early stop on val KL).
- V3 and V4 keep the ph1c validity rule (>= 3 valid slots).

## Lenses

- Each V alone: unit(V(h)).
- J++ + V: unit(J++ h) + lam unit(V(h)).
- Exploratory read-time arm: unit(J++ h) + unit(V2(h)) + unit(V4(h)).

## Anti-overfitting protocol

1. **Task-free measures first**, on the test passages 1000..1999 (never fitted on, never early-stopped on): per position type (trunc0..3, full) cross-entropy of each map-alone lens (its own fitted tau, full vocabulary) to the plain uncentred answer target; theme rate, crowd, spec (centred target top-5 recall), ans (uncentred target top-5 recall) = `ph1_eval.py` statistics, on the test split. Targets for spec/ans are the 98k mp1 targets (V4 / V2 rule).
2. **lambda**: primary numbers use fixed lambda = 1 for every J++ + V lens (both terms unit-normalised). The usual fit-split lambda search (frozen `alens.py` search under f4) is a secondary column. Every number states its lambda.
3. **Checks** (reported for every variant, not used to pick one): dev f4 top-10 / top-1 with a paired bootstrap (items, 2,000 resamples, seed 0) against J++ + V0 at the same lambda rule; probes v1 not-next /121 and v2 /150 with improved / worsened counts against J++ + V0 (same lambda rule).
4. **TwoHopFact** (items of `.hf27/twohop/items_9b.json`): split by `md5(bridge.strip().lower())`, first hex digit even = half A, odd = half B. Half A: pre-specified contrasts of `runs/twohop/SPEC.md` (P1, P2, S-b at last token and descriptor token, cluster bootstrap) for J++, V0..V4 alone, J++ + V0..V4 at lambda = 1, J++ + V2 + V4. Half B: not read, not scored. One command scores named lenses on half B once (`scripts/mp1/mp1_hop_halfB.sh`), for the orchestrator to run later. Note: the whole item set (both halves) was already scored in experiment 4 for J-lens, J++, U, J++ + U and ph1c; mp1 adds no new half-B readout.
5. **Replication on Qwen3.5-2B**: V0 (`.hf27/w9/maps/E_2b_spec_lin_ce_98k.pt`) and V2 (V4 if time) with the identical recipe (same passages, slots, split, fit), lambda = 1. Full-slot U answers reused from `.hf27/ask5/Y_2b_w{k}.pt` + `.hf27/w9/2b_new/Ys_w{k}.pt`. Report dev + probes v1/v2. Nothing is retuned on 2B.
6. The benchmark test split and the v4 prompts are never scored.

No verdict thresholds; no winner is chosen in this experiment.

## Outputs

`runs/mp1/{table_9b.md, table_2b.md, pos_stats_9b.md, pos_stats_2b.md, twohop_halfA.md}`; dumps in `runs/qual/9b`, `runs/qual/9b_v2`, `runs/qual/2b`, `runs/qual/2b_v2` with lens names starting "A-lens mp1".
