# x1 pool: runs/x1/pool_100k.json (100,000 prefix + continuation examples)

Built by `scripts/x1/x1_pool.py` on the CPU hub (2026-12-10). Format: `scripts/x1/INTERFACE.md`.
sha256 `e926d75f9dde3f412e13b8124d9e2baad082a3b7405263915ddf5aa2c423c9a1` (70,166,875 bytes). Not committed; identified by this hash.

## Construction
- Prefix rule = `make_prefix` of `scripts/e1_data.py` / `scripts/w9/w9_data.py`: on the first 80 Qwen3.5-9B tokens of a text
  unit; 30% start at an inner sentence start; cut at a sentence end ('sent') or a random token ('rand'), 50/50; 5-48 tokens.
- Continuation rule: `cont_ids` = the next 32 tokens of the SAME text unit's token sequence (the unit tokenised once, no
  special tokens; prefix = ids[:n], cont = ids[n:n+32]). Unit = WikiText row (one paragraph, detokenised by
  `scripts/detok_wikitext.py`); TinyStories story; Wikipedia: the chosen paragraph followed by the rest of the article
  (first 3,000 chars), so the continuation can cross into the next paragraph of the same article. Candidates whose unit
  has fewer than n+32 tokens are dropped (14,678 candidates; this favours longer
  paragraphs/stories somewhat compared with w9).
- Invariant enforced at build time and re-checked here on all rows: tok(prefix) == prefix_ids and
  tok(prefix + cont) == prefix_ids + cont_ids (no special tokens). Build-time failures:
  {'joint_retok': 10, 'prefix_retok': 23}.
- rng: random.Random(27) for prefix choices; final shuffle random.Random(2027). List index = id. ids 0..1999 = validation.

## Sources (public HF datasets; rows disjoint from e1 and w9)
| src | dataset | rows | count |
|---|---|---|---|
| wiki_en | Salesforce/wikitext wikitext-103-raw-v1 train | e1's filter + Random(0) permutation, positions 46,213..102,155 (e1/w9 used 0..46,212) | 42,627 |
| story | roneneldan/TinyStories train (streaming) | i % 7 == 2 (e1: 0, w9: 1) | 39,343 |
| wiki_xx | wikimedia/wikipedia 20231101.xx (streaming) | articles i % 5 == 2 (e1: 0, w9: 1); paragraph > 120 chars, one of the first three | es 1,803, fr 1,803, de 1,803, pt 1,803, it 1,803, ru 1,803, tr 1,803, pl 1,803, nl 1,803, ar 1,803 |

Wikipedia files read (the dataset's config lookup failed on the hub, so the parquet files of each config were streamed
directly, in sorted order; i counts articles from the start of the first file):
- es: 20231101.es/train-00000-of-00013.parquet ... (13 files; articles 2..10,457 used, all inside the first file)
- fr: 20231101.fr/train-00000-of-00017.parquet ... (17 files; articles 2..9,627 used, all inside the first file)
- de: 20231101.de/train-00000-of-00020.parquet ... (20 files; articles 2..9,857 used, all inside the first file)
- pt: 20231101.pt/train-00000-of-00006.parquet ... (6 files; articles 2..10,427 used, all inside the first file)
- it: 20231101.it/train-00000-of-00010.parquet ... (10 files; articles 2..10,837 used, all inside the first file)
- ru: 20231101.ru/train-00000-of-00021.parquet ... (21 files; articles 2..10,117 used, all inside the first file)
- tr: 20231101.tr/train-00000-of-00002.parquet ... (2 files; articles 2..11,702 used, all inside the first file)
- pl: 20231101.pl/train-00000-of-00006.parquet ... (6 files; articles 2..10,502 used, all inside the first file)
- nl: 20231101.nl/train-00000-of-00006.parquet ... (6 files; articles 2..10,022 used, all inside the first file)
- ar: 20231101.ar/train-00000-of-00007.parquet ... (7 files; articles 2..10,657 used, all inside the first file)

Proportions: w9's 69,500 new rows (29,626 / 27,344 / 1,253 x 10) scaled to 100,000 (42,627 / 39,343 / 1,803 x 10).
Kinds: {'rand': 56371, 'sent': 43629}.

## Exclusions
- Benchmark text (w9 rules A/B/C, applied to prefix + cont): 7,995 prompts from
  22 eval files + readout viewers. Dropped: {'dup': 4033, 'C': 6, 'B': 1}.
- 'dup' = prefix text equal to a passage of runs/w9/prefixes_100k.json (incl. e1) or to an earlier new prefix.

