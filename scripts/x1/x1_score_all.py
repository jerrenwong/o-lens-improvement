"""x1: score every 9B lens file in .hf27/x1/lenses/9b that has no finished run yet, in priority order, in passes.

  X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 python scripts/x1/x1_score_all.py      (pod; the usual way)
  python scripts/x1/x1_score_all.py --plan                                                     (print the queue, no runs)

A job = (lens file, run stem, filter, constants). Stem = x1_9b_<file name without .pt>[__noconst]; run = <stem>_<filter>_heldout.
A job is done when auto/runs/<run>/summary.json exists. Each job is one call of scripts/x1/x1_score.sh with X1_FILTERS=<filter>.
Priority (tier, then order within the tier):
  1 jpp_*            f4 then f1 (no constants exist)
  2 map, CE stage,    targets next_end/next_same/asked, n in 64..16384 or all: f4, constants on
  3 the same, ridge stage: f4, constants on
  4 tiers 2-3 with constants off (X1_CONST=0): f4
  5 f1 for tiers 2-4
  6 every other map file (draws, variants, next_33, old-data checks): f4 on, f4 off, f1 on, f1 off
After each job the queue is rebuilt (new files are picked up); a job that failed in this pass is not retried in the same pass.
After a pass: if nothing is left, or nothing new succeeded, count an idle pass; stop after 3 idle passes in a row; sleep 5 min
between passes. GPU guard (X1_GPU_GUARD=1) lives in x1_score.sh."""
import os
import re
import subprocess
import sys
import time
from pathlib import Path

R = Path("/workspace/o-lens-improvement")
LD = R / ".hf27/x1/lenses/9b"
TARGETS = ["next_end", "next_same", "asked"]
NS = ["64", "128", "256", "512", "1024", "4096", "16384", "all"]
PRIM = re.compile(r"^map__(next_end|next_same|asked)__n(64|128|256|512|1024|4096|16384|all)__(ce|ridge)$")
_HASB = {}


def has_b(f):
    k = (str(f), f.stat().st_mtime)
    if k not in _HASB:
        import torch
        try:
            d = torch.load(f, map_location="cpu", weights_only=False, mmap=True)
            _HASB[k] = d.get("b") is not None
        except Exception as e:  # file still being written: skip this time
            print(f"[x1_score_all] cannot read {f.name} yet ({type(e).__name__})", flush=True)
            return None
    return _HASB[k]


def done(stem, flt, lens=None):
    """summary.json exists and (when the lens file is given) is newer than the lens file (a re-written lens is re-scored)."""
    s = R / "auto/runs" / f"{stem}_{flt}_heldout" / "summary.json"
    return s.exists() and (lens is None or s.stat().st_mtime > lens.stat().st_mtime)


def plan():
    jobs = []  # (priority key, file, stem, filter, const)
    for f in sorted(LD.glob("*.pt")):
        b = f.stem
        if b.startswith("jpp_"):
            for i, flt in enumerate(("f4", "f1")):
                jobs.append(((1, i, b), f, f"x1_9b_{b}", flt, ""))
            continue
        if not b.startswith("map__"):
            continue
        hb = has_b(f)
        if hb is None:
            continue
        m = PRIM.match(b)
        consts = [("1", ""), ("0", "__noconst")] if hb else [("", "")]
        if m:
            t, n, stage = m.groups()
            o = (TARGETS.index(t), NS.index(n))
            for c, suf in consts:
                for flt in ("f4", "f1"):
                    if flt == "f1":
                        tier = 5
                    elif c == "0":
                        tier = 4
                    else:
                        tier = 2 if stage == "ce" else 3
                    jobs.append(((tier, stage != "ce", o, c), f, f"x1_9b_{b}{suf}", flt, c))
        else:
            for c, suf in consts:
                for flt in ("f4", "f1"):
                    jobs.append(((6, flt, c != "0", b), f, f"x1_9b_{b}{suf}", flt, c))
    jobs.sort(key=lambda j: tuple(str(x) for x in j[0]))
    return [j for j in jobs if not done(j[2], j[3], j[1])]


def key(j):
    return (j[2], j[3])


def main():
    if "--plan" in sys.argv:
        for j in plan():
            print(j[0][0], j[2], j[3], f"X1_CONST={j[4]}")
        return
    idle = 0
    while idle < 3:
        failed, ok = set(), 0
        while True:
            q = [j for j in plan() if key(j) not in failed]
            if not q:
                break
            j = q[0]
            env = dict(os.environ, X1_FILTERS=j[3], X1_CONST=j[4], X1_FORCE="1")
            print(f"[x1_score_all] {time.strftime('%H:%M:%S')} tier {j[0][0]} {j[2]} {j[3]} X1_CONST={j[4]}", flush=True)
            subprocess.run(["bash", str(R / "scripts/x1/x1_score.sh"), "9b", str(j[1].relative_to(R)), j[2]], env=env, cwd=R)
            if done(j[2], j[3], j[1]):
                ok += 1
            else:
                failed.add(key(j))
        idle = 0 if ok else idle + 1
        print(f"[x1_score_all] pass end {time.strftime('%H:%M:%S')}: {ok} done, {len(failed)} failed, idle passes {idle}", flush=True)
        if idle < 3:
            time.sleep(300)
    print("[x1_score_all] finished", flush=True)


if __name__ == "__main__":
    main()
