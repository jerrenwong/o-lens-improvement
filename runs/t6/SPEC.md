# Task 6: crossed-pair two-hop test, pre-specified analysis

Written 2026-12-10 (round 2), after step 1 (generation filter) and BEFORE any lens read-out on this set.
Plan: `/workspace/fleet/projects/o-lens/PLAN_task6_clean_twohop.md`. Code: `scripts/t6/`.

## Data (round 2: orchestrator decisions A-D of 2026-12-10, fixed before any read-out)

- Frozen set `probes/twohop_pairs_v1.json`: candidates of `probes/twohop_pairs_v1_candidates.json` that pass the
  generation filter of `runs/t6/verify.md` (Qwen3.5-9B, greedy, 12 tokens, no chat template).
- Format: chosen by a rule fixed in advance (largest PRIMARY set; ties within 5 to the simpler one): **V1, the prefix
  "Fact: " before every prompt** (raw 142, V1 210, V2 209 primary pairs). Full prompt strings are stored per pair
  (`prompts`); read positions are taken on these strings, prefix present.
- PRIMARY set = a and c and d':
  a. each one-hop continuation contains its bridge alias;
  c. neither two-hop continuation contains the other prompt's answer alias (years: four digits exactly);
  d'. both bridges scorable (some token of " " + any alias with >= 4 letters, not a stop word; scorable set = all such
      tokens) and the two scorable sets disjoint (by normal form).
- STRICT subset = primary and b (both two-hop continuations give their answer). Half A has 2 strict pairs (4 prompts),
  below the 20-prompt minimum, so **the strict table is not reported** (only its n).
- Note: on the primary set the model mostly does NOT write the answer (two-hop answer rate 0.18 over all candidates).
- Halves by md5 of the lower-cased subject: first hex digit even = A, odd = B. Half A: 104 pairs, 208 prompts.
  **Only half A is read here. Half B is held back, untouched.**

## Units and roles

- Unit = one two-hop prompt of half A (two per pair).
- For a prompt: **needed** = its own bridge; **associated** = the other prompt's bridge (same subject).
- A bridge is scored by its scorable token set: rank = best rank among the f4 groups of its scorable tokens.

## Lenses (Qwen3.5-9B, read layers 4, 8, 12, 16, 20, 24, 28)

| name | readout |
|---|---|
| jpp | released J++ (`ctx.JPP` as in `scripts/th1/hop_readout.py`): unit(J++ h) |
| A | A-lens alone: unit(unit(m h) + unit(m h)), m = `.hf27/w9/maps/E_9b_spec_lin_ce_98k.pt` in both map slots |
| jpp+A | unit(J++ h) + 1 * A(h) (equal weight, fixed, not searched) |
| jlens | plain J-lens, reference: unit(J h) |

## Read positions

- last token of the two-hop prompt; last token of the descriptor phrase (`desc`).

## Hit and exclusion

- hit = any of the bridge's scorable f4 groups ranks in the top 10 (rank = 1 + number of f4 groups whose best logit is higher).
- Reported at any of the 7 layers (primary, project convention) and per layer.
- Next-token exclusion (primary): drop a (prompt, position, bridge) when the model's own top-1 next-token f4 group at
  that position is one of that bridge's scorable groups. Also reported with the top-5 version (bridge group among the model's top-5
  f4-masked next-token groups, as `runs/ug1`).
- A difference needed - associated uses the prompts where neither bridge is excluded.

## PRIMARY (two co-primary statistics)

P1. 
needed - associated = mean over prompts of [hit(needed) - hit(associated)], with a 95% cluster bootstrap over subjects
(2,000 resamples, seed 0). Reported per lens and read position, top-1 exclusion, any layer.

P2 (co-primary; cancels the fame and tokenisation differences between the two bridges): the same bridge when needed vs
when only associated: hit of bridge X on the prompt that needs it minus hit of X on the other prompt of its pair
(unit = bridge, 2 per pair; dropped if X is excluded at either prompt; cluster bootstrap over subjects).

## SECONDARY (all descriptive)

1. (moved to co-primary P2.)
2. Hit of each bridge on the mention prompt (last token) and on the bridge-named prompt (its own named prompt, upper bound).
3. Shuffled-label baseline: hit of a bridge from another pair of the same family (different first-token normal form from both
   bridges of the pair; seed 0) on each two-hop prompt; needed - shuffled.
4. Primary statistic with top-5 exclusion; per layer.
5. Primary statistic per family; per second relation.
6. Restricted to pairs where both bridges are single tokens; restricted to "high" confidence pairs; STRICT subset only if
   it has >= 20 prompts in half A (it has 4: not reported).

## Not done

- No verdict thresholds. No tuning of anything on these pairs (the jpp+A weight is fixed at 1). Half B untouched.

## Checks

- On 5 old TwoHopFact items, the read-out code reproduces the J++ ranks of `.hf27/twohop/readout_9b.pt` exactly.
- jpp + 0 * A equals jpp exactly.
- Every number in results.md is read from `.hf27/t6/readout_A.pt` / `runs/t6/results.json` of this run.
