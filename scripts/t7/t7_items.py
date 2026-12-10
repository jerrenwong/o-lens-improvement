"""Build runs/t7/<batch>_items.json (reading_items.json format) from runs/t7/w1_items.json."""
import json, sys
R = "/workspace/o-lens-improvement"
EV = "/root/jpp_lens/data/jlens/evaluations/lens-eval-{}.json"
split = json.load(open(f"{R}/auto/split_9b.json"))
where = {(t, n): s for s in ("dev", "test") for t, n in split[s]}
sel = json.load(open(f"{R}/runs/t7/w1_items.json"))
out = []
for s in sel:
    x = {i["name"]: i for i in json.load(open(EV.format(s["task"])))["items"]}[s["name"]]
    out.append(dict(name=s["name"], task=s["task"], split=where[(s["task"], s["name"])], kind=s["kind"], prompt=x["prompt"],
                    accepted=list(x["intermediates"]), target=x.get("target")))
json.dump(dict(rule="t7 W1 selection", items=out), open(f"{R}/runs/t7/t7w1_items.json", "w"), indent=1, ensure_ascii=False)
for o in out: print(o["kind"], o["task"], o["name"], o["accepted"], repr(o["prompt"][:150]))
