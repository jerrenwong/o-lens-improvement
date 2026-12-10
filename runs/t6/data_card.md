# Data card: probes/twohop_pairs_v1.json (Task 6, crossed two-hop pairs)

| | |
|---|---|
| Source | `probes/twohop_pairs_v1_candidates.json` (457 pairs, written by a Fable agent, no model run; see its README) |
| Filter | generation on Qwen/Qwen3.5-9B, raw prompts, no chat template, greedy, 12 new tokens (`scripts/t6/t6_verify.py`, rules in `scripts/t6/t6_select.py`) |
| Rules | a. one-hop gives bridge (both sides); b. two-hop gives answer (both); c. no cross-answer; d. bridge first tokens informative and different |
| Matching | case-insensitive substring on any alias (as `scripts/th1/hop_readout.py`) |
| Kept | 3 pairs: half A 1, half B 2 (halves by md5 of the lower-cased subject, even first hex digit = A) |
| Fields added | `half`, `both_single`, per side `bridge_tok`, `bridge_single`, `bridge_nf`; `gen` (continuations of the 5 prompts, top-5 next tokens of each two-hop prompt, mention contains a bridge / answer) |
| Raw generations | `.hf27/t6/verify_gen.json` (all 457 pairs) |
| Status | Too small to use (see `runs/t6/verify.md`, diagnosis). Half B not read beyond the generation filter. |
