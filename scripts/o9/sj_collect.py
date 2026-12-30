"""o9: copy the judges' JSON answers from their final reports into runs/o9/sj/<round>/a_<b>.json. usage: sj_collect.py <round> <tasks dir>"""
import glob, json, os, re, sys
rnd, d = sys.argv[1:3]; o = f"runs/o9/sj/{rnd}"; os.makedirs(o, exist_ok=True); best = {}
def strs(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from strs(v)
    elif isinstance(x, list):
        for v in x:
            yield from strs(v)
for p in glob.glob(f"{d}/a*.output"):
    for l in open(p, encoding="utf-8", errors="replace"):
        try:
            m = json.loads(l)
        except ValueError:
            continue
        if m.get("type") != "assistant":
            continue
        for s in strs(m.get("message", {}).get("content")):
            i = s.find("{")
            if i < 0 or not re.search(r'"\d\d-\d\d"', s):
                continue
            try:
                a = json.loads(s[i:s.rindex("}") + 1])
            except ValueError as e:
                print("unparsed", os.path.basename(p), e); continue
            for v in a.values():
                if isinstance(v, dict) and "word" in v:
                    v["answer"] = v.pop("word")
            if isinstance(a, dict) and all(isinstance(v, dict) and "answer" in v for v in a.values()):
                best[next(iter(a))[:2]] = a
for b, a in sorted(best.items()):
    json.dump(a, open(f"{o}/a_{b}.json", "w"), ensure_ascii=False, indent=0); print(b, len(a))
