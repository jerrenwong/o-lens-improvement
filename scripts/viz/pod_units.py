"""Per-unit outcomes and item views for the lens visualizer, computed with the benchmark's own code.

Run on the pod (benchmark env; CPU only, no API calls):
  WSB_NO_NYT=1 /root/wsb_env/bin/python /workspace/o-lens-improvement/scripts/viz/pod_units.py \
      [--arms a,b,c (default: arms.json)] [--out .../scripts/viz/cache/wsb_pod.json]
Output: {"arms": {arm: {family: {value, n_units, units: {unit: 0.0|1.0}}}},
         "plan": {family: {id: {text, positions, note}}}, "bank": {family: {id: {target, latent, subfamily, raw}}},
         "read_ids": {family: [...]}}
Units come from wsbench.fast.units (the family's own unit rule); a fast read id without an outcome is undecided.
NYT text is never fetched (WSB_NO_NYT): the benchmark forbids republishing it.
"""
import argparse
import json
import os
import sys

os.environ.setdefault("WSB_NO_NYT", "1")
from wsbench import fast as fast_mod  # noqa: E402
from wsbench import readplan, registry  # noqa: E402
from wsbench.item_view import item_id, view_item  # noqa: E402
from wsbench.results import read_results  # noqa: E402

R = "/workspace/o-lens-improvement"
ap = argparse.ArgumentParser()
ap.add_argument("--root", default=f"{R}/runs/wsb/openai_gpt-6-luna")
ap.add_argument("--arms", default="", help="comma list; default: every arm in scripts/viz/arms.json")
ap.add_argument("--out", default=f"{R}/scripts/viz/cache/wsb_pod.json")
a = ap.parse_args()

out = {"arms": {}, "plan": {}, "bank": {}, "read_ids": {}}
fams = set()
ARMS = a.arms.split(",") if a.arms else [x["slug"] for x in json.load(open(f"{R}/scripts/viz/arms.json"))["arms"]]
for arm in ARMS:
    d = os.path.join(a.root, arm)
    out["arms"][arm] = {}
    for fam in sorted(os.listdir(d)):
        p = os.path.join(d, fam)
        if not os.path.exists(os.path.join(p, "results.json")):
            continue
        res = read_results(p)
        groups, sign = fast_mod.units(fam, res)
        u = {str(k): float(v) for k, v in groups.get("all", {}).items()}
        out["arms"][arm][fam] = dict(value=fast_mod.value_of(groups, sign), n_units=len(u), units=u)
        fams.add(fam)
        print(arm, fam, len(u), file=sys.stderr)


def small(x, lim=400):
    try:
        return len(json.dumps(x, default=str)) <= lim
    except Exception:
        return False


for fam in sorted(fams):
    try:
        out["read_ids"][fam] = list((fast_mod.subset().get(registry.canonical(fam)) or {}).get("read_ids") or [])
    except Exception as e:
        print(fam, "read_ids failed", e, file=sys.stderr)
    try:
        specs = readplan.plan(fam, fast=True)
        pl = {}
        for s in specs:
            txt = s.text
            if not txt and s.messages:
                txt = "\n".join(f"[{m['role']}] {m.get('content', '')}" for m in s.messages)
            pl[s.id] = dict(text=txt or "", system=s.system, prefill=s.prefill, suffix=s.suffix,
                            assistant=s.assistant, positions=s.positions, note=s.note,
                            extra={k: v for k, v in (s.extra or {}).items() if small(v)})
        out["plan"][fam] = pl
    except Exception as e:
        print(fam, "plan failed", type(e).__name__, e, file=sys.stderr)
    try:
        _h, items = readplan.bank_file(registry.bank_path(fam))
        bk = {}
        for n, it in enumerate(items):
            if not isinstance(it, dict):
                continue
            v = view_item(it, n)
            bk[v["id"]] = dict(stimulus=v["stimulus"][:3000], target=v["target"][:12], latent=v["latent"][:12],
                               subfamily=v["subfamily"],
                               raw={k: x for k, x in v["raw"].items() if k != "input_ids" and small(x)})
        out["bank"][fam] = bk
    except Exception as e:
        print(fam, "bank failed", type(e).__name__, e, file=sys.stderr)
    print("items", fam, len(out["plan"].get(fam, {})), len(out["bank"].get(fam, {})), file=sys.stderr)

s = json.dumps(out, ensure_ascii=False, default=str)
with open(a.out, "w", encoding="utf-8") as f:
    f.write(s)
print("wrote", a.out, len(s))
