"""mp1 table (stdlib only): per lens, dev f4 p@10 / p@1 (summary.json, the evaluator's number) + item-level paired
bootstrap against a reference lens on the bench-dev items of the qual dump (best layer hit@10 / hit@1, unweighted mean
over items, 2,000 resamples of items, seed 0, 95% percentile CI); probes v1 not-next hits and v2 hits (d2_table rules)
with improved / worsened counts against the same reference.
    python3 scripts/mp1/mp1_table.py <tag> "<label>|<slug>|<ref slug>" ...
"""
import random
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/qual")
sys.path.insert(0, f"{R}/scripts/d2")
import json  # noqa: E402

import d2_table  # noqa: E402
import qualfmt as Q  # noqa: E402


def items(tag, slug):
    d = Q.load(f"{R}/runs/qual/{tag}/{slug}.json")
    dev = {it["id"]: Q.view(it, d["meta"])[1].get("r") for it in Q.select(d, "bench-dev")}
    v1 = {it["id"]: Q.hit(Q.view(it, d["meta"])[1].get("r"), 10) for it in Q.select(d, "probes")
          if Q.scorable(it) and it.get("is_next") is False}
    return dev, v1


def boot(a, b, k):
    ids = sorted(set(a) & set(b))
    d = [int(bool(Q.hit(a[i], k))) - int(bool(Q.hit(b[i], k))) for i in ids]
    rng = random.Random(0)
    bs = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(2000))
    return 100 * sum(d) / len(d), 100 * bs[50], 100 * bs[1949]


def main():
    tag = sys.argv[1]
    P2 = json.load(open(f"{R}/probes/probes_v2.json"))
    P2 = {p["id"]: p for p in (P2["probes"] if isinstance(P2, dict) else P2)}
    print("| lens | lam | dev p@10 | dev p@1 | dev hit@10 diff vs ref [95% CI] | dev hit@1 diff vs ref | v1 not-next | v1 +/- | v2 | v2 +/- | ref |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for spec in sys.argv[2:]:
        label, slug, ref = (spec.split("|") + [""])[:3]
        s = d2_table.stats(tag, slug, P2)
        lam = label.split("@")[1] if "@" in label else "-"
        row = [label.split("@")[0], lam, f"{100 * s['p10']:.1f}" if "p10" in s else "-", f"{100 * s['p1']:.1f}" if "p1" in s else "-"]
        if ref and ref != slug:
            r = d2_table.stats(tag, ref, P2)
            dv, v1 = items(tag, slug)
            rdv, rv1 = items(tag, ref)
            row += ["%+.1f [%+.1f, %+.1f]" % boot(dv, rdv, 10), "%+.1f [%+.1f, %+.1f]" % boot(dv, rdv, 1)]
            v1pm = f"+{sum(bool(v1[i] and not rv1.get(i)) for i in set(v1) & set(rv1))} -{sum(bool(rv1.get(i) and not v1[i]) for i in set(v1) & set(rv1))}"
            H, RH = s.get("H", {}), r.get("H", {})
            v2pm = f"+{sum(bool(H[i] and not RH.get(i)) for i in set(H) & set(RH))} -{sum(bool(RH.get(i) and not H[i]) for i in set(H) & set(RH))}"
        else:
            row += ["", ""]
            v1pm = v2pm = ""
        row += [f"{s.get('v1', '-')}/{s.get('v1_n', '-')}", v1pm, f"{s.get('v2', '-')}/{s.get('v2_n', '-')}", v2pm, ref]
        print("| " + " | ".join(str(x) for x in row) + " |")


if __name__ == "__main__":
    main()
