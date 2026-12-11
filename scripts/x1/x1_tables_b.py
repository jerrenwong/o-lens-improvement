"""x1: the Task 1 result tables from whatever held-out runs exist (rows without an f4 run are listed as missing).

  env -u PYTHONPATH python3 scripts/x1/x1_tables_b.py [64 128 256 ...]     (default 64 128 256)
-> runs/x1/table1_n<N>.md : one target per input. Rows: tuned lens (map next_same), map next_end, J++ single / experts
                            on next_end, A-lens (map asked), AJ++ single / experts on asked, label controls, reference rows.
   runs/x1/table2_n<N>.md : own-horizon rows (J++ next_all single / experts, map next_33) beside the asked rows.
   runs/x1/curves.md      : pooled f4 top-10 / top-1 against n per lens family; draws n128 vs n128_d1 (Jacobian lenses).
Trained maps: CE stage with constants on (file map__<target>__n<N>__ce.pt) in the main rows; ridge and no-constant
versions as extra rows when scored. Contrasts (pre-specified): asked minus next_end per estimator (map, single,
experts); experts minus single per target; AJ++ experts minus A-lens."""
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import x1_table as T  # noqa: E402

R = T.R
REFS = [("logit lens", "x1_9b_ref_logit"), ("J-lens (ours)", "x1_9b_ref_jlens"), ("J++ released", "x1_9b_ref_jpp"),
        ("J++ single, raw text 96", "x1_9b_ref_jppsingle"), ("J++ 8 experts, raw text 96", "x1_9b_ref_jppexperts"),
        ("A-lens 98k (w9)", "x1_9b_ref_alens98k"), ("AJ++ experts stored A5", "x1_9b_ref_ajppA5"),
        ("AJ++ single stored K1", "x1_9b_ref_ajppK1")]
NS = ["64", "128", "256", "512", "1024", "4096", "16384", "all"]


def jpp(e, t, n):
    return f"x1_9b_jpp_{e}__{t}__n{n}"


def mp(t, n, stage="ce", const=True):
    return f"x1_9b_map__{t}__n{n}__{stage}" + ("" if const else "__noconst")


def exists(stem):
    return T.have(stem, "f4")


def render(title, intro, rows, pairs, out):
    rows = [(a, b) for a, b in rows if a]
    have = [(a, b) for a, b in rows if exists(b)]
    miss = [f"{a} (`{b}`)" for a, b in rows if not exists(b)]
    txt = [f"# {title}", "", intro, ""]
    if miss:
        txt += ["Not scored yet: " + "; ".join(miss), ""]
    if have:
        buf = io.StringIO()
        with redirect_stdout(buf):
            txt.append(T.table(have, ""))
            names = dict(have)
            ok = [(a, c) for a, c in pairs if a in names and c in names]
            if ok:
                txt += ["## Pre-specified contrasts (paired bootstrap, r2_boot scheme; test half = test items only)", ""]
                txt.append(T.diff(have, ok, False, ""))
    Path(out).write_text("\n".join(txt) + "\n")
    print("wrote", out, f"({len(have)} rows, {len(miss)} missing)")


def table1(n):
    rows = [(f"tuned lens = map next_same (CE) n{n}", mp("next_same", n)),
            (f"map next_end (CE) n{n}", mp("next_end", n)),
            (f"J++ single next_end n{n}", jpp("single", "next_end", n)),
            (f"J++ experts next_end n{n}", jpp("experts", "next_end", n)),
            (f"A-lens = map asked (CE) n{n}", mp("asked", n)),
            (f"AJ++ single asked n{n}", jpp("single", "asked", n)),
            (f"AJ++ experts asked n{n}", jpp("experts", "asked", n))]
    for t in ("asked_nextword", "asked_reply"):
        rows += [(f"control J++ single {t} n{n}", jpp("single", t, n)), (f"control J++ experts {t} n{n}", jpp("experts", t, n)),
                 (f"control map {t} (CE) n{n}", mp(t, n))]
    for t in ("next_same", "next_end", "asked"):
        rows += [(f"map {t} ridge n{n}", mp(t, n, "ridge")), (f"map {t} CE no constants n{n}", mp(t, n, const=False))]
    rows = [r for r in rows if exists(r[1]) or not r[0].startswith(("control", "map next_same ridge", "map next_end ridge",
                                                                     "map asked ridge", "map next_same CE no", "map next_end CE no",
                                                                     "map asked CE no"))]
    rows += REFS
    nm = {k: v for k, v in rows}
    N = lambda s: next(k for k in nm if k.startswith(s))
    pairs = [(N(f"A-lens = map asked"), N("map next_end (CE)")),
             (N("AJ++ single asked"), N("J++ single next_end")),
             (N("AJ++ experts asked"), N("J++ experts next_end")),
             (N("J++ experts next_end"), N("J++ single next_end")),
             (N("AJ++ experts asked"), N("AJ++ single asked")),
             (N("AJ++ experts asked"), N("A-lens = map asked")),
             (N("map next_end (CE)"), N("tuned lens"))]
    for t in ("asked_nextword", "asked_reply"):
        for e, base in (("single", "AJ++ single asked"), ("experts", "AJ++ experts asked")):
            k = f"control J++ {e} {t} n{n}"
            if k in nm:
                pairs.append((N(base), k))
    render(f"x1 Table 1, n = {n}: one target per input (9B, held-out)",
           "Estimator rows x target columns of the plan, one row per cell; trained maps = CE stage with constants unless "
           "the row says otherwise. Contrasts: asked minus next_end per estimator; experts minus single (next_end, asked); "
           "AJ++ experts minus A-lens; (extra) map next_end minus tuned lens; asked minus each label control.",
           rows, pairs, R / f"runs/x1/table1_n{n}.md")


