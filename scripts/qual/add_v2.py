"""Add the probes-v2 items of a lens (dump made with QUAL_PROBES=probes/probes_v2.json, QUAL_OUTDIR=runs/qual/<tag>_v2)
to that lens's file on the compare page, as a separate set "probes-v2", and update the page index.
Usage: python3 scripts/qual/add_v2.py <tag> [slug ...]     (no slugs = every slug present in both the site folder and runs/qual/<tag>_v2)
Site folder: /workspace/fleet/projects/o-lens/site/data/compare. Stdlib only."""
import json, os, sys
SITE = "/workspace/fleet/projects/o-lens/site/data/compare"
R = "/workspace/o-lens-improvement/runs/qual"
tag = sys.argv[1]; slugs = sys.argv[2:]
idx = json.load(open(f"{SITE}/index.json"))
have = {os.path.basename(l["file"])[:-5]: l for l in idx["models"][tag]["lenses"]}
if not slugs:
    slugs = [s for s in have if os.path.exists(f"{R}/{tag}_v2/{s}.json")]
for s in slugs:
    site = json.load(open(f"{SITE}/{tag}/{s}.json")); v2 = json.load(open(f"{R}/{tag}_v2/{s}.json"))
    site["items"] = [it for it in site["items"] if it.get("set") != "probes-v2"]
    add = [dict(it, set="probes-v2") for it in v2["items"] if it.get("set") == "probes"]
    site["items"] += add
    sets = {}
    for it in site["items"]: sets[it["set"]] = sets.get(it["set"], 0) + 1
    site["meta"]["sets"] = sets; have[s]["sets"] = sets
    json.dump(site, open(f"{SITE}/{tag}/{s}.json", "w"), ensure_ascii=False, separators=(",", ":"))
    print(s, sets)
json.dump(idx, open(f"{SITE}/index.json", "w"), ensure_ascii=False, indent=1)
