"""Tab A data of the lens visualizer: every lens dump on probes v2, top-10 per layer, hit / near / theme marks.

Usage (hub, python3 stdlib):
  python3 /workspace/o-lens-improvement/scripts/viz/build_probes.py [--manifest scripts/viz/lenses.json]
      [--out /workspace/fleet/projects/o-lens/viz/data/probes.json] [--check] [--dry]
Inputs: every *.json qual dump in the manifest's "dumps" folder (format: scripts/qual/qualfmt.py) and the probe file.
Lenses listed in the manifest keep its order and names; a dump not listed and not in "skip" is added at the end
under its meta.lens name (so a new dump appears after a plain re-run). --check prints found counts per lens and kind.
Output (compact JSON):
  {"k", "layers", "kinds", "default_a", "default_b", "items": [{id, kind, diff, text, acc, near, theme, note, model}],
   "lenses": [{slug, name, strongest, lens, file, by_id: {id: {bl, br, L: [[t10, r, h, hp, nh, th], ...]}}}]}
  t10 = top-10 tokens at that layer; r = best accepted rank (any depth, may exceed 10); h / hp / nh / th = indices in
  t10 of accepted / accepted-by-first-piece / near / theme (near_wrong) tokens. "found" = best_rank <= k.
"""
import argparse
import json
import os
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, os.path.join(R, "scripts", "qual"))
import qualfmt  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--manifest", default=os.path.join(R, "scripts/viz/lenses.json"))
ap.add_argument("--out", default="/workspace/fleet/projects/o-lens/viz/data/probes.json")
ap.add_argument("--check", action="store_true")
ap.add_argument("--dry", action="store_true", help="do not write the output file")
a = ap.parse_args()

man = json.load(open(a.manifest))
K = int(man.get("k", 10))
probes = json.load(open(os.path.join(R, man["probes"])))["probes"]
P = {p["id"]: p for p in probes}
ddir = os.path.join(R, man["dumps"])
files = sorted(f for f in os.listdir(ddir) if f.endswith(".json"))
slugs = [f[:-5] for f in files]
listed = [l for l in man["lenses"] if l["slug"] in slugs]
missing = [l["slug"] for l in man["lenses"] if l["slug"] not in slugs]
if missing:
    print("manifest lenses without a dump (left out):", ", ".join(missing), file=sys.stderr)
extra = [s for s in slugs if s not in {l["slug"] for l in man["lenses"]} and s not in set(man.get("skip", []))]


def theme_idx(top, words):
    keys = {qualfmt.normal_form(w) for w in words if w and " " not in w.strip()}
    return [i for i, t in enumerate(top) if qualfmt.normal_form(t) in keys]


def cut(idx):
    return [i for i in (idx or []) if i < K]


lenses, layers0, model_of = [], None, {}
order = [(l["slug"], l) for l in listed] + [(s, None) for s in extra]
for slug, entry in order:
    d = qualfmt.load(os.path.join(ddir, slug + ".json"))
    meta = d["meta"]
    if layers0 is None:
        layers0 = meta["layers"]
    elif meta["layers"] != layers0:
        print(f"{slug}: layers {meta['layers']} differ from {layers0}", file=sys.stderr)
    by = {}
    for it in d["items"]:
        if it["id"] not in P:
            continue
        p = P[it["id"]]
        L = []
        for e in it["layers"]:
            top = e["t"][:K]
            L.append([top, e.get("r"), cut(e.get("h")), cut(e.get("hp")), cut(e.get("nh")),
                      theme_idx(top, p.get("near_wrong") or [])])
        by[it["id"]] = {"bl": it.get("best_layer"), "br": it.get("best_rank"), "L": L}
        if it.get("model") and it["id"] not in model_of:
            m = it["model"]
            model_of[it["id"]] = {"next": (m.get("next") or [])[:10], "knows": (m.get("knows") or [])[:10],
                                  "knows_rank": m.get("knows_rank")}
    lenses.append({"slug": slug, "name": (entry or {}).get("name") or meta.get("lens") or slug,
                   "strongest": bool((entry or {}).get("strongest")), "lens": meta.get("lens"),
                   "file": os.path.join(man["dumps"], slug + ".json"), "layers": meta["layers"], "by_id": by})
    print(f"lens {slug}: {len(by)} items" + ("" if entry else " (not in manifest: added at the end)"), file=sys.stderr)

items = []
for p in probes:
    items.append({"id": p["id"], "kind": p["category"], "diff": p.get("difficulty"), "text": p["text"],
                  "acc": p.get("accepted") or [], "near": p.get("near") or [], "theme": p.get("near_wrong") or [],
                  "note": p.get("note") or "", "model": model_of.get(p["id"])})
kinds = []
for p in probes:
    if p["category"] not in kinds:
        kinds.append(p["category"])
strong = next((l["slug"] for l in lenses if l["strongest"]), lenses[-1]["slug"] if lenses else None)
out = {"k": K, "layers": layers0, "kinds": kinds, "default_a": man.get("default_a", "jpp"), "default_b": strong,
       "model": "Qwen3.5-9B", "items": items, "lenses": lenses}
s = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
if not a.dry:
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(s)
print(f"{'built' if a.dry else 'wrote'} {a.out} ({len(s) / 1e6:.2f} MB, {len(lenses)} lenses, {len(items)} probes)", file=sys.stderr)


def found(lens, pid):
    e = lens["by_id"].get(pid)
    return bool(e) and e["br"] is not None and e["br"] <= K


def counts():
    """{slug: {kind: [found, n]}} over scorable probes (accepted words, not controls); 'all' = total."""
    res = {}
    for l in lenses:
        c = {}
        for it in items:
            if not it["acc"]:
                continue
            for key in (it["kind"], "all"):
                c.setdefault(key, [0, 0])
                c[key][1] += 1
                c[key][0] += found(l, it["id"])
        res[l["slug"]] = c
    return res


if a.check:
    print(json.dumps(counts()))