def table2(n):
    rows = [(f"J++ single next_all n{n}", jpp("single", "next_all", n)), (f"J++ experts next_all n{n}", jpp("experts", "next_all", n)),
            (f"map next_33 (CE) n{n}", mp("next_33", n)),
            (f"AJ++ single asked n{n}", jpp("single", "asked", n)), (f"AJ++ experts asked n{n}", jpp("experts", "asked", n)),
            (f"A-lens = map asked (CE) n{n}", mp("asked", n)), ("J++ released", "x1_9b_ref_jpp")]
    nm = dict(rows)
    pairs = [(f"AJ++ single asked n{n}", f"J++ single next_all n{n}"), (f"AJ++ experts asked n{n}", f"J++ experts next_all n{n}"),
             (f"A-lens = map asked (CE) n{n}", f"map next_33 (CE) n{n}"),
             (f"J++ experts next_all n{n}", f"J++ single next_all n{n}")]
    render(f"x1 Table 2, n = {n}: own-horizon targets beside asked (9B, held-out)",
           "Own horizon: J++ next_all (input token through the continuation), trained map next_33 (averaged next-token "
           "distributions). Contrasts: asked minus own horizon per estimator; experts minus single on next_all.",
           rows, pairs, R / f"runs/x1/table2_n{n}.md")


def pooled(stem):
    if not exists(stem):
        return None
    return T.scores(stem, "f4", "filtered", 10)["pooled"], T.scores(stem, "f4", "filtered", 1)["pooled"]


