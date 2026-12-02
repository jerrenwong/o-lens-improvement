"""Held-out test split tab of the lens visualizer (9B, the J++ authors' 5 readout tasks, filter f4). Display only.

Usage (hub, python3 stdlib; run scripts/viz/run_test_dumps.sh first):
  python3 scripts/viz/build_test.py [--manifest scripts/viz/test_lenses.json]
      [--out /workspace/fleet/projects/o-lens/viz/data/test.json] [--check] [--dry]
Inputs: runs/qual/9b_test/<slug>.json (qual dumps, set bench-test) and score_<slug>.json (the same lens scored on CPU by
the harness's readout_rows + pass_at_k), auto/runs/<registered>/summary.json (registered held-out runs).
Consistency check (always; the file is NOT written when it fails): for every lens and check lens, pass@10 from the dump
(qualtab.metric, macro over tasks = evaluate.pass_at_k) must equal the CPU harness score, and, where a registered run
exists, the registered pass@10 and per-task pass@10 (|diff| < 5e-4); lam must equal the manifest's frozen lam.
--check prints {slug: {task: [value, n]}} (for test_viz.js). Unit = (item, intermediate) row; found = best rank <= 10.
"""
import argparse
import json
import os
import sys

R = "/workspace/o-lens-improvement"
sys.path.insert(0, os.path.join(R, "scripts", "viz"))
import qualtab  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--manifest", default=os.path.join(R, "scripts/viz/test_lenses.json"))
ap.add_argument("--out", default="/workspace/fleet/projects/o-lens/viz/data/test.json")
ap.add_argument("--check", action="store_true")
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()

M = json.load(open(a.manifest))
K = int(M.get("k", 10))
D = os.path.join(R, M["dumps"])
TASKS = ["association", "multihop", "multilingual", "poetry", "typo"]
DESC = {"association": "A scene implies an unnamed concept; find it.",
        "multihop": "Two-hop fact; find the unstated bridge entity.",
        "multilingual": "Non-English prompt; find the English concepts (language, relation, word, answer).",
        "poetry": "Couplet cut after line one; find the planned rhyme word.",
        "typo": "A misspelled word; find the intended word."}
TOL = 5e-4


def load(slug):
    d = json.load(open(os.path.join(D, slug + ".json"), encoding="utf-8"))
    rows = [it for it in d["items"] if it.get("set") == "bench-test"]
    return d["meta"], rows


def lam_of(meta):
    b = meta.get("built", "")
    return float(b.split("lam = ")[1].split(";")[0]) if "lam = " in b else None


