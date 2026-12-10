# Data card: probes/twohop_pairs_v1.json (Task 6, crossed two-hop pairs)

| | |
|---|---|
| Source | `probes/twohop_pairs_v1_candidates.json` (457 pairs, Fable agent, no model run; see its README) |
| Filter | Qwen/Qwen3.5-9B, no chat template, greedy, 12 new tokens (`scripts/t6/t6_verify.py --fmt`, rules in `scripts/t6/t6_select.py`) |
| Format | V1: "Fact: " before every prompt (chosen by the fixed rule over raw / V1 / V2, `runs/t6/fmt_choice.json`) |
| PRIMARY rules | a. one-hop gives bridge (both sides); c. no cross-answer; d'. both bridges scorable, scorable token sets disjoint |
| STRICT | primary and both two-hop continuations give their answer (`strict` field) |
| Matching | case-insensitive alias substring; years: four digits exactly |
| Kept | 210 pairs: half A 104 (strict 2), half B 106 (held back). Halves by md5 of the lower-cased subject |
| Per family (all / half A) | film 72/32, book_film 63/35, band 24/9, succession 15/7, person 14/11, country 13/6, state 5/1, company 4/3 |
| Fields added | `half`, `format`, `strict`, `prompts` (full strings incl. prefix: onehop/twohop/desc/named A,B, mention), per side `scorable_ids`, `scorable_nfs`; `both_single`; `gen` (continuations, top-5 next tokens, mention flags) |
| Raw generations | `.hf27/t6/verify_gen_{raw,v1,v2}.json` |
| Caveat | The two-hop answer is rarely produced (18% of sides): the primary set tests the bridge where the model knows both one-hop facts, not where it completes the chain |
