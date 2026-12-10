"""x1 pool (Task 1): 100,000 (prefix, continuation) examples -> runs/x1/pool_100k.json (format: scripts/x1/INTERFACE.md).

Same public sources, prefix rule and exclusions as scripts/w9/w9_data.py (= scripts/e1_data.py make_prefix), new rows:
  wiki_en : Salesforce/wikitext wikitext-103-raw-v1 train; e1's row filter and random.Random(0) permutation of the filtered
            rows; positions from 46,213 on (e1 used 0..13,006, w9 13,007..46,212). Text unit = the detokenised row (a paragraph).
  story   : roneneldan/TinyStories train (streaming), rows i % 7 == 2 (e1: 0, w9: 1). Text unit = the story.
  wiki_xx : wikimedia/wikipedia 20231101.<lang> (es fr de pt it ru tr pl nl ar), streaming, articles i % 5 == 2 (e1: 0, w9: 1);
            paragraph > 120 chars, one of the first three (as e1). Text unit = that paragraph followed by the rest of the
            article (first 3,000 chars), so the continuation may run into the next paragraph of the same article.
Prefix: make_prefix of e1 (5-48 tokens of Qwen3.5-9B; 30% start at an inner sentence start; cut at a sentence end or at
a random token, 50/50), applied to the unit's first 80 tokens exactly as before.
NEW: cont_ids = the next 32 tokens of the SAME unit's token sequence (ids[n:n+32]); the candidate is dropped if the unit
has fewer than n+32 tokens, or if tok(prefix) != prefix_ids, or tok(prefix + cont) != prefix_ids + cont_ids.
Exclusions (as w9, applied to prefix + cont): benchmark rules A/B/C on every benchmark prompt on disk; exact prefix text
duplicates of runs/w9/prefixes_100k.json (which includes e1) or of an earlier new row.
Counts: w9's new-row proportions (29,626 / 27,344 / 1,253 x 10 of 69,500) scaled to 100,000:
  wiki_en 42,627, story 39,343, 1,803 per language. Final shuffle random.Random(2027); list index = id; ids 0..1999 = validation.
    . /dev/shm/x1p.sh; /usr/bin/python3.12 scripts/x1/x1_pool.py [--smoke]
"""
import glob
import json
import random
import re
import sys
import time
from collections import Counter

from datasets import load_dataset
from transformers import AutoTokenizer

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts")
from detok_wikitext import detok_line  # noqa: E402

SMOKE = "--smoke" in sys.argv
OUT = f"{R}/runs/x1/pool_100k.json" if not SMOKE else "/dev/shm/x1_pool_smoke.json"
NEW = dict(wiki_en=42627, story=39343, ml=1803)
if SMOKE:
    NEW = dict(wiki_en=300, story=300, ml=20)
SURPLUS = 1.08
STATS = f"{R}/.hf27/x1/pool_stats.json" if not SMOKE else "/dev/shm/x1_pool_smoke_stats.json"  # provenance per row
NC = 32
WIKI_START = 46213  # first shuffled position not used by e1 / w9 (runs/w9/data_stats.json)
LANGS = ["es", "fr", "de", "pt", "it", "ru", "tr", "pl", "nl", "ar"]
rng = random.Random(27)
tok = AutoTokenizer.from_pretrained(f"{R}/.hf27/cpu9b")  # Qwen/Qwen3.5-9B tokenizer files
SENT_END = re.compile(r"[.!?。！？][\"'”»)]?\s*$")
fail = Counter()


def enc(s):
    return tok(s, add_special_tokens=False).input_ids


