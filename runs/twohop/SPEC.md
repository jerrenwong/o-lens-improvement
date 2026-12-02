# Two-hop bridge test (experiment 4): pre-specified analysis

Written 2026-12-02, before any real readout. Only tiny random-model smoke tests had been run.

**Amendment 1 (2026-12-02, before any data): decoy lenses removed at the user's request.** The decoy A-lens (q8) and J++ + q8 are dropped from the lens list. Nothing else changes. The original list is kept below, struck through.

Code: `scripts/th1/hop_{data,readout,analyze}.py`. Launch: `scripts/th1/hop_launch.sh`.

## Question

Does a lens read the bridge entity the model computes, beyond the surface text?
Example: "The author of the novel Animal Farm was born in the city of". The bridge is Orwell.

## Data

| | |
|---|---|
| Source | TwoHopFact (Yang et al. 2024, arXiv 2402.16837). HF `soheeyang/TwoHopFact`, rev `59a84cd`, CC-BY-4.0, 45,595 rows |
| Prompts | dataset columns only; we wrote none |
| Model | Qwen3.5-9B. Readout layers 4, 8, …, 28 |
| Primary set | bridge `" " + e2` is one token |
| Secondary set | multi-token bridge, scored by its first token (≥ 4 letters, not a stop word) |
| Static filters | bridge not in the prompt (any alias); bridge ≠ answer and not a word of any answer alias; descriptor is a token prefix; duplicate prompts dropped |
| Caps | ≤ 3 items per (category, bridge); ≤ 400 per category and set; seed 0 |
| Size (Qwen tokenizer, hub count) | 1,325 primary + 8,448 secondary. Recount on the pod with the 9B tokenizer |

## Prompt variants and read positions

| Variant | Column | Read at |
|---|---|---|
| two-hop | `r2(r1(e1)).prompt` | last token; descriptor's last token |
| (a) other descriptor | `r2(r1(e1')).prompt`: same template, different e1, different bridge | last token |
| (b) bridge named | `cot.r1(e1).prompt`: upper bound | last token |
| (c) shuffled labels | two-hop readout scored against B′. B′ is the bridge of another item in the same category with a different normal form | as two-hop |
| (d) other relation | `r2(r1'(e1)).prompt`: same e1, different first relation. Extra surface control | last token |

## Splits (greedy generation, 12 tokens)

| Split | One-hop prompt gives a bridge alias | Two-hop prompt gives an answer alias |
|---|---|---|
| S1 | yes | yes |
| S2 | yes | no |
| S3 | no | either |

## Lenses

- J-lens, J++, A-lens U (CE 98k), ~~decoy A-lens (q8)~~ (removed, amendment 1).
- J++ + U ~~and J++ + q8~~ (removed, amendment 1). λ comes from the frozen `alens.py` search on the fit split under f4.
- Exploratory, if the map exists: ph1c and J++ + ph1c.

## Statistic

- **hit** = the bridge's f4 group ranks ≤ 10. The rank counts f4 groups whose best logit is higher. This is the `group_candidate_ranks` rule used by `--filter f4`.
- **Item hit** = hit at any of the 7 layers (the project's pass@10 convention). Per-layer rates are also reported. Layers are not selected.
- **Next-token exclusion**: drop an (item, position) when the model's own next-token top-1 f4 group is the bridge group.

## Pre-specified contrasts

All contrasts are per lens, primary set, last token. They are paired by item. 95% CIs come from a cluster bootstrap over bridge entities (2,000 resamples, seed 0). Effect sizes and CIs are reported with no verdict threshold.

| # | Contrast | Split | Role |
|---|---|---|---|
| P1 | hit(two-hop, B) − hit(variant a, B) | S1 | **primary**: above the surface template |
| P2 | hit(two-hop, B) − hit(two-hop, B′) | S1 | **primary**: above a label-shuffle baseline |
| S-a | hit(two-hop, B) in S1 − in S3 | S1 vs S3 (unpaired) | tracks whether the model computes the bridge |
| S-b | hit(two-hop, B) − hit(variant d, B) | S1 | above an e1 surface association |
| S-c | hit(variant b, B) | S1 | upper bound |
| S-d | P1, P2 at the descriptor's last token | S1 | position |
| S-e | P1, P2 on the secondary set | S1 | first-token scoring |
| S-f | P1, P2 in S2 | S2 | |
| S-g | per layer and per category tables | S1 | descriptive |

Sanity check: on variant (a), the rate at which a lens hits that prompt's own bridge, compared with the rate for B.

## Report

- n per split and per filter.
- All lenses in every table.
- 20 random S1 items, seed 0, with the top-10 of every lens at every layer, read for failure modes before any interpretation.
