"""'Our probes' tab of the lens visualizer (9B, self-written prompts): two sets in the shared tab shape (qualtab.py).
  v2 = probes/probes_v2.json (hard probes), dumps runs/qual/9b_v2, every curated lens in scripts/viz/lenses.json;
  v1 = probes/probes_v1.json, only the probes whose concept is NOT among the model's own next-token top 10 (is_next False:
       finding those is not next-word prediction), dumps runs/qual/9b, the curated lenses that have a v1 dump.
Usage (hub, python3 stdlib):
  python3 scripts/viz/build_probes.py [--manifest scripts/viz/lenses.json]
      [--out /workspace/fleet/projects/o-lens/viz/data/probes.json] [--check] [--dry]
A v2 dump not listed in the manifest and not in "skip" is added at the end under its meta.lens name.
Score = found share over scorable probes (found = an accepted form in the top 10 at any layer, f4), 95% percentile
bootstrap (5000 draws, probes resampled within kind, seed 0). Controls (no accepted word) are units with outcome "x".
Output: {"sets": [v2, v1]}. --check prints {set: {slug: {kind: [found, n]}}} (for test_viz.js).
"""
import argparse
import json
import os
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, os.path.join(R, "scripts", "viz"))
import qualtab  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--manifest", default=os.path.join(R, "scripts/viz/lenses.json"))
ap.add_argument("--out", default="/workspace/fleet/projects/o-lens/viz/data/probes.json")
ap.add_argument("--check", action="store_true")
ap.add_argument("--dry", action="store_true", help="do not write the output file")
a = ap.parse_args()

man = json.load(open(a.manifest))
K = int(man.get("k", 10))
SETS = [dict(id="v2", label="v2: hard probes", dumps=man["dumps"], probes=man["probes"], subset=None, extra=True),
        dict(id="v1", label="v1: not next word", dumps="runs/qual/9b", probes="probes/probes_v1.json", subset="not_next", extra=False)]


def build_set(cfg):
    probes = json.load(open(os.path.join(R, cfg["probes"])))["probes"]
    P = {p["id"]: p for p in probes}
    ddir = os.path.join(R, cfg["dumps"])
    have = {f[:-5] for f in os.listdir(ddir) if f.endswith(".json")}
    order = [(l["slug"], l) for l in man["lenses"] if l["slug"] in have]
    if cfg["extra"]:
        known = {l["slug"] for l in man["lenses"]} | set(man.get("skip", []))
        order += [(s, None) for s in sorted(have - known)]
    lenses, views, layers, model_of, is_next = [], {}, None, {}, {}
    for slug, entry in order:
        d = qualtab.qualfmt.load(os.path.join(ddir, slug + ".json"))
        meta = d["meta"]
        if meta.get("probes_file") != cfg["probes"]:
            print(f"[{cfg['id']}] {slug}: probes file {meta.get('probes_file')} (left out)", file=sys.stderr)
            continue
        if layers is None:
            layers = meta["layers"]
        elif meta["layers"] != layers:
            print(f"[{cfg['id']}] {slug}: layers {meta['layers']} differ from {layers}", file=sys.stderr)
        v = {}
        for it in d["items"]:
            if it.get("set", "probes") != "probes" or it["id"] not in P:
                continue
            v[it["id"]] = qualtab.view(it, K, P[it["id"]].get("near_wrong") or [])
            if it.get("model") and it["id"] not in model_of:
                m = it["model"]
                model_of[it["id"]] = {"next": (m.get("next") or [])[:10], "knows": (m.get("knows") or [])[:10],
                                      "knows_rank": m.get("knows_rank")}
            if it["id"] not in is_next and "is_next" in it:
                is_next[it["id"]] = it["is_next"]
        views[slug] = v
        lenses.append({"slug": slug, "name": (entry or {}).get("name") or meta.get("lens") or slug,
                       "strongest": bool((entry or {}).get("strongest")), "lam": None, "file": os.path.join(cfg["dumps"], slug + ".json")})
        b = meta.get("built", "")
        if "lam = " in b:
            lenses[-1]["lam"] = float(b.split("lam = ")[1].split(";")[0])
    keep = [p for p in probes if cfg["subset"] != "not_next" or is_next.get(p["id"]) is False]
    kinds = []
    for p in keep:
        if p["category"] not in kinds:
            kinds.append(p["category"])
    ci = {k: i for i, k in enumerate(kinds)}
    units = {"id": [p["id"] for p in keep], "item": [p["id"] for p in keep], "cat": [ci[p["category"]] for p in keep]}
    out, cs = {}, {}
    for l in lenses:
        s = l["slug"]
        rows = [(p["category"], p["id"], int(qualtab.found((views[s].get(p["id"]) or {}).get("br"), K))) for p in keep if p.get("accepted")]
        l["v"] = qualtab.metric(rows, "micro")
        l["lo"], l["hi"] = qualtab.boot(rows, "micro", 5000, 0)
        l["n"], l["reg"], l["reg_run"], l["dots"] = len(rows), None, None, []
        cs[s] = {k: [x[0], x[1]] for k, x in qualtab.cat_scores(rows, "micro").items()}
        out[s] = "".join("x" if not p.get("accepted") else ("-" if p["id"] not in views[s] else
                         "1" if qualtab.found(views[s][p["id"]]["br"], K) else "0") for p in keep)
    items = [{"id": p["id"], "item": p["id"], "cat": p["category"], "diff": p.get("difficulty"), "text": p["text"],
              "gold": p.get("accepted") or [], "near": p.get("near") or [], "theme": p.get("near_wrong") or [],
              "note": p.get("note") or "", "model": model_of.get(p["id"])} for p in keep]
    keepids = set(units["id"])
    views = {s: {i: v for i, v in vv.items() if i in keepids} for s, vv in views.items()}
    strong = next((l["slug"] for l in lenses if l["strongest"]), lenses[-1]["slug"])
    n_sc = sum(1 for p in keep if p.get("accepted"))
    note = (f"Qwen3.5-9B · {len(keep)} probes ({n_sc} scored" + (f", {len(keep) - n_sc} controls" if len(keep) > n_sc else "")
            + ") · found = accepted word in the top 10 at any layer (f4)"
            + (" · only probes whose word is not in the model's own next-token top 10" if cfg["subset"] else ""))
    print(f"[{cfg['id']}] {len(lenses)} lenses, {len(keep)} probes", file=sys.stderr)
    return {"id": cfg["id"], "label": cfg["label"], "model": "Qwen3.5-9B", "metric": "found", "k": K, "layers": layers,
            "note": note, "cats": [{"key": k, "name": k, "desc": ""} for k in kinds], "lenses": lenses,
            "sel": [{"slug": l["slug"], "name": l["name"], "lens": l["slug"]} for l in lenses],
            "default_a": man.get("default_a", "jpp"), "default_b": strong, "cat_scores": cs, "units": units, "out": out,
            "items": items, "views": views}


sets = [build_set(c) for c in SETS]
s = json.dumps({"sets": sets}, ensure_ascii=False, separators=(",", ":"))
if not a.dry:
    with open(a.out, "w", encoding="utf-8") as f:  # in place
        f.write(s)
print(f"{'built' if a.dry else 'wrote'} {a.out} ({len(s) / 1e6:.2f} MB)", file=sys.stderr)
if a.check:
    print(json.dumps({st["id"]: {l["slug"]: {k: [round(v[0] * v[1]), v[1]] for k, v in st["cat_scores"][l["slug"]].items()}
                                 for l in st["lenses"]} for st in sets}))
