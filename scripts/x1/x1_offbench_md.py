"""x1: runs/x1/offbench.md from runs/x1/offbench/*.json (written by x1_offbench.py) and the benchmark runs.

  env -u PYTHONPATH python3 scripts/x1/x1_offbench_md.py
Per main lens: off-benchmark agreement on the 2,000 unused pool rows (ids 0..1999), mean over the 7 read layers and per
layer: next10 (overlap of the lens top-10 with the model's own top-10 next tokens), real32 (share of the lens top-10
that occurs among the real next 32 tokens), asked10 (overlap with the model's top-10 asked answers), asked1 (the asked
top-1 is in the lens top-10); next to the benchmark score (held-out pooled, f4 top-10). Spearman rank correlations
between the benchmark score and each off-benchmark measure (mean over layers) across the lenses.
"""
import json
from pathlib import Path

R = Path("/workspace/o-lens-improvement")
D = R / "runs/x1/offbench"
LAYERS = ["4", "8", "12", "16", "20", "24", "28"]
KEYS = ["next10", "real32", "asked10", "asked1"]
# (display, offbench json stem, benchmark run stem)
ROWS = [("map asked all (CE)", "map__asked__nall__ce", "x1_9b_map__asked__nall__ce"),
        ("map asked all (CE, no const)", "map__asked__nall__ce__noconst", "x1_9b_map__asked__nall__ce__noconst"),
        ("map asked_nextword all (CE)", "map__asked_nextword__nall__ce", "x1_9b_map__asked_nextword__nall__ce"),
        ("map asked_nextword all (CE, no const)", "map__asked_nextword__nall__ce__noconst", "x1_9b_map__asked_nextword__nall__ce__noconst"),
        ("map next_same all (CE)", "map__next_same__nall__ce", "x1_9b_map__next_same__nall__ce"),
        ("map next_same all (CE, no const)", "map__next_same__nall__ce__noconst", "x1_9b_map__next_same__nall__ce__noconst"),
        ("map next_end all (CE)", "map__next_end__nall__ce", "x1_9b_map__next_end__nall__ce"),
        ("map next_end all (CE, no const)", "map__next_end__nall__ce__noconst", "x1_9b_map__next_end__nall__ce__noconst")]
for t in ("next_end", "next_all", "asked", "asked_nextword", "asked_reply"):
    for e in ("single", "experts"):
        ROWS.append((f"J++ {e} {t} n256", f"jpp_{e}__{t}__n256__noconst", f"x1_9b_jpp_{e}__{t}__n256"))
ROWS += [("J++ released", "ref__released_jpp__noconst", "x1_9b_ref_jpp"), ("logit lens", "x1_identity_9b__noconst", "x1_9b_ref_logit")]


def bench(stem):
    p = R / "auto/runs" / f"{stem}_f4_heldout/summary.json"
    return json.loads(p.read_text())["pass10"] if p.exists() else None


def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for k in range(i, j + 1):
                r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    a, b = rk(x), rk(y)
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    den = (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b)) ** 0.5
    return num / den if den else float("nan")


def main():
    have = []
    for nm, ob, bs in ROWS:
        f = D / f"{ob}.json"
        if not f.exists():
            continue
        o = json.loads(f.read_text())
        L = o["layers"]
        mean = {k: sum(L[l][k] for l in LAYERS) / len(LAYERS) for k in KEYS}
        have.append((nm, o["n_rows"], mean, L, bench(bs)))
    refs = {}
    for nm in ("model_next", "model_asked"):
        g = sorted(D.glob(f"ref__{nm}__*.json"))
        if g:
            refs[nm] = json.loads(g[0].read_text())["layers"]["final"]
    sc = [h for h in have if h[4] is not None]
    corr = {k: spearman([h[4] for h in sc], [h[2][k] for h in sc]) for k in KEYS} if len(sc) > 2 else {}
    L = ["# x1 off-benchmark check (9B, 2,000 unused pool rows, read at the last prefix token, full filter)", ""]
    if corr:
        a, n = corr["asked10"], corr["next10"]
        word = lambda r: "agrees with" if r > 0.5 else ("is unrelated" if abs(r) < 0.3 else ("runs opposite" if r < -0.3 else "agrees weakly"))
        L += [f"**In one sentence:** the benchmark's ranking of these lenses {word(a)} to their off-benchmark agreement with the "
              f"model's asked answers (rho {a:+.2f}) and {word(n)} to their agreement with its real next tokens (rho {n:+.2f}).", ""]
        L += [f"**Benchmark ranking vs off-benchmark agreement (Spearman over {len(sc)} lenses, mean over layers):** "
              f"with the model's asked answers rho = {corr['asked10']:.2f} (asked10) / {corr['asked1']:.2f} (asked1); "
              f"with the model's own next tokens rho = {corr['next10']:.2f} (next10) / {corr['real32']:.2f} (real next 32 tokens).", ""]
    L += ["Measures (x1_offbench.py): next10 = overlap of the lens top-10 with the model's own top-10 next tokens; real32 = share "
          "of the lens top-10 found among the real next 32 tokens; asked10 = overlap with the model's top-10 answers to the "
          "unstated-word question; asked1 = share of rows whose asked top-1 is in the lens top-10. Benchmark = held-out pooled "
          "f4 top-10 (%).", ""]
    if refs:
        L.append("Reference (the model's own lists): " + "; ".join(
            f"{nm}: " + ", ".join(f"{k} {v[k]:.3f}" for k in KEYS) for nm, v in refs.items()))
        L.append("")
    L += ["## Mean over the 7 read layers", "", "| lens | rows | benchmark top-10 | next10 | real32 | asked10 | asked1 |", "|---|---|---|---|---|---|---|"]
    for nm, n, m, _, b in have:
        L.append(f"| {nm} | {n} | {'' if b is None else f'{100 * b:.1f}'} | " + " | ".join(f"{m[k]:.3f}" for k in KEYS) + " |")
    for k in KEYS:
        L += ["", f"## Per layer: {k}", "", "| lens | " + " | ".join(f"L{l}" for l in LAYERS) + " |", "|---|" + "---|" * len(LAYERS)]
        for nm, _, _, Ly, _ in have:
            L.append(f"| {nm} | " + " | ".join(f"{Ly[l][k]:.3f}" for l in LAYERS) + " |")
    missing = [nm for nm, ob, _ in ROWS if not (D / f"{ob}.json").exists()]
    if missing:
        L += ["", "Not computed yet: " + "; ".join(missing)]
    (R / "runs/x1/offbench.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:12]))


if __name__ == "__main__":
    main()
