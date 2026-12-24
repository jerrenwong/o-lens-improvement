# st2_27b: removing the lens direction of the needed bridge, on Qwen3.6-27B. Rules fixed before any ablation run

Written 2026-12-24, after the verification by generation (`verify.md`) and before any ablation on this model. Question: does the 9B result (`runs/st2/results_ablate.md`, `results_ablate2.md`) hold on a second model? A code check was started too early at 20:05Z and stopped while the model was loading; no ablation ran.

## Units
- `probes/twohop_pairs_v3_27b.json`: 928 kept pairs, 856 strict. **Units = the 250 strict pairs with the lowest ids** (tp3-0345 and below), both prompts: 500 prompts, 250 subjects; 462 ask for a first letter, 38 for a capital. All read once. Nothing is tuned and there is no dev half.
- The lowest ids are nearly all landmarks (231 of 250 pairs). No chemical symbols are among them, while the 9B fact prompts were nearly all chemical symbols.
- **Prompt format v2** (three solved lines of other pairs before the prompt), the 27B choice of `runs/o8/fmt_choice_27b.json`. The 9B runs used v1 ("Fact: "). In v2 the model writes the answer directly after the prompt, in v1 often after a quote mark.

## Intervention
- At the outputs of blocks **32, 40, 48 and 56** (of 64) together: h <- h - (h . d) d. This is 50 / 62.5 / 75 / 87.5% of the depth, the same as 16 / 20 / 24 / 28 of 32 on the 9B. The J++ file has layers 0 to 62.
- d_L = unit(M_L^T (w * mean u)): u the unembedding rows of the bridge's scorable tokens, w the weights of the final norm. **J++**: M_L = the released 27B J++ matrix (`artifacts/baselines/jpp27b_released.pt`). **LOGIT**: M = identity.
- **P_span**: every token from the descriptor's last token to the end of the prompt, and every generated token. The three solved lines are not touched. **P_last**: the prompt's last token only.

## Arms
**OWN** the needed bridge; **OTHER** the pair's other bridge; **DECOY** an unrelated bridge of the same type (rule of st2, taken from the kept 27B pairs; prompts without one are left out of this arm; a decoy can occur in the solved lines, which is counted); **RANDOM** one random unit direction per prompt and layer, seed 0, the same for both lenses.

## Outcome
**KEEP**: greedy, 6 new tokens, the model still gives its own answer (matcher of the 9B run: first 3 tokens for letters, 6 for facts). Also shown: how often it gives the pair's other answer; change of log p of the own letter at the first new token (letter prompts).

## Contrasts
- **Confirmatory, one:** KEEP under OTHER minus KEEP under OWN, J++, P_span, pooled. 95% cluster bootstrap over subjects (2,000, seed 0).
- Descriptive, same intervals: letter and fact prompts apart; DECOY and RANDOM minus OWN; the same for LOGIT and for P_last; J++ minus LOGIT.
- **Second set, descriptive:** the same arms on the 250 lowest-id strict pairs of the v1 format (`probes/twohop_pairs_v3_27b_v1fmt.json`, 673 strict), the prompt format of the 9B. On the prompts that this set shares with the 9B runs, KEEP of both models side by side (J++, P_span).
- 8 examples: `random.Random(0).sample` of the 500 prompts.

## Gates, before the run
1. Code check of all arms on 10 strict pairs outside the units (the first after the 250).
2. On the units, without any lens direction: KEEP unablated about 100%; a zero direction leaves the generations identical; after removing a random direction |cos(h, d)| is about 0 (below 0.01, bf16 rounding).
If a gate fails, the code is repaired before the units are run.
