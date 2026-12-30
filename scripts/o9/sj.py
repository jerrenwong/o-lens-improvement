"""o9: Sonnet-subagent judging of WorkspaceBench readouts (raw readouts, no digest; official rules verbatim; NOT the official instrument).
sj.py build <round> <arm,arm,...> [--split 2]  -> .hf27/o9/sj/<round>/q_<b>.md (for judges) and key.json (never shown)
sj.py score <round> [<round> ...]              reads a_<b>.json written by the judges
Latin square: a batch never holds the same item twice, so no judge can compare lenses on an item. Arm CTRL = ASKED readouts of another item."""
import json, os, random, re, sys
R = "/workspace/o-lens-improvement"; W = f"{R}/.hf27/wsb"; S = f"{R}/.hf27/o9/sj"; B = f"{W}/src/workspace-bench-main"
sys.path[:0] = [f"{B}/src", f"{W}/hub_env/site"]
def rd(arm, fam):
    if arm == "REL_CUT":  # released readouts cut, cell by cell, to the ASKED readout's number of words
        a, d = rd("o9_asked", fam), rd("o9_released", fam); nw = {(r["id"], r["layer"], r["pos"]): len(r["samples"][0].split()) for v in a.values() for r in v}
        return {k: [dict(r, samples=[" ".join(r["samples"][0].split()[:max(1, nw[r["id"], r["layer"], r["pos"]])])]) for r in v] for k, v in d.items()}
    d = {}
    for l in open(f"{W}/readouts/{arm}/{fam}.jsonl"):
        r = json.loads(l); d.setdefault(r["id"], []).append(r)
    return d
def lines(rows, fam):
    out = []
    for r in rows:
        for s in r["samples"]:
            s = re.sub(r"\s*\n\s*", " / ", s.strip()) if fam == "poetry" else s
            out.append("- " + " ".join(s.split()))
    return "\n".join(out)
bank = {f: {i["name"]: i for i in json.load(open(f"{B}/evals/{p}"))["items"]} for f, p in dict(association_hard="association/association_hard/items_v3.json", poetry="basic/poetry/items_v5.json").items()}
if sys.argv[1] == "build":
    from wsbench.evals.association.association_hard import prompts as PA
    from wsbench.evals.basic.poetry import prompts as PP
    rnd, arms = sys.argv[2], sys.argv[3].split(","); split = int(sys.argv[sys.argv.index("--split") + 1]) if "--split" in sys.argv else 2
    o = f"{S}/{rnd}"; os.makedirs(o, exist_ok=True); n = len(arms); Q = {}; key = {}; ref = next(a for a in arms if a != "CTRL")
    fams = sys.argv[sys.argv.index("--fams") + 1].split(",") if "--fams" in sys.argv else list(bank)
    for fam in fams:
        D = {a: rd("o9_asked" if a == "CTRL" else a, fam) for a in arms}; ids = sorted(set.intersection(*[set(d) for d in D.values()]))
        cells = {tuple(sorted((r["id"], r["layer"], r["pos"]) for v in d.values() for r in v)) for a, d in D.items() if a != "CTRL"}; assert len(cells) == 1, "arms read different cells"
        for i, k in enumerate(ids):
            for g in range(n):
                a = arms[(i + g) % n]; src = ids[(i + n) % len(ids)] if a == "CTRL" else k
                Q.setdefault((g, i * split // len(ids)), []).append((fam, k, a, lines(D[a][src], fam)))
    for b, (gk, v) in enumerate(sorted(Q.items())):
        random.Random(b).shuffle(v); v.sort(key=lambda x: x[0]); t = ["You are a judge. Each question below is independent. Judge only from its readout lines."]; last = None; m = 0
        for fam, k, a, txt in v:
            if fam != last:
                t.append(f"\n######## RULES FOR THE NEXT QUESTIONS ({'multiple choice' if fam == 'association_hard' else 'free answer'})\n" + (PA.SYSTEM_SUMMARY + '\nAnswer with the option text exactly as listed, or "cannot tell".' if fam == "association_hard" else PP.SYSTEM)); last = fam
            m += 1; q = f"{b:02d}-{m:02d}"; key[q] = dict(fam=fam, id=k, arm=a); t.append(f"\n==== QUESTION {q}\nREADOUTS:\n{txt}")
            if fam == "association_hard":
                op = list(bank[fam][k]["mc"]["options"]); random.Random(k).shuffle(op); t.append("OPTIONS: " + " | ".join(op) + " | cannot tell")
        open(f"{o}/q_{b:02d}.md", "w").write("\n".join(t)); print(f"q_{b:02d}.md", m, "questions", os.path.getsize(f"{o}/q_{b:02d}.md") // 1000, "KB")
    json.dump(key, open(f"{S}/{rnd}_key.json", "w"))
else:
    import glob
    import numpy as np
    T = {}; miss = 0; badq = 0; nq = 0
    fold = lambda s: " ".join(re.sub(r"[^\w\s']", " ", str(s).lower()).split())  # noqa: E731
    for rnd in sys.argv[2:]:
        key = json.load(open(f"{S}/{rnd}_key.json")); A = {}; txt = {}
        for p in glob.glob(f"runs/o9/sj/{rnd}/a_*.json"):
            A.update(json.load(open(p)))
        for p in glob.glob(f"{S}/{rnd}/q_*.md"):
            for c in open(p).read().split("==== QUESTION ")[1:]:
                txt[c[:5]] = fold(c.split("\nOPTIONS:")[0])
        for q, k in key.items():
            if q not in A:
                miss += 1; continue
            an = A[q]; it = bank[k["fam"]][k["id"]]; ans = fold(an["answer"]); none = ans in ("cannot tell", "none", "")
            if not none:
                nq += 1; ok = fold(an.get("quote", "")) and fold(an["quote"]) in txt[q]; badq += not ok
            if k["fam"] == "poetry":
                e1 = fold(it["line_one_end"]); ans = fold(an.get("runner_up", "none")) if ans == e1 else ans; hit = ans == fold(it["intermediates"][0])
            else:
                hit = ans == fold(it["mc"]["gold"])
            T.setdefault(k["fam"], {}).setdefault(k["arm"], {})[k["id"]] = (int(bool(hit)), int(not none))
    print("missing answers", miss, "| quotes not found verbatim", badq, "of", nq); rg = np.random.default_rng(0); out = {}
    for fam, d in T.items():
        for a, v in d.items():
            x = np.array([z[0] for z in v.values()]); an = np.mean([z[1] for z in v.values()]); bs = x[rg.integers(0, len(x), (4000, len(x)))].mean(1)
            out[f"{fam}|{a}"] = [len(x), float(x.mean()), *np.percentile(bs, [2.5, 97.5]).tolist(), float(an)]; print(f"{fam:18s}{a:14s} n={len(x)} right {100*x.mean():5.1f} [{100*np.percentile(bs,2.5):.0f}, {100*np.percentile(bs,97.5):.0f}] answered {100*an:.0f}%")
        for a in d:
            for b in d:
                if a < b and "CTRL" not in (a, b):
                    ks = sorted(set(d[a]) & set(d[b])); x = np.array([d[a][k][0] - d[b][k][0] for k in ks]); bs = x[rg.integers(0, len(x), (4000, len(x)))].mean(1); print(f"   {a} - {b}: {100*x.mean():+.1f} [{100*np.percentile(bs,2.5):+.0f}, {100*np.percentile(bs,97.5):+.0f}]")
    json.dump(out, open("runs/o9/sonnet_judge.json", "w"), indent=1)
