"""ug1 data (runs/ug1/SPEC.md): TwoHopFact HALF A primary items, and the entity set (27 mentioned + 27 needed).
The half filter is the FIRST operation on the item file: half-B items never leave load_half_a().
"""
import hashlib
import json
import re

R = "/workspace/o-lens-improvement"
EXCLUDED_NE = {"ne-15", "ne-24", "ne-29"}  # next-word items, excluded in runs/q1/report_d2_9b.md


def half_of(bridge):
    return "A" if int(hashlib.md5(bridge.strip().lower().encode()).hexdigest()[0], 16) % 2 == 0 else "B"


def load_half_a():
    """Half A, primary set (bridge_single), file order."""
    items = [it for it in json.load(open(f"{R}/.hf27/twohop/items_9b.json")) if half_of(it["bridge"]) == "A"]
    return [it for it in items if it["bridge_single"]]


def needed_from_spec():
    """The 27 'needed' prompts, parsed from the committed runs/ug1/SPEC.md table (single source of truth)."""
    rows = []
    for line in open(f"{R}/runs/ug1/SPEC.md", encoding="utf-8"):
        m = re.match(r"\| (nd-\d\d) \| (.+?) \| (.+?) \| (.+?) \|$", line.strip())
        if m:
            rows.append(dict(id=m[1], text=m[2], capitals=[s.strip() for s in m[3].split(",")],
                             accepted=[s.strip() for s in m[4].split(",")]))
    assert len(rows) == 27, len(rows)
    return rows


def entity_sets():
    ne = json.load(open(f"{R}/runs/q1/named_entities.json", encoding="utf-8"))
    mentioned = [dict(id=p["id"], text=p["text"], accepted=p["accepted"]) for p in ne if p["id"] not in EXCLUDED_NE]
    assert len(mentioned) == 27
    needed = needed_from_spec()
    mids = {p["id"][3:]: p["accepted"] for p in mentioned}
    for r in needed:
        assert mids[r["id"][3:]] == r["accepted"], r["id"]
    return mentioned, needed


if __name__ == "__main__":
    a = load_half_a()
    m, n = entity_sets()
    print(f"half A primary items: {len(a)}; entity mentioned {len(m)}, needed {len(n)}")
