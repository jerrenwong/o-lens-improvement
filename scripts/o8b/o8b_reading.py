"""o8b PART D (hub): top span per rule (S1, S3, S4 jpp+A, S5 A; best S4/S5 by PART B M1 pooled) for the 30 step-0 reading items,
layers 44 and 56, seed 0. Imports the rule code from o8b_select (run after it; reuses its cached cells by re-running).
-> runs/o8/reading/step1_open.md, step1_blind.md, step1_key.json"""
import hashlib, json, random, sys
sys.argv = ["x"]
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8b")
R = "/workspace/o-lens-improvement"
import importlib.util
src = open(f"{R}/scripts/o8b/o8b_select.py").read().split("# S0: expected value")[0]  # cell precompute + rules only
ns = {"__name__": "o8b_sel"}; exec(compile(src, "o8b_select_head", "exec"), ns)
RULES = {"S1 AR score": "S1 AR score", "S3 content": "S3 content", "S4 support jpp+A": "S4 support jpp+A", "S5 fusion A": "S5 fusion A"}
items = json.load(open(f"{R}/runs/o8/reading/items.json"))["items"]
base = ns["base"]["items"]
clean = lambda s: s.replace("\n", " ⏎ ").replace("|", "/")[:400]  # noqa: E731
sha = lambda n: hashlib.sha1(n.encode()).hexdigest()  # noqa: E731
op, bl, key = ["# o8 step 1 reading (open): top span per selection rule, seed 0, layers 44 and 56\n",
               "Best S4 = support J++ + A-lens, best S5 = fusion A-lens (PART B, M1 pooled). At L44 there is no token lens: S4/S5 n/a.\n"], \
              ["# o8 step 1 reading (blind): top span per rule under codes re-drawn per item\n"], {}
for k in items:
    b = base[k]; head = [f"\n## {k}\n", f"Prompt: {clean(b['prompt'])}", f"Accepted: {b['accepted']}", ""]
    op += head; bl += head; rng = random.Random(sha(k) + "o8b"); key[k] = {}
    for L in (44, 56):
        c = ns["CELL"][(k, L, 0)]; tops = {}
        for nm, r in RULES.items():
            o = ns["order"](r, k, L, 0); tops[nm] = None if o is None else o[0]
        op.append(f"**L{L}**")
        for nm, j in tops.items():
            op.append(f"- {nm}: " + ("n/a" if j is None else f"[span {j}, AR {c['ar'][j]:.3f}] {clean(c['sp'][j])}"))
        avail = [nm for nm in tops if tops[nm] is not None]; codes = rng.sample("WXYZ", len(avail)); rng.shuffle(avail)
        bl.append(f"**L{L}**")
        for cd, nm in sorted(zip(codes, avail)):
            key[k][f"L{L}{cd}"] = nm; bl.append(f"- {cd}: {clean(c['sp'][tops[nm]])}")
        op.append(""); bl.append("")
open(f"{R}/runs/o8/reading/step1_open.md", "w").write("\n".join(op) + "\n")
open(f"{R}/runs/o8/reading/step1_blind.md", "w").write("\n".join(bl) + "\n")
json.dump(key, open(f"{R}/runs/o8/reading/step1_key.json", "w"), indent=1)
print("done")