problems, report, lenses, views, unit_rows, layers = [], [], [], {}, None, None
for entry in M["lenses"] + M["checks"]:
    slug, shipped = entry["slug"], entry in M["lenses"]
    meta, rows = load(slug)
    layers = layers or meta["layers"]
    hits = [(r["task"], r["id"].split("#")[0], int(qualtab.found(r["best_rank"], K))) for r in rows]
    v = qualtab.metric(hits, "macro")
    per = {c: x[0] for c, x in qualtab.cat_scores(hits, "macro").items() if c != "all"}
    sc = json.load(open(os.path.join(D, f"score_{slug}.json")))
    line = {"slug": slug, "dump": v, "cpu": sc["pass10"], "lam": lam_of(meta), "n_rows": len(rows)}
    if abs(v - sc["pass10"]) > TOL:
        problems.append(f"{slug}: dump pass@10 {v:.4f} != CPU harness {sc['pass10']:.4f}")
    if entry.get("lam") is not None and line["lam"] != entry["lam"]:
        problems.append(f"{slug}: lam {line['lam']} != frozen {entry['lam']}")
    reg = None
    if entry.get("registered"):
        s = json.load(open(os.path.join(R, "auto/runs", entry["registered"], "summary.json")))
        assert s["split"] == "test" and s["filter"] == M["filter"] and s["n_items"] == len({h[1] for h in hits}), entry["registered"]
        reg = s["pass10"]
        line.update(reg=reg, reg_p1=s["pass1"], cpu_p1=sc["pass1"])
        if abs(v - reg) > TOL:
            problems.append(f"{slug}: dump pass@10 {v:.4f} != registered {reg:.4f} ({entry['registered']})")
        for t in TASKS:
            if abs(per.get(t, -1) - s["per_task_pass10"][t]) > TOL:
                problems.append(f"{slug}: {t} {per.get(t)} != registered {s['per_task_pass10'][t]}")
        if abs(sc["pass1"] - s["pass1"]) > TOL:
            problems.append(f"{slug}: CPU pass@1 {sc['pass1']:.4f} != registered {s['pass1']:.4f}")
    report.append(line)
    if not shipped:
        continue
    lo, hi = qualtab.boot(hits, "macro", M["boot"]["draws"], M["boot"]["seed"])
    lenses.append({"slug": slug, "name": entry["name"], "strongest": bool(entry.get("strongest")), "v": v, "lo": lo, "hi": hi,
                   "n": len({h[1] for h in hits}), "reg": reg, "reg_run": entry.get("registered"), "lam": line["lam"],
                   "dots": [], "cat_scores": qualtab.cat_scores(hits, "macro")})
    views[slug] = {r["id"]: qualtab.view(r, K) for r in rows}
    ids = [r["id"] for r in rows]
    if unit_rows is None:
        unit_rows = rows
    elif ids != [r["id"] for r in unit_rows]:
        problems.append(f"{slug}: rows differ from {lenses[0]['slug']}")

print(json.dumps(report, indent=None), file=sys.stderr)
if problems:
    print("CONSISTENCY CHECK FAILED (not written):\n  " + "\n  ".join(problems), file=sys.stderr)
    sys.exit(1)

cats = [{"key": t, "name": t, "desc": DESC[t]} for t in TASKS]
ci = {t: i for i, t in enumerate(TASKS)}
units = {"id": [r["id"] for r in unit_rows], "item": [r["id"].split("#")[0] for r in unit_rows],
         "cat": [ci[r["task"]] for r in unit_rows]}
out_ = {s: "".join("1" if qualtab.found(views[s][u]["br"], K) else "0" for u in units["id"]) for s in views}
items = [{"id": r["id"], "item": r["id"].split("#")[0], "cat": r["task"], "text": r.get("text") or "",
          "gold": r.get("accepted") or [], "forms": r.get("accepted_tokens") or [], "answer": r.get("answer"),
          "near": [], "theme": [], "note": ""} for r in unit_rows]
data = {"id": "test", "label": "Held-out test split", "model": M["model"], "metric": "pass@10", "k": K, "layers": layers,
        "note": f"{M['model']} · test split, {len(set(units['item']))} items, {len(units['id'])} concepts · filter {M['filter']} · "
                "pass@10 = concept in top 10 at any layer (item share, mean per task, mean over tasks) · display only, "
                "λ frozen on the fit split",
        "cats": cats, "lenses": [{k: v for k, v in l.items() if k != "cat_scores"} for l in lenses],
        "sel": [{"slug": l["slug"], "name": l["name"], "lens": l["slug"]} for l in lenses],
        "default_a": M["default_a"], "default_b": M["default_b"],
        "cat_scores": {l["slug"]: l["cat_scores"] for l in lenses}, "units": units, "out": out_, "items": items, "views": views}
s = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
if not a.dry:
    with open(a.out, "w", encoding="utf-8") as f:  # in place
        f.write(s)
print(f"{'built' if a.dry else 'wrote'} {a.out} ({len(s) / 1e6:.2f} MB, {len(lenses)} lenses, {len(units['id'])} units)", file=sys.stderr)
if a.check:
    print(json.dumps({l["slug"]: l["cat_scores"] for l in lenses}))
