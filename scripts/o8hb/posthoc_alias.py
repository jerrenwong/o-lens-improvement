"""o8hb POST HOC (hub): C1-C3 with a stricter naming rule: a span names a bridge only if a full bridge alias (e.g. "United States",
"Livorno") occurs in it as whole words (case-insensitive; aliases of <= 3 characters case-sensitive). The registered rule matches single tokens of
the name instead ("state" counts for United States; "Livorno" is missed because it is split into pieces)."""
import json, re, sys
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/o8hb")
import hb_tables as T
R = T.R; C = {}


def names(text, aliases, wf=None):
    for a in aliases:
        if a not in C:
            C[a] = re.compile(rf"(?<![^\W_]){re.escape(a)}(?![^\W_])", 0 if len(a) <= 3 else re.I)
        if C[a].search(text):
            return True
    return False


T.names = names; T.word_forms = lambda s: None


def ld(pairs, *f):
    pairs = json.loads(json.dumps(pairs))
    for p in pairs:
        for s in "AB":
            p[s]["scorable_nfs"] = p[s]["bridge_aliases"]
    return T.load(pairs, *f)


v1 = json.load(open(f"{R}/probes/twohop_pairs_v1_27b.json")); v2 = json.load(open(f"{R}/probes/twohop_pairs_v2_27b.json")); d, e = f"{R}/.hf27/o8hb/halfB", f"{R}/.hf27/o8v2"
A = ld([p for p in v1 if p["half"] == "A"], f"{R}/.hf27/o8/twohop_base.json", f"{R}/.hf27/o8/pool_twohop_scored.jsonl", f"{R}/.hf27/o8/textonly_twohop.jsonl")
B = ld([p for p in v1 if p["half"] == "B"], f"{d}/base.json", f"{d}/pool_scored.jsonl", f"{d}/text.jsonl")
V = {st: ld([p for p in v2 if p["strict"] == st], f"{e}/base.json", f"{e}/pool_scored.jsonl", f"{e}/text.jsonl") for st in (True, False)}
rows = [r for r in T.conf_rows() if not r[0].startswith("C4")]; out = {}
for nm, cols, f in (("v1", [("half A", [A]), ("half B", [B])], "runs/o8/step0_twohop_halfB.md"), ("v2", [("STRICT", [V[True]]), ("not strict", [V[False]])], "runs/o8v2/body.md")):
    md = ["\n## POST HOC: whole-name matching (added after the tables above were read)\n", *__doc__.split("(hub): ")[1].split("\n"),
          "Token lenses are not affected (they are scored by token group).\n"] + T.table(cols, rows, out) + [""] + T.diff_table(cols, out)
    open(f"{R}/{f}", "a").write("\n".join(md) + "\n"); print("\n".join(md))
json.dump(out, open(f"{R}/runs/o8v2/posthoc_alias.json", "w"), indent=1)
