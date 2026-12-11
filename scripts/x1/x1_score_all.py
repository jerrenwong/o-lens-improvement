"""x1: score every 9B lens file in .hf27/x1/lenses/9b that has no finished run yet, in priority order, in passes.

  X1_PY=/root/jpp_lens/.venv/bin/python X1_GPU_GUARD=1 python scripts/x1/x1_score_all.py      (pod; the usual way)
  python scripts/x1/x1_score_all.py --plan                                                     (print the queue, no runs)

A job = (lens file, run stem, filter, constants). Stem = x1_9b_<file name without .pt>[__noconst]; run = <stem>_<filter>_heldout.
A job is done when auto/runs/<run>/summary.json exists. Each job is one call of scripts/x1/x1_score.sh with X1_FILTERS=<filter>.
Priority: see plan() (a jpp f4; b maps CE + constants, asked / next_same / asked inprompt; c their no-constant and ridge
runs; d every other f4 run; e all f1). Two workers may run at once (env X1_WORKER): a run is claimed with
auto/runs/<run>.lock (mkdir), removed afterwards; a lock older than 30 min is taken over.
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


def has_b(f):
    """Trained-map files carry constants (x1_fit_maps writes b for every stage); no file probe (it cost a full read of
    every lens over /workspace). A map without b fails its X1_CONST=1 run and is then left to the no-constant run."""
    return f.stem.startswith("map__")


_DONE = {}  # run -> summary mtime (cache: a finished run stays finished unless its lens is re-written)
_DIRS = set()


def refresh_dirs():
    """No-op: listing auto/runs (2,600 entries) takes ~30 s on the pod's mount; single stats take ms."""


def done(stem, flt, lens=None):
    """summary.json exists and (when the lens file is given) is newer than the lens file (a re-written lens is re-scored)."""
    run = f"{stem}_{flt}_heldout"
    if run not in _DONE:
        s = R / "auto/runs" / run / "summary.json"
        if not s.exists():
            return False
        _DONE[run] = s.stat().st_mtime
    return lens is None or _DONE[run] > _LMT.get(lens, 0)


_LMT = {}


def plan():
    """Tiers (coordinator, 10 Dec evening): a jpp_* f4 | b maps CE constants on, targets asked / next_same at the main
    sizes, and asked variant inprompt | c the same files without constants, and their ridge stage with constants |
    d every other f4 run (next_end, other variants, ...) | e every f1 run (jpp first)."""
    jobs = []  # (priority key, file, stem, filter, const)
    refresh_dirs()
    for e in os.scandir(LD):
        if e.name.endswith(".pt"):
            _LMT[LD / e.name] = e.stat().st_mtime
    for f in sorted(_LMT):
        b = f.stem
        if b.startswith("jpp_"):
            jobs.append(((1, 0, b), f, f"x1_9b_{b}", "f4", ""))
            jobs.append(((5, 0, b), f, f"x1_9b_{b}", "f1", ""))
            continue
        if not b.startswith("map__"):
            continue
        m = PRIM.match(b)
        main = bool(m) and m.group(1) in ("asked", "next_same")
        inprompt = b.startswith("map__asked__") and "inprompt" in b
        ce = b.endswith("__ce")
        o = (TARGETS.index(m.group(1)), NS.index(m.group(2))) if m else (9, 9)
        for c, suf in (("1", ""), ("0", "__noconst")):
            if (main or inprompt) and ce:
                tier = 2 if c == "1" else 3
            elif (main or inprompt) and not ce and c == "1":
                tier = 3
            else:
                tier = 4
            jobs.append(((tier, o, c != "1", b), f, f"x1_9b_{b}{suf}", "f4", c))
            jobs.append(((5, 1, o, c != "1", b), f, f"x1_9b_{b}{suf}", "f1", c))
    jobs.sort(key=lambda j: tuple(str(x) for x in j[0]))
    return jobs


def pending(jobs):
    """Lazy filter: done() is only evaluated until a caller stops iterating."""
    return (j for j in jobs if not done(j[2], j[3], j[1]))


def claim(run):
    """Per-run lock (two workers): mkdir auto/runs/<run>.lock; a lock older than 30 min is taken over."""
    lk = R / "auto/runs" / f"{run}.lock"
    try:
        lk.mkdir()
        return lk
    except FileExistsError:
        if time.time() - lk.stat().st_mtime > 1800:
            os.utime(lk)
            return lk
        return None


def key(j):
    return (j[2], j[3])


def main():
    if "--plan" in sys.argv:
        for j in pending(plan()):
            print(j[0][0], j[2], j[3], f"X1_CONST={j[4]}")
        return
    idle = 0
    while idle < 3:
        failed, ok = set(), 0
        while True:
            lk, any_left = None, False
            for j in pending(plan()):
                if key(j) in failed:
                    continue
                any_left = True
                lk = claim(f"{j[2]}_{j[3]}_heldout")
                if lk:
                    break
            if not any_left:
                break
            if lk is None:  # everything left is being run by the other worker
                time.sleep(60)
                continue
            env = dict(os.environ, X1_FILTERS=j[3], X1_CONST=j[4], X1_FORCE="1")
            print(f"[x1_score_all] w{os.environ.get('X1_WORKER', '0')} {time.strftime('%H:%M:%S')} tier {j[0][0]} {j[2]} {j[3]} X1_CONST={j[4]}", flush=True)
            subprocess.run(["bash", str(R / "scripts/x1" / os.environ.get("X1_SCORE_SH", "x1_score.sh")), "9b", str(j[1].relative_to(R)), j[2]], env=env, cwd=R)
            try:
                lk.rmdir()
            except OSError:
                pass
            _DONE.pop(f"{j[2]}_{j[3]}_heldout", None)
            refresh_dirs()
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
