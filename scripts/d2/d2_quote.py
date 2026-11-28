"""d2: print the best-layer top-10 of several lenses for chosen items (stdlib).
    python3 scripts/d2/d2_quote.py <dir> <id,id,...> <slug> [<slug> ...]"""
import sys
sys.path.insert(0, "/workspace/o-lens-improvement/scripts/qual")
import qualfmt as Q  # noqa: E402
d, ids, slugs = sys.argv[1], sys.argv[2].split(","), sys.argv[3:]
D = {s: Q.load(f"{d}/{s}.json") for s in slugs}
for i in ids:
    first = True
    for s in slugs:
        it = next((x for x in D[s]["items"] if x["id"] == i), None)
        if it is None:
            continue
        lay, e = Q.view(it, D[s]["meta"])
        if first:
            print(f"\n{i} | concept {it.get('concept')} | ...{it['text'][-90:]!r}")
            first = False
        print(f"  {D[s]['meta']['lens'][:34]:34s} r={e.get('r')}@L{lay}: " + " ".join(Q.mark_top(e)))