def make_example(text):
    """e1 make_prefix (verbatim choice of start and cut on the first 80 tokens) + the next NC tokens of the same unit."""
    text = text.strip()
    if rng.random() < 0.3:  # start at a sentence start inside the text
        starts = [m.end() for m in re.finditer(r"[.!?]\s+(?=[A-ZÀ-ÿА-Я\"'])", text)]
        if starts:
            text = text[rng.choice(starts):]
    full = enc(text)
    ids = full[:80]
    if len(ids) < 6:
        return None
    dec = [tok.decode([i]) for i in ids]
    kind = "sent" if rng.random() < 0.5 else "rand"
    if kind == "sent":
        ends = [p + 1 for p in range(4, min(48, len(ids))) if SENT_END.search(dec[p])
                and (p + 1 == len(ids) or dec[p + 1][:1] in (" ", "\n", ""))]
        if not ends:
            kind = "rand"
        else:
            n = rng.choice(ends)
    if kind == "rand":
        hi = min(48, len(ids) - 1) if len(ids) > 5 else len(ids)
        if hi < 5:
            return None
        n = rng.randint(5, hi)
    if len(full) < n + NC:
        fail["short_unit"] += 1
        return None
    pi, ci = full[:n], full[n:n + NC]
    prefix, cont = tok.decode(pi), tok.decode(ci)
    if enc(prefix) != pi:
        fail["prefix_retok"] += 1
        return None
    if enc(prefix + cont) != pi + ci:
        fail["joint_retok"] += 1
        return None
    return dict(kind=kind, prefix=prefix, cont=cont, prefix_ids=pi, cont_ids=ci)


