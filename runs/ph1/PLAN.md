# ph1: position-specific A-lens (experiment 3)

Written 2026-12-02. Prepared on the hub. Nothing has run on a GPU.

Revision 1 (2026-12-02, before any data): the decoy question q8 is removed from consideration at the user's request. The question is now the plain "unstated word" question U of the A-lens U (CE 98k). References are A-lens U and J++ + A-lens U only.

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
| Question | U, the plain "unstated word" question of the A-lens U (CE 98k): `scripts/ask5/ask5_collect.W`, 3 wordings, chat few-shot, prompt built by `q2_qs.prompt` (selftest 3: identical to `ask5_collect.build`). Truncation slots use `decode(ids[:p+1])`; the full slot uses the stored passage text |
| Full slot | reuses the stored U answer states, `.hf27/ask5/Y_9b_w{k}.pt` (rows 0..30,499) + `.hf27/w9/9b_new/Ys_w{k}.pt` (rows 30,500..99,999), the A-lens U training data. Checked by cosine on 64 recomputed rows (mean > 0.98 or the run stops) |
| Target space | **answer logits**. The CE fit compares softmax(τ·unembed(unit(map h))) with a top-10 answer distribution, so the answer logits are centred |
| Centred target (ph1c) | T_p = mean over kept wordings of unit(Y). z_p = W_U(γ·(T_p − mean_q T_q)), q over the passage's valid slots (≥ 3). Target = softmax over the top-10 kept tokens of z_p. z is linear in T, so this is identical to centring the answer states |
| Control (ph1u) | the same rows and rule without centring. It separates "more positions" from "centring" |
| Fit | ridge init on T_c (penalty chosen by val KL), then the d2/w9 lin_ce loss and optimiser (Adam, batch 256, early stop on val KL) |
| Split | val = passages 0..999. test = 1000..1999, never used. train = 2000+ |
| Lens | `auto/candidates/ph1_alens.py` with PH1_MAP and ALENS_BASE=none\|JPP. λ comes from the frozen alens search under f4 |

## Evaluation

| What | Tool | Arms |
|---|---|---|
| dev f4, probes v1, probes v2, d2 theme statistic | `scripts/d2/d2_dump.sh` → `scripts/d2/d2_table.py` → `runs/ph1/table_9b.md` | ph1c, ph1u, each alone and with J++. References already dumped: J++, A-lens U, J++ + A-lens U (the `d2_table.py` default refs, so no `--refs`) |
| position statistics (val passages) | `scripts/ph1/ph1_eval.py` → `runs/ph1/pos_stats_9b.{md,json}` | J++; U, ph1c, ph1u, each alone, with J++ (λ 0.5 or 1), and with **read-time centring** (`:rc`, the current fix) |

Position statistics:
- **theme**: share of truncation slots whose top-10 contains the passage theme.
- **crowd**: share of top-10 slots taken by the passage's 10 most frequent tokens.
- **spec**: share of the centred target's top-5 found in the top-10.
- **ans**: the same share for the uncentred target.

The key comparison is ph1c (one activation) against U:rc and J++ + U:rc (whole prompt). ph1u is the uncentred control (same rows, no centring).

## WorkspaceBench (27B): written, not run

`scripts/ph1/ph1_wsb27.sh` needs no new collection.
- `ph1_from_w27.py` takes the w27 chat data: 20k passages, slots mid0, mid1 and full.
- U answers, 3 wordings: `.hf27/w27/chat/YM_w{k}.pt` at mid0/mid1; `.hf27/ask5/Y_27b_w{k}.pt` + `.hf27/w27/ynew/Y_w{k}.pt` for the full passage (the data behind `targets_u.pt`).
- Per-wording states exist, so 27B uses the same per-wording rule as 9B (the earlier q8 version had only wording-averaged states).
- It then runs the same targets and fit at layers 24..56.
- Readouts use `scripts/w27/ro.sh` + `w27_alens.py`, for arms jpp_ph1c, jpp_ph1u and jpp_ph1c_rc.

## GPU time (one H100)

Rates are from `.hf27/w9/9b_new/timing.json`: full-passage U prompts, 3 × 69.5k in 747 s, about 280 per second. U prompts are shorter than the q8 prompts (about 130 per second), so collection halves.

| Step | Estimate |
|---|---|
| setup + model download | 15 min |
| selftest | 2 min |
| collect: X ≈ 2 min; 600k U truncation prompts | 40 min |
| targets | 5 min |
| fits (2 targets × 7 layers) | 30 min |
| position statistics | 5 min |
| 4 qual dumps | 40 min |
| **total** | **about 2.3 h** (`PH1_N=20000`: about 1.5 h). Before revision 1 (q8): about 3 h |

## Launch

```
fleet run <pod> ph1 --cd /workspace/o-lens-improvement -- "bash scripts/ph1/ph1_launch.sh"
```

The log is at `/workspace/.fleet/jobs/<pod>/ph1.log`. The run is resumable.

## Hub smoke tests

Re-run 2026-12-02 after revision 1 (U question), CPU, tiny random Qwen3.5-architecture model `.hf27/ph1/tiny_qwen35` (`make_tiny.py`) with the real tokenizer. Logs: `.hf27/ph1/smoke_u.log`, `.hf27/ph1/smoke_u2.log`.
- selftest: invariants 1 and 2 at cosine 1.00000; selftest 3, `u_prompt` equals `ask5_collect.build(chat)` for all 3 wordings.
- collect: 40 passages, once without reuse and once with `--reuse_full` from a 2-part file split at row 25 (tests the part concatenation). Reuse check cosine 1.0000; reused vs recomputed states max difference 4e-6.
- targets (tiny: `--val 0,10 --test 10,12` so there are train rows): centred top-1 equals the full slot's top-1 in 1.4% of slots, against 66.4% uncentred.
- fit c and u, eval: run; arms U, ph1c, ph1u, with J++ and `:rc`. No q8 arm.
- `ph1_from_w27.py --limit 50` on real 27B rows: full slot vs `targets_u.pt` T cosine mean 0.9996, mids vs `targets_mid.pt` T 0.9996 (below 1 only where the junk rule drops a wording).
- `load_full_u` on the real 9B files: rows 30,490..30,509 cross the part boundary, all non-zero; rows past 99,999 assert.

These test the mechanics only. The numbers are meaningless.
