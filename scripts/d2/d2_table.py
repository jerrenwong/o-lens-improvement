"""d2: one table for a set of lenses (qual dumps by slug; stdlib only).
    python3 scripts/d2/d2_table.py <tag> <slug> [<slug> ...] [--refs jpp_a_lens_u_ce_98k,a_lens_u_ce_98k] [--kinds]
Columns: dev f4 pass@10 / pass@1 (auto/runs/qual_<tag>_<slug>/summary.json) and per-task pass@10; probes v1 hits on
scorable not-next-word items (runs/qual/<tag>/<slug>.json); probes v2 hits (runs/qual/<tag>_v2/<slug>.json, scorable,
controls excluded); theme statistic = missed v2 probes with a near_wrong list that print a near_wrong word in the top 10
(any layer / best layer; scripts/ej1/v2_stats.py rule); recurring tokens = normalised tokens appearing in the top 10
(best layer) of the most v2 probes; paired v2 improved / worsened vs each ref (best-layer hit@10).
--kinds adds per-kind v2 hits."""
import json
import os
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/qual")
import qualfmt as Q  # noqa: E402

TASKS = ("association", "multihop", "multilingual", "poetry", "typo")


def nw_match(tok, words):
    t = tok.strip().lower()
    return bool(t) and any(t == w or (len(t) >= 3 and w.startswith(t)) for w in words)


def stats(tag, slug, P2):
    out = dict(slug=slug)
    sp = f"{R}/auto/runs/qual_{tag}_{slug}/summary.json"
    if os.path.exists(sp):
        s = json.load(open(sp))
        out.update(p10=s["pass10"], p1=s["pass1"], tasks=s["per_task_pass10"])
    f1 = f"{R}/runs/qual/{tag}/{slug}.json"
    if os.path.exists(f1):
        d = Q.load(f1)
        out["name"] = d["meta"]["lens"]
        its = [it for it in Q.select(d, "probes") if Q.scorable(it) and it.get("is_next") is False]
        out["v1"] = sum(Q.hit(Q.view(it, d["meta"])[1].get("r"), 10) for it in its)
        out["v1_n"] = len(its)
    f2 = f"{R}/runs/qual/{tag}_v2/{slug}.json"
    if os.path.exists(f2):
        d = Q.load(f2)
        out.setdefault("name", d["meta"]["lens"])
        lay = d["meta"]["layers"]
        hits, kinds, miss_nw, any_nw, best_nw, H = 0, {}, 0, 0, 0, {}
        items = [it for it in Q.select(d, "probes") if Q.scorable(it) and it["id"] in P2]
        for it in items:
            p = P2[it["id"]]
            h = Q.hit(it.get("best_rank"), 10)
            H[it["id"]] = h
            hits += h
            c = p.get("category")
            kinds.setdefault(c, [0, 0]); kinds[c][0] += h; kinds[c][1] += 1
            words = [w.strip().lower() for w in (p.get("near_wrong") or [])]
            if words and not h:
                miss_nw += 1
                tops = [L["t"][:10] for L in it["layers"]]
                any_nw += any(nw_match(t, words) for T in tops for t in T)
                bl = it.get("best_layer")
                any_b = tops[lay.index(bl)] if bl in lay else []
                best_nw += any(nw_match(t, words) for t in any_b)
        cs = Q.char_stats(items, d["meta"], "best", 10, 6)
        out.update(v2=hits, v2_n=len(items), kinds=kinds, theme=(miss_nw, any_nw, best_nw), rec=cs["recurring"], H=H)
    return out


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    tag, slugs = a[0], a[1:]
    refs = ["jpp_a_lens_u_ce_98k", "a_lens_u_ce_98k"]
    if "--refs" in sys.argv:
        refs = sys.argv[sys.argv.index("--refs") + 1].split(",")
        slugs = [s for s in slugs if s not in refs]
    P2 = json.load(open(f"{R}/probes/probes_v2.json"))
    P2 = {p["id"]: p for p in (P2["probes"] if isinstance(P2, dict) else P2)}
    S = [stats(tag, s, P2) for s in dict.fromkeys(["jpp"] + refs + slugs)]
    R0 = {s["slug"]: s for s in S}
    print("| lens | dev p@10 | dev p@1 | " + " | ".join(t[:5] for t in TASKS) + " | v1 not-next | v2 | theme any / best |"
          + "".join(f" v2 +/- vs {r} |" for r in refs) + " recurring (v2, best layer) |")
    print("|---" * (8 + len(TASKS) + len(refs)) + "|")
    for s in S:
        th = s.get("theme")
        ths = f"{th[1]}/{th[0]} / {th[2]}/{th[0]}" if th else "-"
        pm = []
        for r in refs:
            if "H" in s and "H" in R0.get(r, {}) and r != s["slug"]:
                ra = R0[r]["H"]
                pm.append(f"+{sum(s['H'][i] and not ra.get(i) for i in s['H'])} -{sum(ra.get(i) and not s['H'][i] for i in s['H'])}")
            else:
                pm.append("")
        rec = ", ".join(f"{w} {c}" for w, c in s.get("rec", [])[:5])
        print(f"| {s.get('name', s['slug'])} | {100 * s['p10']:.1f} | {100 * s['p1']:.1f} | " if "p10" in s else
              f"| {s.get('name', s['slug'])} | - | - | ", end="")
        print(" | ".join(f"{100 * s['tasks'].get(t, 0):.0f}" for t in TASKS) if "tasks" in s else " | ".join("-" for _ in TASKS),
              end="")
        print(f" | {s.get('v1', '-')} | {s.get('v2', '-')} | {ths} | " + " | ".join(pm) + f" | {rec} |")
    if "--kinds" in sys.argv:
        kinds = sorted({k for s in S for k in s.get("kinds", {})})
        print("\n| v2 kind | n | " + " | ".join(s.get("name", s["slug"]) for s in S) + " |")
        print("|---|---|" + "---|" * len(S))
        for k in kinds:
            n = next(s["kinds"][k][1] for s in S if k in s.get("kinds", {}))
            print(f"| {k} | {n} | " + " | ".join(str(s.get("kinds", {}).get(k, ["-"])[0]) for s in S) + " |")


if __name__ == "__main__":
    main()
