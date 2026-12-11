"""o8c: build the four arms' pair files from the collection outputs (runs/o8/SPEC3.md). CPU.
usage: python o8c_build.py <coll_dir> <out_dir>
  CONTROL : (ctrl_text, CONTROL vector)          READPOS : (rp_text, READPOS vector)
  ASKED   : (ASKED answer, END vector)           WORDS   : (first 8 distinct content words of the passage, END vector)
Pool ids < 2000 -> val, >= 2000 -> train. A pair is dropped if its text is empty after strip (counts printed).
WORDS: words = maximal runs of letters/digits ([^\\W_]+) of the passage, in order; a word is kept if its normal_form
(o8_name.normal_form) is not in the SPEC2 stop list (.hf27/o8b/stop_forms.json) and that form was not kept before; the
surface forms of the first 8 kept words, joined by single spaces."""
import glob, json, re, sys
import torch

R = "/workspace/o-lens-improvement"
sys.path.insert(0, f"{R}/scripts/o8")
from o8_name import normal_form  # noqa: E402

STOP = set(json.load(open(f"{R}/.hf27/o8b/stop_forms.json")))
WRE = re.compile(r"[^\W_]+")


def words8(text):
    out, seen = [], set()
    for w in WRE.findall(text):
        f = normal_form(w)
        if f and f not in STOP and f not in seen:
            seen.add(f); out.append(w)
            if len(out) == 8:
                break
    return " ".join(out)


def main():
    cd, od = sys.argv[1], sys.argv[2]
    pool = json.load(open(f"{R}/runs/x1/pool_100k.json"))
    ask = {}
    for fn in glob.glob(f"{cd}/ask_*.jsonl"):
        for line in open(fn):
            r = json.loads(line); ask[r["id"]] = r["answer"]
    rows = {}  # id -> (rec, vec[3,5120])
    for fn in sorted(glob.glob(f"{cd}/cont_*.jsonl")):
        sh = fn.rsplit("_", 1)[1].split(".")[0]
        byc = {}
        for line in open(fn):
            r = json.loads(line); byc.setdefault(r["chunk"], []).append(r)
        for c, recs in byc.items():
            V = torch.load(f"{cd}/cont_{sh}_{c}.pt")
            assert V.shape[0] == len(recs)
            for j, r in enumerate(recs):
                rows[r["id"]] = (r, V[j])
    print("passages", len(rows), "asked", len(ask), flush=True)
    arms = {a: {s: dict(text=[], layer=[], vec=[], id=[]) for s in ("train", "val")} for a in ("CONTROL", "READPOS", "ASKED", "WORDS")}
    drop = {a: 0 for a in arms}
    for i in sorted(rows):
        r, V = rows[i]; s = "val" if i < 2000 else "train"
        cand = {"CONTROL": (r.get("ctrl_text", ""), 0), "READPOS": (r.get("rp_text", ""), 1),
                "ASKED": (ask.get(i, ""), 2), "WORDS": (words8(pool[i]["prefix"]), 2)}
        for a, (t, k) in cand.items():
            if not t.strip():
                drop[a] += 1; continue
            d = arms[a][s]; d["text"].append(t); d["layer"].append(r["layer"]); d["vec"].append(V[k]); d["id"].append(i)
    for a in arms:
        for s in ("train", "val"):
            d = arms[a][s]
            out = dict(text=d["text"], layer=torch.tensor(d["layer"]), vec=torch.stack(d["vec"]), id=d["id"])
            torch.save(out, f"{od}/arm_{a}_{s}.pt")
            print(a, s, len(d["text"]), "dropped(all splits)", drop[a], "e.g.", d["text"][:3], flush=True)
    print("BUILD DONE", flush=True)


if __name__ == "__main__":
    main()