def curves():
    fams = [(f"map {t} {st}{'' if c else ' no const'}", lambda n, t=t, st=st, c=c: mp(t, n, st, c))
            for t in ("next_same", "next_end", "asked", "next_33", "asked_nextword", "asked_reply") for st in ("ce", "ridge") for c in (True, False)]
    fams += [(f"J++ {e} {t}", lambda n, e=e, t=t: jpp(e, t, n))
             for t in ("next_all", "next_end", "asked", "asked_nextword", "asked_reply") for e in ("single", "experts")]
    L = ["# x1 curves: pooled held-out score against n (9B, full filter f4, top-10 / top-1 in %)", "",
         "| lens family | " + " | ".join(f"n{n}" for n in NS) + " |", "|---|" + "---|" * len(NS)]
    for name, f in fams:
        cells = [pooled(f(n)) for n in NS]
        if not any(cells):
            continue
        L.append(f"| {name} | " + " | ".join(f"{100*c[0]:.1f} / {100*c[1]:.1f}" if c else "" for c in cells) + " |")
    L += ["", "## Fit noise: two disjoint draws (n128 minus n128_d1; n256 minus n256_d1 where scored; paired bootstrap)", ""]
    named, pairs = [], []
    for t in ("next_all", "next_end", "asked", "asked_nextword", "asked_reply"):
        for e in ("single", "experts"):
            for n in ("128", "256"):
                a, b = jpp(e, t, n), jpp(e, t, f"{n}_d1")
                if exists(a) and exists(b):
                    named += [(f"{e} {t} n{n} d0", a), (f"{e} {t} n{n} d1", b)]
                    pairs.append((f"{e} {t} n{n} d0", f"{e} {t} n{n} d1"))
    if pairs:
        buf = io.StringIO()
        with redirect_stdout(buf):
            L.append(T.diff(named, pairs, False, ""))
    else:
        L.append("No draw pair scored yet.")
    L += ["", "## Label controls: asked minus asked_nextword / asked_reply at each size (paired bootstrap)", ""]
    named, pairs = [], []
    for n in ("64", "128", "256"):
        for e in ("single", "experts"):
            a = jpp(e, "asked", n)
            if not exists(a):
                continue
            for t in ("asked_nextword", "asked_reply"):
                c = jpp(e, t, n)
                if exists(c):
                    named += [(f"{e} asked n{n}", a), (f"{e} {t} n{n}", c)]
                    pairs.append((f"{e} asked n{n}", f"{e} {t} n{n}"))
    named = list(dict.fromkeys(named))
    if pairs:
        buf = io.StringIO()
        with redirect_stdout(buf):
            L.append(T.diff(named, pairs, False, ""))
    else:
        L.append("No control pair scored yet.")
    L += ["", "## Label controls at n = 256 with both draws: asked minus control, all four draw pairings (paired bootstrap)", ""]
    named, pairs, means = [], [], []
    for e in ("single", "experts"):
        for c in ("asked_nextword", "asked_reply"):
            got = []
            for da in ("256", "256_d1"):
                for dc in ("256", "256_d1"):
                    a, b = jpp(e, "asked", da), jpp(e, c, dc)
                    if exists(a) and exists(b):
                        na, nb = f"{e} asked {da}", f"{e} {c} {dc}"
                        named += [(na, a), (nb, b)]
                        pairs.append((na, nb))
                        pa, pb = pooled(a), pooled(b)
                        got.append((100 * (pa[0] - pb[0]), 100 * (pa[1] - pb[1])))
            if got:
                means.append(f"- {e} asked minus {c}: mean over {len(got)} pairings top-10 {sum(g[0] for g in got) / len(got):+.1f}, "
                             f"top-1 {sum(g[1] for g in got) / len(got):+.1f} (pairings: "
                             + ", ".join(f"{g[0]:+.1f}" for g in got) + " on top-10)")
    named = list(dict.fromkeys(named))
    if pairs:
        buf = io.StringIO()
        with redirect_stdout(buf):
            L.append(T.diff(named, pairs, False, ""))
        L += [""] + means
    else:
        L.append("No pairing scored yet.")
    L += ["", "## Trained maps: asked minus asked_nextword at each size (CE, constants on; paired bootstrap)", ""]
    named, pairs = [], []
    for n in NS:
        a, c = mp("asked", n), mp("asked_nextword", n)
        if exists(a) and exists(c):
            named += [(f"map asked n{n}", a), (f"map asked_nextword n{n}", c)]
            pairs.append((f"map asked n{n}", f"map asked_nextword n{n}"))
    if pairs:
        buf = io.StringIO()
        with redirect_stdout(buf):
            L.append(T.diff(named, pairs, False, ""))
    else:
        L.append("No map asked_nextword run scored yet.")
    (R / "runs/x1/curves.md").write_text("\n".join(L) + "\n")
    print("wrote curves.md")


