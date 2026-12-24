# Data card: probes/twohop_pairs_v2.json (Task 6, crossed two-hop pairs the model may complete)

| | |
|---|---|
| Source | `probes/twohop_pairs_v2_candidates.json`: 513 pairs written by an LLM agent, facts from its own knowledge and not checked against a source; see `probes/twohop_pairs_v2_README.md` |
| Filter | Qwen/Qwen3.5-9B, greedy, 12 new tokens, no chat template, prefix "Fact: " (`scripts/t6/t6_verify.py --fmt v1`, `t6_select.py`, both with `T6_SET=v2`) |
| Kept | 98 primary pairs, 13 of them strict (`strict` field). No halves (`half` = "all") |
| Matching | whole words, any case; chemical symbols whole word, exact case, first line of the continuation |
| Fields | as in v1: `prompts`, `scorable_ids`, `scorable_nfs`, `both_single`, `gen`, `strict` |
| Raw generations | `.hf27/t6v2/verify_gen_v1.json` |
| Alias note | where the other bridge is the United States, "United Kingdom" was left out of the alias lists by the author of the candidates |
| Caveats | bridges are mostly countries and repeat; `person_country`, `person_city`, `sport` and `city_of_place` have no kept pair, mostly because the one-hop prompt is not answered with the bridge |
