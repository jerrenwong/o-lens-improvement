# Data card: probes/twohop_pairs_v3.json

- **What:** 680 crossed two-hop pairs (475 strict) kept from 1,362 candidates. One subject, two descriptors, same second relation. Format as v2.
- **Source of the facts:** written by the agent (Claude) from its own knowledge on 2026-12-24; not checked against a reference. The filter only shows that Qwen3.5-9B agrees with each bridge.
- **Generator:** `scripts/t6v3/gen_candidates.py` with `data_places.txt` and `data_more.txt`; country table from `scripts/t6v2/gen_candidates.py`. **Checker:** `probes/twohop_pairs_v3_check.py` (all rules hold).
- **No overlap:** no subject is in the v1 or v2 candidates.
- **Second hops among kept pairs:** first letter 622, chemical symbol 45, Spanish name 7, capital 5, currency 1.
- **Families were chosen by completion rate** in a generation-only pilot (`scripts/t6v3/pilot.py`); some pilot subjects are also in the set. No lens was used.
- **Skew:** mostly places (city / country, country / continent). Africa, Europe, South America, France, Germany and Italy repeat often.
- **202 candidates are marked medium confidence** (headquarters, main ingredient, surrounding sea can be described in more than one way).
