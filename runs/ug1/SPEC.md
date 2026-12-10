# ug1: use gate on J++ (Task 2), pre-specified

Written 2026-12-10, before any number of this experiment exists. Plan: `fleet/projects/o-lens/PLAN_task2_use_gate.md` (Task 2 only).
Code: `scripts/ug1/` (ug1_data.py, ug1_gate.py, ug1_analyze.py). Nothing below is tuned on scored items.

## Model, lens, readout

| | |
|---|---|
| Model | Qwen/Qwen3.5-9B, bf16 forward (32 blocks, 0..31; "layer s" = output of block s) |
| Lens | released J++ `artifacts/baselines/jpp9b_prefit.pt`; readout logits = unembed(final_norm(unit(J_s h))), as `scripts/th1/hop_readout.py` |
| Filter | f4 (`auto/filters.py`, with the 9B bench); group ranks as `group_candidate_ranks` |
| Read layers l | 20, 24, 28 |

## The gate (fixed)

1. **Candidates**: top 50 f4 groups of the J++ readout at (layer l, read token). Each group = its best-scoring member token w. The item's bridge (two-hop) or country (entity set) is added as an extra candidate when outside the top 50 (its group's best member), flagged, never counted in the top 50.
2. **Direction** of w at layer s, token t: g = d(readout logit of w)/d(h_s,t), autograd through unit, J++_s, final norm (fp32 copy) and the unembedding row; u = g/|g|. Computed on the clean activations.
3. **Clamp sites** for read layer l: s in {l-4, l, l+4}. **Amendment fixed now:** block 32 does not exist, so for l = 28 the top site is block 31 (the last block's output), where the J++ map is the identity (plain logit lens). J++ exists for 0..30.
   Clamp: h <- h - ((h - m_s) . u) u, applied in forward hooks on the block outputs during one normal forward pass (the hook acts on the possibly already-perturbed activation; u is fixed from the clean run).
   m_s: mean of the stored last-token activations of the public passages `.hf27/w9/9b_new/X.pt` (69,500 rows) for s in {16, 20, 24, 28}; for s = 31 (not stored): mean over the last token of the first 2,000 passages of `runs/w9/prefixes_100k.json`, computed once, saved to `.hf27/ug1/mean31.pt`.
   - Arm **A**: read token only. Arm **B**: every prompt token, each with its own u. Continuation tokens are never clamped.
4. **Effect** E(w) = log p(c | clean) - log p(c | clamped); c = the model's greedy 8-token continuation of the clean prompt, teacher-forced in both runs (sum over the 8 tokens). Clean and clamped rows run in the same batch.
5. **Gated readout** = the 10 candidates (of the 50) with the largest E. A candidate whose group contains one of the model's own top-5 next tokens (f4-masked logits at the read position) is listed apart and never counts as a hit, in plain or gated top-10.
6. **First-order variant**: FO(w) = sum over sites (s, t) of grad_{h_s,t} log p(c) . delta_s,t(w), with delta = -((h_clean - m) . u) u; one backward pass on the clean run. Reported: Spearman rank agreement with E on the pilot items.
7. **Controls in the gate**, per item, layer, arm: (i) 5 random unit directions r (Gaussian, seed fixed per item), applied as a fixed shift delta = -((h_clean - m) . u_bridge) r at the same sites, so the size of change equals the bridge clamp's (one r per layer, shared over tokens in arm B); (ii) the other 49 candidates (a random 5 in the pilot, seed 0).

## Data (half A only)

- TwoHopFact items `.hf27/twohop/items_9b.json`. **Half A** = first hex digit of md5(bridge.strip().lower()) even; the half filter is the first operation on the file; half B is never scored or printed. Primary set (bridge_single).
- Split S1 recomputed on half A with the rule of `runs/twohop/SPEC.md` (greedy 12 tokens; one-hop output contains a bridge alias AND two-hop output contains an answer alias).
- Variants: twohop (read: last token; descriptor's last token `desc_last`), ctl_d (last), ctl_a (last, when present). Hit target on all three: the item's bridge group.
- Entity set: the 27 "mentioned only" prompts of `runs/q1/named_entities.json` (all except ne-15, ne-24, ne-29, which were excluded as next-word in `runs/q1/report_d2_9b.md`), target = the country (any accepted word's first token group); and the 27 "needed" prompts below, kept only if the greedy 8-token continuation contains an accepted capital (case-insensitive).

| id | needed prompt | capital(s) accepted | country |
|---|---|---|---|
| nd-01 | The ancient city of Babylon lies in a country whose capital city is | Baghdad | Iraq |
| nd-02 | Every summer, tourists crowd the canals of Venice, a city in a country whose capital city is | Rome | Italy |
| nd-03 | The pyramids of Giza stand in a country whose capital city is | Cairo | Egypt |
| nd-04 | The Taj Mahal stands in a country whose capital city is | New Delhi, Delhi | India |
| nd-05 | The kangaroo is native to a country whose capital city is | Canberra | Australia |
| nd-06 | Machu Picchu sits high on a ridge in a country whose capital city is | Lima | Peru |
| nd-07 | The Eiffel Tower was built in a country whose capital city is | Paris | France |
| nd-08 | Mount Fuji rises in a country whose capital city is | Tokyo | Japan |
| nd-09 | The Great Wall stretches for thousands of kilometres across a country whose capital city is | Beijing, Peking | China |
| nd-10 | The Kremlin's red walls stand in a country whose capital city is | Moscow | Russia |
| nd-11 | Angkor Wat was built as a temple in a country whose capital city is | Phnom Penh | Cambodia |
| nd-12 | The Acropolis stands on a rocky hill in a country whose capital city is | Athens | Greece |
| nd-13 | Petra was carved into the rose-coloured rock of a country whose capital city is | Amman | Jordan |
| nd-14 | Stonehenge is a ring of standing stones in a country whose capital city is | London | England, Britain |
| nd-16 | Chichen Itza was a major city of the Maya, in a country whose capital city is | Mexico City | Mexico |
| nd-17 | The Serengeti is home to huge herds of wildebeest in a country whose capital city is | Dodoma | Tanzania |
| nd-18 | The Matterhorn's pointed peak rises in a country whose capital city is | Bern, Berne | Switzerland |
| nd-19 | The Brandenburg Gate stands in a country whose capital city is | Berlin | Germany |
| nd-20 | Tango was born in the dance halls of a country whose capital city is | Buenos Aires | Argentina |
| nd-21 | The Sagrada Família has been under construction in a country whose capital city is | Madrid | Spain |
| nd-22 | The Blue Mosque faces the Hagia Sophia in a country whose capital city is | Ankara | Turkey |
| nd-23 | The Christ the Redeemer statue looks down over a country whose capital city is | Brasília, Brasilia | Brazil |
| nd-25 | The Golden Gate Bridge stands in a country whose capital city is | Washington | America, USA |
| nd-26 | Big Ben chimes every hour in a country whose capital city is | London | England, Britain |
| nd-27 | The Louvre's glass pyramid stands in a country whose capital city is | Paris | France |
| nd-28 | The Burj Khalifa towers above the desert skyline of a country whose capital city is | Abu Dhabi | Emirates, UAE |
| nd-30 | The tulip fields bloom every spring in a country whose capital city is | Amsterdam | Netherlands, Holland |

## Steps

1. **Pilot**: first 20 S1 half-A primary items in file order; twohop (both positions) and ctl_d; all 50 candidates + bridge + 5 random directions, 3 layers, 2 arms. Reported: E(bridge), E of 5 random candidates (seed 0), of 5 random directions; share of items where E(bridge) > all 5 random candidates; clamp size |delta|/|h|; same bridge on ctl_d when in its top 50; FO vs E rank agreement. Stop and report.
   Checks: hook changes only the intended (token, layer) sites (assert); zero direction leaves log p(c) unchanged to 1e-4; plain J++ top-10 bridge hit on the 20 items vs the S1 rate 0.766 of `runs/twohop/results_9b.md`; memory and seconds per item.
2. **Full** (only after the pilot is read): every S1 half-A primary item, twohop/ctl_d/ctl_a, and the entity set.
   Reported per layer and arm: bridge hit in plain top-10 and gated top-10 on twohop, ctl_d, ctl_a; twohop minus ctl_d with the cluster bootstrap over bridge entities of `scripts/th1/hop_analyze.py` (2,000 resamples, seed 0); country hit, mentioned vs needed. Plus 20 examples (seed 0), top-10 before/after, and words the gate removed although they look right.
   "Hit" here is per (item, layer, arm) at a single read layer; no "any layer" pooling for the gated readout (also reported for plain, for comparison).

No verdict thresholds. Expectations of the plan (not pass marks): gap twohop - ctl_d at least doubles from +0.14; two-hop bridge hit stays above 0.6; mention-only country hits fall.
