"""x1: merge blind reading codes with the key.

  python3 scripts/x1/x1_reading_merge.py [batch=table256]
Reads runs/x1/reading/<batch>_codes_<reader>.json (list of {"item": <1-based item number>, "code": <blind code>,
"best": <category>, "L24": <category>}) for every reader file present, and <batch>_key.json (item name -> code -> lens).
Writes runs/x1/reading/<batch>_summary.md:
  per lens, share of items in each category for the best-layer list and the L24 list (each reader, and their mean);
  agreement between the first two readers (raw share and Cohen's kappa), overall and per lens, for each list.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

D = Path("/workspace/o-lens-improvement/runs/x1/reading")
CATS = ["names it", "near", "scene", "copy", "next words", "junk", "rival", "nothing readable"]
LISTS = ("best", "L24")


def norm(c):
    c = str(c).strip().lower()
    if c not in CATS:
        raise ValueError(f"unknown category {c!r} (allowed: {CATS})")
    return c


def kappa(pairs):
    n = len(pairs)
    if n == 0:
        return float("nan"), float("nan")
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[c] * cb[c] for c in CATS) / n / n
    return po, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def main(batch):
    key = json.loads((D / f"{batch}_key.json").read_text())
    names = list(key)  # item order = file order = item numbers 1..N
    files = sorted(D.glob(f"{batch}_codes_*.json"))
    readers = [f.stem.split("_codes_", 1)[1] for f in files]
    lab = {}  # (reader, list) -> {(item name, lens): category}
    lenses = []
    for r, f in zip(readers, files):
        for lst in LISTS:
            lab[(r, lst)] = {}
        for x in json.loads(f.read_text()):
            item = names[int(x["item"]) - 1]
            lens = key[item][x["code"]]
            if lens not in lenses:
                lenses.append(lens)
            for lst in LISTS:
                lab[(r, lst)][(item, lens)] = norm(x[lst])
    L = [f"# Blind reading summary: {batch}", "", f"Readers: {', '.join(readers)}. Items: {len(names)}. "
         "Cells: share of the lens's coded items in each category (%).", ""]
    for lst in LISTS:
        L += [f"## {lst} list", "", "| lens | reader | n | " + " | ".join(CATS) + " |", "|---|---|---|" + "---|" * len(CATS)]
        for lens in lenses:
            shares = []
            for r in readers:
                v = [c for (it, ln), c in lab[(r, lst)].items() if ln == lens]
                cnt = Counter(v)
                sh = [100 * cnt[c] / len(v) if v else 0 for c in CATS]
                shares.append(sh)
                L.append(f"| {lens} | {r} | {len(v)} | " + " | ".join(f"{x:.0f}" for x in sh) + " |")
            if len(readers) > 1:
                m = [sum(s[i] for s in shares) / len(shares) for i in range(len(CATS))]
                L.append(f"| {lens} | mean | | " + " | ".join(f"{x:.0f}" for x in m) + " |")
        L.append("")
    if len(readers) >= 2:
        a, b = readers[:2]
        L += [f"## Agreement ({a} vs {b})", "", "| lens | list | n | raw agreement | Cohen's kappa |", "|---|---|---|---|---|"]
        for lst in LISTS:
            A, B = lab[(a, lst)], lab[(b, lst)]
            common = sorted(set(A) & set(B))
            po, k = kappa([(A[x], B[x]) for x in common])
            L.append(f"| all | {lst} | {len(common)} | {100 * po:.0f}% | {k:.2f} |")
            for lens in lenses:
                cc = [x for x in common if x[1] == lens]
                po, k = kappa([(A[x], B[x]) for x in cc])
                L.append(f"| {lens} | {lst} | {len(cc)} | {100 * po:.0f}% | {k:.2f} |")
    (D / f"{batch}_summary.md").write_text("\n".join(L) + "\n")
    print("wrote", D / f"{batch}_summary.md")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "table256")
