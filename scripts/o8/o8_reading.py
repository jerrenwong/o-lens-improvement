"""o8 step 5 (hub, stdlib): reading material on 30 fixed 27B held-out items (rule of runs/x1/reading_items.json:
first 6 held-out items per task, sorted by (sha1(name), name), dev+test pooled, over auto/split_27b.json).
-> runs/o8/reading/items.json, step0_open.md, step0_blind.md, step0_key.json"""
import hashlib, json, os, random
R = "/workspace/o-lens-improvement"
TASKS = ["association", "multihop", "multilingual", "poetry", "typo"]
OL, TL = [36, 40, 44, 48, 56], [40, 48, 56]
sp = json.load(open(f"{R}/auto/split_27b.json"))
held = [(t, n) for s in ("dev", "test") for t, n in sp[s]]
sha = lambda n: hashlib.sha1(n.encode()).hexdigest()  # noqa: E731
items = []
for t in TASKS:
    items += [f"{t}|{n}" for n in sorted((n for tt, n in held if tt == t), key=lambda n: (sha(n), n))[:6]]
base = json.load(open(f"{R}/.hf27/o8/base_bench.json"))["items"]
tok = json.load(open(f"{R}/.hf27/o8/toklens_bench.json"))["top50"]
pool = {(r["key"], r["layer"], r["seed"]): r for r in json.load(open(f"{R}/.hf27/o8/pool_bench.json"))}
os.makedirs(f"{R}/runs/o8/reading", exist_ok=True)
json.dump(dict(rule="first 6 held-out items per task, sorted by (sha1(name), name); dev+test pooled; auto/split_27b.json",
               items=items), open(f"{R}/runs/o8/reading/items.json", "w"), indent=1)
clean = lambda s: s.replace("\n", " ⏎ ").replace("|", "/")[:320]  # noqa: E731


def lens_blocks(k):
    out = {}
    lines = []
    for L in OL:
        r = pool[(k, L, 0)]
        order = sorted(range(16), key=lambda j: -r["scores"][j])[:4]
        lines += [f"- L{L} ({r['scores'][j]:.3f}): {clean(r['spans'][j])}" for j in order]
    out["O-lens"] = lines
    for a, nm in (("jpp", "J++"), ("A", "A-lens"), ("jpp+A", "J++ + A-lens")):
        out[nm] = [f"- L{L}: " + ", ".join(repr(x[1]) for x in tok[f"{a}|{k}|{L}"][:10]) for L in TL]
    return out


openmd, blind, key = ["# o8 reading material (open): 27B, 30 held-out items\n"], ["# o8 reading material (blind): 27B, 30 held-out items\n"], {}
for k in items:
    b = base[k]
    head = [f"\n## {k}\n", f"Prompt: {clean(b['prompt'])}", f"Accepted: {b['accepted']}",
            "Model top-5 next: " + ", ".join(f"{t!r} {p:.2f}" for t, p in b["next5"]), ""]
    blocks = lens_blocks(k)
    openmd += head
    for nm, ls in blocks.items():
        openmd += [f"**{nm}**", *ls, ""]
    rng = random.Random(sha(k)); codes = rng.sample(["P", "Q", "R", "S"], 4); names_ = list(blocks)
    rng.shuffle(names_)
    blind += head; key[k] = {}
    for c, nm in zip(codes, names_):
        key[k][c] = nm
    for c in sorted(key[k]):
        blind += [f"**{c}**", *[l.replace("(", "(score ") if key[k][c] == "O-lens" else l for l in blocks[key[k][c]]], ""]
open(f"{R}/runs/o8/reading/step0_open.md", "w").write("\n".join(openmd) + "\n")
open(f"{R}/runs/o8/reading/step0_blind.md", "w").write("\n".join(blind) + "\n")
json.dump(key, open(f"{R}/runs/o8/reading/step0_key.json", "w"), indent=1)
print(len(items), "items")
