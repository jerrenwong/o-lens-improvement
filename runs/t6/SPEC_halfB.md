# Task 6, half B: one-time confirmation, fixed before half B is read

Written 2026-12-24, before any lens read-out on half B of `probes/twohop_pairs_v1.json`. Half A was read on 10 Dec
(`results.md`). Half B is read once with everything unchanged from `SPEC.md`; nothing is chosen or tuned on it.

- **Data:** half B = 106 pairs, 212 two-hop prompts, 106 subjects (one pair per subject), 4 strict pairs. No subject is in both halves.
- **Unchanged from SPEC.md:** model (Qwen3.5-9B), lenses (`jpp`, `A`, `jpp+A` at weight 1, `jlens`), layers 4, 8, 12, 16, 20, 24, 28,
  read positions, scorable tokens, top-10 hit rule, top-1 next-token exclusion, roles (needed / associated), bootstrap
  (95%, 2,000 resamples of subjects, seed 0). Same scripts, selected with `T6_HALF=B`.

## Confirmatory statistics (four statistics x four lenses, all at the descriptor's last token)

| | statistic | origin |
|---|---|---|
| P1 | needed - associated within a prompt; hit at any of the 7 layers | SPEC.md, co-primary |
| P2 | same bridge, needed on its own prompt - associated on the other prompt; any layer | SPEC.md, co-primary |
| C3 | P1 counting only "distinctive" tokens (below) | finding I6, post hoc on half A |
| C4 | P1 at layer 28 alone | finding I4, read off the per-layer table of half A |

- P1 and P2 are the same number whenever no bridge is excluded (they pool the same four hits per pair), so they are not two independent confirmations.
- C3, exact definition (`t6_x.py` `split_tokens`, `t6_xanalyze.py` `xunits(kind="dist")`): for each multi-word person alias, drop titles
  (Lord, King, ...); the first remaining word is the given name, all later words are the rest. A scorable token is a FIRST-NAME token
  if it occurs in a given name and in no later word of any alias. DISTINCTIVE = every other scorable token: surnames, middle
  names, single-word names, and all tokens of city bridges (families `country`, `state`). So "surname only" is a short name for it.
  A prompt counts only if both bridges have a distinctive token. The top-1 exclusion uses the full scorable sets, as on half A.
- No correction for the 16 intervals; all 16 are reported.

## Descriptive only

Last-token position, per layer, top-5 exclusion, first-name tokens, shuffled and role-shuffled bridges, mention and named prompts,
families, pooled A + B (half A was already seen, and C3 and C4 were found on it, so pooled numbers are not a confirmation).
Strict pairs: 4 in half B (8 prompts), 6 pooled (12 prompts), below the 20-prompt minimum: not reported.

## Gate, before half B is read

Half A is read again on this pod (new software and GPU). Every rate behind P1, P2, C3 and C4 must match the 10 Dec value to within one
prompt; otherwise half B is not read. Half A numbers in the comparison table are the 10 Dec ones.