def table3():
    """Plateau table: each estimator where its curve is flat or at its largest size."""
    rows = []
    for t in ("next_same", "next_end", "asked"):
        rows += [(f"map {t} all (CE)", mp(t, "all")), (f"map {t} all (CE, no const)", mp(t, "all", const=False))]
    for t in ("next_end", "next_all", "asked", "asked_nextword", "asked_reply"):
        for e in ("single", "experts"):
            rows.append((f"J++ {e} {t} n256", jpp(e, t, "256")))
    rows += REFS
    pairs = [("map asked all (CE)", "map next_same all (CE)"),
             ("J++ single asked n256", "J++ single next_end n256"), ("J++ experts asked n256", "J++ experts next_end n256"),
             ("J++ experts next_end n256", "J++ single next_end n256"), ("J++ experts asked n256", "J++ single asked n256"),
             ("J++ experts asked n256", "map asked all (CE)")]
    render("x1 Table 3: plateau (9B, held-out)",
           "Trained maps at n = all (constants on and off); Jacobian lenses at n = 256 (their curves are flat from 64 to 256); "
           "reference rows. Six pre-specified contrasts: asked minus next per estimator (trained map: next_same; Jacobians: "
           "next_end), experts minus single per target, AJ++ experts minus the trained A-lens (all).",
           rows, pairs, R / "runs/x1/table3_plateau.md")
    # extra contrasts (not pre-specified), appended below
    ex_rows = [("map asked all (CE)", mp("asked", "all")), ("J++ experts next_all n256", jpp("experts", "next_all", "256")),
               ("J++ released", "x1_9b_ref_jpp"), ("A-lens 98k (w9)", "x1_9b_ref_alens98k"),
               ("map asked_nextword all (CE)", mp("asked_nextword", "all")), ("map asked n16384 (CE)", mp("asked", "16384")),
               ("map asked_nextword n16384 (CE)", mp("asked_nextword", "16384"))]
    ex_pairs = [("map asked all (CE)", "J++ experts next_all n256"), ("map asked all (CE)", "J++ released"),
                ("map asked all (CE)", "A-lens 98k (w9)"), ("J++ experts next_all n256", "J++ released"),
                ("map asked all (CE)", "map asked_nextword all (CE)"), ("map asked n16384 (CE)", "map asked_nextword n16384 (CE)")]
    have = [r for r in ex_rows if exists(r[1])]
    hn = dict(have)
    ok = [p for p in ex_pairs if p[0] in hn and p[1] in hn]
    extra = "\n## Extra contrasts (not pre-specified)\n\n"
    if ok:
        buf = io.StringIO()
        with redirect_stdout(buf):
            extra += T.diff(have, ok, False, "")
    missing = [f"{a} - {c}" for a, c in ex_pairs if (a, c) not in ok]
    if missing:
        extra += "\nNot scored yet: " + "; ".join(missing) + "\n"
    extra += "\n(Mean over layers is not bootstrapped: r2_boot's statistic is the best-over-layers score.)\n"
    p3 = R / "runs/x1/table3_plateau.md"
    p3.write_text(p3.read_text() + extra)
    # two draws side by side at 256
    dl = ["\n## Two draws at n = 256 (pooled f4 top-10 / top-1, %; d1 = second disjoint draw)\n",
          "| row | draw 0 | draw 1 |", "|---|---|---|"]
    for t in ("next_end", "next_all", "asked"):
        for e in ("single", "experts"):
            c = []
            for st in (jpp(e, t, "256"), jpp(e, t, "256_d1")):
                p_ = pooled(st)
                c.append(f"{100*p_[0]:.1f} / {100*p_[1]:.1f}" if p_ else "not scored yet")
            dl.append(f"| J++ {e} {t} | {c[0]} | {c[1]} |")
    p3 = R / "runs/x1/table3_plateau.md"
    p3.write_text(p3.read_text() + "\n".join(dl) + "\n")
    # smallest n where the trained A-lens's interval vs AJ++ experts n256 includes 0
    named, prs = [("AJ++ experts n256", jpp("experts", "asked", "256"))], []
    for n in NS:
        if exists(mp("asked", n)):
            named.append((f"map asked n{n}", mp("asked", n)))
            prs.append((f"map asked n{n}", "AJ++ experts n256"))
    if exists(named[0][1]) and prs:
        stems = dict(named)
        runs = [f"{stems[x]}_f4_heldout" for x in dict.fromkeys(x for p in prs for x in p)]
        point, boots = T.boot(runs, "filtered", 10)
        import numpy as np
        out, first = [], None
        j = runs.index(f"{stems['AJ++ experts n256']}_f4_heldout")
        for a, _ in prs:
            i = runs.index(f"{stems[a]}_f4_heldout")
            d = boots[:, i] - boots[:, j]
            lo, hi = np.percentile(d, 2.5), np.percentile(d, 97.5)
            out.append(f"{a}: {100*(point[i]-point[j]):+.1f} [{100*lo:+.1f}, {100*hi:+.1f}]")
            if first is None and lo <= 0 <= hi or (first is None and lo > 0):
                first = a
        txt = Path(R / "runs/x1/table3_plateau.md").read_text()
        txt += ("\n## Trained A-lens (map asked, CE) minus AJ++ experts n256, pooled full-filter top-10, by n\n\n"
                + "\n".join("- " + x for x in out)
                + f"\n\nSmallest n at which the interval includes 0 (or lies above): {first or 'none yet'}.\n")
        Path(R / "runs/x1/table3_plateau.md").write_text(txt)


if __name__ == "__main__":
    for n in (sys.argv[1:] or ["64", "128", "256"]):
        table1(n)
        table2(n)
    curves()
    table3()
