# ph1: position-specific A-lens (experiment 3)

Written 2026-12-02. Prepared on the hub. Nothing has run on a GPU.

## Goal

A lens that, from one activation h_p, prints only what is specific to position p. It replaces read-time centring, which needs the whole prompt.

## Method

Use the simplest version.

| | |
|---|---|
| Model | Qwen3.5-9B. Readout layers 4, 8, …, 28 |
| Passages | rows 0..49,999 of `runs/w9/prefixes_100k.json`, the same passages as every A-lens fit |
| Positions per passage | 4 truncations (one random token per equal-width bin of [3, n−2], seeded per row) plus the full passage. Up to 250k rows |
| Input | uncentred h_p: the output of block l at token p in one forward of the whole passage. By causality this equals the truncated passage's last token (selftest 1) |
| Question | q8, the decoy-example "unstated word", 3 wordings. The full slot reuses `.hf27/d2/9b/Y_q8_w*.pt`, checked by cosine on 64 rows |
| Target space | **answer logits**. The CE fit compares softmax(τ·unembed(unit(map h))) with a top-10 answer distribution, so the answer logits are centred |
| Centred target (ph1c) | T_p = mean over kept wordings of unit(Y). z_p = W_U(γ·(T_p − mean_q T_q)), q over the passage's valid slots (≥ 3). Target = softmax over the top-10 kept tokens of z_p. z is linear in T, so this is identical to centring the answer states |
| Control (ph1u) | the same rows and rule without centring. It separates "more positions" from "centring" |
| Fit | ridge init on T_c (penalty chosen by val KL), then the d2/w9 lin_ce loss and optimiser (Adam, batch 256, early stop on val KL) |
| Split | val = passages 0..999. test = 1000..1999, never used. train = 2000+ |
| Lens | `auto/candidates/ph1_alens.py` with PH1_MAP and ALENS_BASE=none\|JPP. λ comes from the frozen alens search under f4 |

## Evaluation

| What | Tool | Arms |
|---|---|---|
| dev f4, probes v1, probes v2, d2 theme statistic | `scripts/d2/d2_dump.sh` → `scripts/d2/d2_table.py` → `runs/ph1/table_9b.md` | ph1c, ph1u, each alone and with J++. References already dumped: A-lens U, decoy A-lens, J++, J++ + U, J++ + decoy |
| position statistics (val passages) | `scripts/ph1/ph1_eval.py` → `runs/ph1/pos_stats_9b.{md,json}` | J++; U, q8, ph1c, ph1u, each alone, with J++ (λ 0.5 or 1), and with **read-time centring** (`:rc`, the current fix) |

Position statistics:
- **theme**: share of truncation slots whose top-10 contains the passage theme.
- **crowd**: share of top-10 slots taken by the passage's 10 most frequent tokens.
- **spec**: share of the centred target's top-5 found in the top-10.
- **ans**: the same share for the uncentred target.

The key comparison is ph1c (one activation) against q8:rc and J++ + q8:rc (whole prompt).

## WorkspaceBench (27B): written, not run

`scripts/ph1/ph1_wsb27.sh` needs no new collection.
- `ph1_from_w27.py` takes the w27 chat data: 20k passages, slots mid0, mid1 and full.
- It then runs the same targets and fit at layers 24..56.
- Readouts use `scripts/w27/ro.sh` + `w27_alens.py`, for arms jpp_ph1c, jpp_ph1u and jpp_ph1c_rc.
- 27B caveat: only wording-averaged mid answers were stored, so the centring uses the averaged state.

## GPU time (one H100)

Rates are from `.hf27/w9/9b_new/timing.json` and the d2 q8 collection (100k prompts in about 13 min, about 130 per second).

| Step | Estimate |
|---|---|
| setup + model download | 15 min |
| selftest | 2 min |
| collect: X ≈ 2 min; 600k q8 truncation prompts | 80 min |
| targets | 5 min |
| fits (2 targets × 7 layers) | 30 min |
| position statistics | 5 min |
| 4 qual dumps | 40 min |
| **total** | **about 3 h** (`PH1_N=20000`: about 2 h) |

## Launch

```
fleet run <pod> ph1 --cd /workspace/o-lens-improvement -- "bash scripts/ph1/ph1_launch.sh"
```

The log is at `/workspace/.fleet/jobs/<pod>/ph1.log`. The run is resumable.

## Hub smoke tests

The tests used the tiny random Qwen3.5-architecture model, `.hf27/ph1/tiny_qwen35` from `make_tiny.py`, with the real tokenizer.
- collect: 40 passages.
- targets: centred top-1 equals the full slot's top-1 in 0.7% of slots, against 69.8% uncentred.
- fit, eval, selftest: both invariants hold, cosine 1.00000.
- `ph1_from_w27.py`: tested on 50 real 27B rows.

These test the mechanics only. The numbers are meaningless.