## Checks (on the written file)
| check | result |
|---|---|
| rows, ids 0..99,999 | 100,000 ok |
| tok(prefix + cont) == prefix_ids + cont_ids | 100,000 / 100,000 pass |
| tok(prefix) == prefix_ids | 100,000 / 100,000 pass |
| prefix length 5..48, cont length 32 | ok (mean 27.8, min 5, max 48) |
| duplicate prefix texts in pool | 0 |
| training rows (id >= 2000) whose prefix equals a validation prefix | 0 |
| prefixes found in runs/w9/prefixes_100k.json | 0 |
| prefixes ending in sentence-final punctuation | 46,325 (46.3%) |
| Qwen3.5-2B tokenizer gives identical ids (prefix and prefix+cont, first 1,000 rows) | 1000 / 1000 |

Qwen3.5-2B: tokenizer.json is byte-identical to the 9B's; chat_template.jinja differs only in the default when
enable_thinking is not passed (2B: off, 9B: on); with enable_thinking=False both render the same empty think block.

## Candidates dropped for a short unit (fewer than n+32 tokens), per source
| source | candidates with a prefix | dropped short |
|---|---|---|
| wiki_en | 55,872 | 9,834 (17.6%) |
| story | 49,227 | 3,982 (8.1%) |
| wikipedia | 20,342 | 862 (4.2%) |

## Prefix length vs the old pool (tokens)
| pool | length |
|---|---|
| x1 pool (100,000) | mean 27.8, median 28, p10 11, p90 44 |
| w9 pool, all 100,000 | mean 27.3, median 27, p10 10, p90 44 |
| w9 pool, new rows 30,500.. | mean 27.5, median 28, p10 11, p90 44 |

## Prefix length (tokens)
| bin | rows |
|---|---|
| 5-8 | 5612 |
| 9-12 | 7632 |
| 13-16 | 8789 |
| 17-20 | 8878 |
| 21-24 | 9978 |
| 25-28 | 10220 |
| 29-32 | 10155 |
| 33-36 | 9926 |
| 37-40 | 10091 |
| 41-44 | 9566 |
| 45-48 | 9153 |

## First ten rows (⏎ = newline)
| id | src | kind | n | prefix | cont |
|---|---|---|---|---|---|
| 0 | story | rand | 36 | Once upon a time, there was a little boy named Timmy. Timmy loved to visit his grandma's house. It was his favorite sight in the whole world. Every time |  he went to her house, they would bake cookies and play games. ⏎⏎One day, Timmy went to visit his grandma's house, but it was very |
| 1 | story | rand | 12 | He looked and looked, but he could not find it. |  Max saw Tim was sad, so he decided to surprise him.⏎⏎Max looked all around the house for the toy. He found a calendar on the wall. |
| 2 | wiki_pl | rand | 14 | 1920 – Wojna ukraińsko-radziecka | : żołnierze armii Ukraińskiej Republiki Ludowej zostali wyparci na terytorium Polski i tu internowani (20 |
| 3 | wiki_en | sent | 26 | During the off-season, while preparations were underway for the 1947 season, Grove was the subject of trade discussions. |  Most notably, White Sox manager Ted Lyons and Cleveland Indians president Bill Veeck discussed trading him for Indians pitcher Steve Gromek, but the deal was n |
| 4 | wiki_it | sent | 33 | Le sette stelle, presenti anche nello stemma della città di Madrid, rappresentano l'Orsa Maggiore, costellazione più importante dell'emisfero boreale. | ⏎⏎Geografia⏎La comunità di Madrid confina con le comunità autonome della Castiglia e León (province di Ávila e Segovia) a nord-ov |
| 5 | story | sent | 38 | They smell good. Lily and Tom know they are pine blocks.⏎⏎They want to make a forest with the pine blocks. They take out all the blocks and put them on the floo |  They start to attach the pine blocks together to make trees. They make big trees and small trees, tall trees and short trees. They use glue and tape to |
| 6 | wiki_en | sent | 19 | The Royal Commission handed its findings and recommendations to the government in August 1913. |  It concluded that international relations were deteriorating in the Pacific and there was an increased risk of the NEI becoming involved in a war between weste |
| 7 | wiki_pl | rand | 31 | 5 października – August II spotkał się w Toruniu z Piotrem I, który w lipcu pokonał Szwedów pod Po | łtawą. Tam też podpisano traktat sojuszniczy między oboma władcami.⏎ 20 października – król |
| 8 | wiki_en | sent | 13 | For Miranda's actual look, Streep looked to two women. |  The bouffant hairstyle was inspired by model and actress Carmen Dell 'Orefice, which Streep said she wanted to blend with \"the unassailable |
| 9 | wiki_pt | rand | 43 | Vilarelhos é uma freguesia portuguesa do município de Alfândega da Fé, com 12,05 km² de área e 217 habitantes (censo de  | 2021) A sua densidade populacional é .⏎⏎Demografia⏎A população registada nos censos foi:⏎⏎Freguesias de |