def card():
    """--card: reload the pool, verify it, compare with the Qwen3.5-2B tokenizer, write runs/x1/data_card.md."""
    import hashlib
    raw = open(OUT, "rb").read()
    h = hashlib.sha256(raw).hexdigest()
    pool = json.loads(raw)
    st = json.load(open(STATS))
    assert len(pool) == 100000 and [o["id"] for o in pool] == list(range(len(pool)))
    bad = sum(enc(o["prefix"] + o["cont"]) != o["prefix_ids"] + o["cont_ids"] for o in pool)
    badp = sum(enc(o["prefix"]) != o["prefix_ids"] for o in pool)
    L = [len(o["prefix_ids"]) for o in pool]
    assert all(5 <= x <= 48 for x in L) and all(len(o["cont_ids"]) == NC for o in pool)
    texts = Counter(o["prefix"] for o in pool)
    dup_all = sum(v - 1 for v in texts.values() if v > 1)
    val = {o["prefix"] for o in pool[:2000]}
    leak = sum(o["prefix"] in val for o in pool[2000:])
    old = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))
    oldt = {o["text"] for o in old}
    w9 = sum(o["prefix"] in oldt for o in pool)
    import statistics
    def qs(v):
        v = sorted(v)
        return f"mean {sum(v) / len(v):.1f}, median {statistics.median(v):g}, p10 {v[len(v) // 10]}, p90 {v[9 * len(v) // 10]}"
    lens_cmp = (f"| x1 pool (100,000) | {qs(L)} |\n| w9 pool, all 100,000 | {qs([len(o['ids']) for o in old])} |\n"
                f"| w9 pool, new rows 30,500.. | {qs([len(o['ids']) for o in old[30500:]])} |")
    import re as _re
    log = open(f"{R}/.hf27/x1/pool_build.log").read()
    gen = {m[0]: int(m[1]) for m in _re.findall(r"\[x1 pool\] (wiki_\w+|story) (\d+) \(", log)}
    sh = [int(x) for x in _re.findall(r"'short_unit': (\d+)", log)]  # cumulative after wiki_en, story, all
    short = dict(wiki_en=sh[0], story=sh[1] - sh[0], wikipedia=sh[2] - sh[1])
    gsum = dict(wiki_en=gen["wiki_en"], story=gen["story"], wikipedia=sum(v for k, v in gen.items() if k.startswith("wiki_") and k != "wiki_en"))
    drop_rows = "\n".join(f"| {k} | {gsum[k] + short[k]:,} | {short[k]:,} ({100 * short[k] / (gsum[k] + short[k]):.1f}%) |" for k in short)
    tok2 = AutoTokenizer.from_pretrained(f"{R}/.hf27/x1/tok2b")
    same2 = sum(tok2(o["prefix"] + o["cont"], add_special_tokens=False).input_ids == o["prefix_ids"] + o["cont_ids"]
                and tok2(o["prefix"], add_special_tokens=False).input_ids == o["prefix_ids"] for o in pool[:1000])
    sent = sum(bool(SENT_END.search(o["prefix"])) for o in pool)
    cnt = Counter(o["src"] for o in pool)
    kinds = Counter(o["kind"] for o in pool)
    bins = Counter((x - 5) // 4 for x in L)
    hist = "\n".join(f"| {5 + 4 * b}-{min(48, 8 + 4 * b)} | {bins[b]} |" for b in sorted(bins))

    def cell(s):
        return json.dumps(s, ensure_ascii=False)[1:-1].replace("\\n", "⏎").replace("|", "\\|")[:160]
    ex = "\n".join(f"| {o['id']} | {o['src']} | {o['kind']} | {len(o['prefix_ids'])} | {cell(o['prefix'])} | {cell(o['cont'])} |"
                   for o in pool[:10])
    md = f"""# x1 pool: runs/x1/pool_100k.json (100,000 prefix + continuation examples)

Built by `scripts/x1/x1_pool.py` on the CPU hub ({time.strftime('%Y-%m-%d')}). Format: `scripts/x1/INTERFACE.md`.
sha256 `{h}` ({len(raw):,} bytes). Not committed; identified by this hash.

## Construction
- Prefix rule = `make_prefix` of `scripts/e1_data.py` / `scripts/w9/w9_data.py`: on the first 80 Qwen3.5-9B tokens of a text
  unit; 30% start at an inner sentence start; cut at a sentence end ('sent') or a random token ('rand'), 50/50; 5-48 tokens.
- Continuation rule: `cont_ids` = the next 32 tokens of the SAME text unit's token sequence (the unit tokenised once, no
  special tokens; prefix = ids[:n], cont = ids[n:n+32]). Unit = WikiText row (one paragraph, detokenised by
  `scripts/detok_wikitext.py`); TinyStories story; Wikipedia: the chosen paragraph followed by the rest of the article
  (first 3,000 chars), so the continuation can cross into the next paragraph of the same article. Candidates whose unit
  has fewer than n+32 tokens are dropped ({st['candidate_failures'].get('short_unit', 0):,} candidates; this favours longer
  paragraphs/stories somewhat compared with w9).
- Invariant enforced at build time and re-checked here on all rows: tok(prefix) == prefix_ids and
  tok(prefix + cont) == prefix_ids + cont_ids (no special tokens). Build-time failures:
  {dict((k, v) for k, v in st['candidate_failures'].items() if k != 'short_unit') or 'none'}.
- rng: random.Random(27) for prefix choices; final shuffle random.Random(2027). List index = id. ids 0..1999 = validation.

## Sources (public HF datasets; rows disjoint from e1 and w9)
| src | dataset | rows | count |
|---|---|---|---|
| wiki_en | Salesforce/wikitext wikitext-103-raw-v1 train | e1's filter + Random(0) permutation, positions {st['wiki_shuffled_positions'][0]:,}..{st['wiki_shuffled_positions'][1] - 1:,} (e1/w9 used 0..46,212) | {cnt['wiki_en']:,} |
| story | roneneldan/TinyStories train (streaming) | i % 7 == 2 (e1: 0, w9: 1) | {cnt['story']:,} |
| wiki_xx | wikimedia/wikipedia 20231101.xx (streaming) | articles i % 5 == 2 (e1: 0, w9: 1); paragraph > 120 chars, one of the first three | {', '.join(f"{l} {cnt['wiki_' + l]:,}" for l in LANGS)} |

Wikipedia files read (the dataset's config lookup failed on the hub, so the parquet files of each config were streamed
directly, in sorted order; i counts articles from the start of the first file):
{chr(10).join(f"- {l}: {st['wiki_files'][l][0]} ... ({len(st['wiki_files'][l])} files; articles 2..{max(p['row'] for p in st['prov'] if p['src'] == 'wiki_' + l):,} used, all inside the first file)" for l in LANGS)}

Proportions: w9's 69,500 new rows (29,626 / 27,344 / 1,253 x 10) scaled to 100,000 (42,627 / 39,343 / 1,803 x 10).
Kinds: {dict(kinds)}.

## Exclusions
- Benchmark text (w9 rules A/B/C, applied to prefix + cont): {st['n_benchmark_prompts']:,} prompts from
  {len(st['benchmark_files'])} eval files + readout viewers. Dropped: {st['dropped']}.
- 'dup' = prefix text equal to a passage of runs/w9/prefixes_100k.json (incl. e1) or to an earlier new prefix.

## Checks (on the written file)
| check | result |
|---|---|
| rows, ids 0..99,999 | {len(pool):,} ok |
| tok(prefix + cont) == prefix_ids + cont_ids | {len(pool) - bad:,} / {len(pool):,} pass |
| tok(prefix) == prefix_ids | {len(pool) - badp:,} / {len(pool):,} pass |
| prefix length 5..48, cont length 32 | ok (mean {sum(L) / len(L):.1f}, min {min(L)}, max {max(L)}) |
| duplicate prefix texts in pool | {dup_all} |
| training rows (id >= 2000) whose prefix equals a validation prefix | {leak} |
| prefixes found in runs/w9/prefixes_100k.json | {w9} |
| prefixes ending in sentence-final punctuation | {sent:,} ({100 * sent / len(pool):.1f}%) |
| Qwen3.5-2B tokenizer gives identical ids (prefix and prefix+cont, first 1,000 rows) | {same2} / 1000 |

Qwen3.5-2B: tokenizer.json is byte-identical to the 9B's; chat_template.jinja differs only in the default when
enable_thinking is not passed (2B: off, 9B: on); with enable_thinking=False both render the same empty think block.

## Candidates dropped for a short unit (fewer than n+32 tokens), per source
| source | candidates with a prefix | dropped short |
|---|---|---|
{drop_rows}

## Prefix length vs the old pool (tokens)
| pool | length |
|---|---|
{lens_cmp}

## Prefix length (tokens)
| bin | rows |
|---|---|
{hist}

## First ten rows (⏎ = newline)
| id | src | kind | n | prefix | cont |
|---|---|---|---|---|---|
{ex}
"""
    with open(f"{R}/runs/x1/data_card.md", "w") as f:
        f.write(md)
    print(md)
    assert bad == 0 and badp == 0 and dup_all == 0 and leak == 0 and w9 == 0
    assert hashlib.sha256(open(OUT, "rb").read()).hexdigest() == h


if "--card" in sys.argv:
    card()
    sys.exit(0)

_load = load_dataset


def load_dataset(*a, **k):  # retry: the Hub sometimes returns an empty dataset card (config not found)
    for t in range(6):
        try:
            return _load(*a, **k)
        except Exception as e:  # noqa: BLE001
            print(f"[x1 pool] load_dataset{a} failed ({str(e)[:120]}); retry {t + 1}", flush=True)
            time.sleep(30 * (t + 1))
    return _load(*a, **k)


t0 = time.time()
new, prov = [], []
CACHE = f"{R}/.hf27/x1/pool_cand_en_story.pkl" if not SMOKE else "/dev/shm/x1_cand_smoke.pkl"
import os  # noqa: E402
import pickle  # noqa: E402
if os.path.exists(CACHE):  # wiki_en + story candidates and the rng state after them, from an earlier run
    c = pickle.load(open(CACHE, "rb"))
    new, prov, k = c["new"], c["prov"], c["k"]
    fail.update(c["fail"]); rng.setstate(c["rng"])
    print(f"[x1 pool] loaded {len(new)} wiki_en+story candidates from {CACHE}", flush=True)
if not new:
    WT = glob.glob(f"{R}/.hf27/x1/hf/datasets/Salesforce___wikitext/wikitext-103-raw-v1/0.0.0/*/wikitext-train-0000*-of-00002.arrow")
    if len(WT) == 2:  # cached arrow shards of load_dataset("Salesforce/wikitext", "wikitext-103-raw-v1", split="train"), in order
        from datasets import Dataset, concatenate_datasets
        ds = concatenate_datasets([Dataset.from_file(f) for f in sorted(WT)])
    else:
        ds = load_dataset("Salesforce/wikitext", "wikitext-103-raw-v1", split="train")
    rows_all = ds["text"]
    assert len(rows_all) == 1801350, len(rows_all)  # wikitext-103 train row count
    rows = [(j, r) for j, r in enumerate(rows_all) if r.strip() and not r.strip().startswith("=") and len(r) > 200]
    order = list(range(len(rows)))
    random.Random(0).shuffle(order)  # = e1's permutation (w9 replay check)
    k, got = WIKI_START, 0
    while got < NEW["wiki_en"] * SURPLUS and k < len(order):
        j, r = rows[order[k]]
        p = make_example(detok_line(r.strip()))
        if p:
            new.append(dict(src="wiki_en", **p)); prov.append(dict(src="wiki_en", row=j, shuf_pos=k)); got += 1
        k += 1
    print(f"[x1 pool] wiki_en {got} (shuffled positions {WIKI_START}..{k - 1}); {dict(fail)}; {time.time() - t0:.0f}s", flush=True)

    ds = load_dataset("roneneldan/TinyStories", split="train", streaming=True)
    got = 0
    for i, ex in enumerate(ds):
        if i % 7 != 2:
            continue
        p = make_example(ex["text"])
        if p:
            new.append(dict(src="story", **p)); prov.append(dict(src="story", row=i)); got += 1
        if got >= NEW["story"] * 1.15:  # more surplus: ~9% of story prefixes are duplicate openings
            break
    print(f"[x1 pool] story {got} (rows ..{i}, i%7==2); {dict(fail)}; {time.time() - t0:.0f}s", flush=True)
    import pickle
    with open(CACHE, "wb") as f:
        pickle.dump(dict(new=new, prov=prov, fail=dict(fail), rng=rng.getstate(), k=k), f)

from huggingface_hub import HfApi  # noqa: E402
WIKI_FILES = {}
for lang in LANGS:
    files = sorted(x.path for x in HfApi().list_repo_tree("wikimedia/wikipedia", path_in_repo=f"20231101.{lang}",
                                                           repo_type="dataset") if x.path.endswith(".parquet"))
    WIKI_FILES[lang] = files
    ds = load_dataset("parquet", data_files=[f"hf://datasets/wikimedia/wikipedia/{f}" for f in files], split="train",
                      streaming=True)  # = the 20231101.<lang> config's files, in order (config lookup failed on the hub)
    got = 0
    for i, ex in enumerate(ds):
        if i % 5 != 2:
            continue
        lines = ex["text"].split("\n")
        paras = [(li, q) for li, q in enumerate(lines) if len(q) > 120]
        if not paras:
            continue
        li, q = rng.choice(paras[:3])
        unit = "\n".join(lines[li:])[:3000]
        p = make_example(unit)
        if p:
            new.append(dict(src=f"wiki_{lang}", **p)); prov.append(dict(src=f"wiki_{lang}", row=i, id=ex.get("id"))); got += 1
        if got >= NEW["ml"] * SURPLUS:
            break
    print(f"[x1 pool] wiki_{lang} {got} (articles ..{i}, i%5==2); {time.time() - t0:.0f}s", flush=True)
print(f"[x1 pool] candidate failures {dict(fail)}", flush=True)

# ---------------------------------------------------------------- exclusions (w9 rules, on prefix + cont)
prompts = []
files = (glob.glob("/root/jpp_lens/data/jlens/evaluations/lens-eval-*.json") + glob.glob(f"{R}/data/evals_v*/lens-eval-*.json")
         + glob.glob(f"{R}/data/evals_gen/lens-eval-*.json"))
for f in sorted(files):
    d = json.load(open(f))
    for x in (d["items"] if isinstance(d, dict) else d):
        pr = x["prompt"]
        prompts.append(pr if isinstance(pr, str) else json.dumps(pr, ensure_ascii=False))
for f in glob.glob("/workspace/fleet/projects/o-lens/site/data/readouts_*.json"):
    rd = json.load(open(f))
    prompts += ["".join(rd["vocab"][x] for x in it["toks"]) for it in rd["items"]]
print(f"[x1 pool] {len(prompts)} benchmark prompts from {len(files)} files + readout viewers", flush=True)
frags = {f.strip() for s in prompts for f in re.split(r"[.!?\n]", s) if len(f.strip()) >= 25}
big = "\x00".join(prompts)
W = re.compile(r"\w+")


def shingles(s, n=8):
    w = W.findall(s.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


SH = set().union(*[shingles(s) for s in prompts])
KEY = 25
fr_by_key = {}
for f in frags:
    fr_by_key.setdefault(f[:KEY], []).append(f)
big_keys = {big[i:i + KEY] for i in range(len(big) - KEY + 1)}


def why(text):
    if any(f in text for i in range(len(text) - KEY + 1) for f in fr_by_key.get(text[i:i + KEY], ())):
        return "A"
    if any(len(f.strip()) >= KEY and f.strip()[:KEY] in big_keys and f.strip() in big for f in re.split(r"[.!?\n]", text)):
        return "B"
    if shingles(text) & SH:
        return "C"
    return None


old = json.load(open(f"{R}/runs/w9/prefixes_100k.json"))
seen = {o["text"] for o in old} | {o["text"].strip() for o in old}
drops = Counter()
keep = []
for o, pv in zip(new, prov):
    if o["prefix"] in seen or o["prefix"].strip() in seen:
        drops["dup"] += 1
        continue
    w = why(o["prefix"] + o["cont"])
    if w:
        drops[w] += 1
        continue
    seen.add(o["prefix"]); seen.add(o["prefix"].strip())
    keep.append((o, pv))
print(f"[x1 pool] dropped {dict(drops)}", flush=True)
cap = {"wiki_en": NEW["wiki_en"], "story": NEW["story"], **{f"wiki_{l}": NEW["ml"] for l in LANGS}}
cnt = Counter()
fin = []
for o, pv in keep:
    if cnt[o["src"]] < cap[o["src"]]:
        cnt[o["src"]] += 1; fin.append((o, pv))
short = {s: cap[s] - cnt[s] for s in cap if cnt[s] < cap[s]}
print(f"[x1 pool] final counts {dict(cnt)}; short {short}", flush=True)
assert not short or SMOKE
random.Random(2027).shuffle(fin)
pool = [dict(id=i, src=o["src"], kind=o["kind"], prefix=o["prefix"], cont=o["cont"], prefix_ids=o["prefix_ids"],
             cont_ids=o["cont_ids"]) for i, (o, _) in enumerate(fin)]
with open(OUT, "w") as f:
    json.dump(pool, f, ensure_ascii=False)
stats = dict(total=len(pool), counts=dict(cnt), candidate_failures=dict(fail), dropped=dict(drops),
             n_benchmark_prompts=len(prompts), wiki_files=WIKI_FILES, benchmark_files=sorted(files), wiki_shuffled_positions=[WIKI_START, k],
             prov=[pv for _, pv in fin], seconds=time.time() - t0)
with open(STATS, "w") as f:
    json.dump(stats, f)
print(f"[x1 pool] wrote {len(pool)} rows to {OUT}; {time.time() - t0:.0f}s", flush=True)
os._exit(0)  # avoid a crash in streaming-thread teardown at interpreter exit
