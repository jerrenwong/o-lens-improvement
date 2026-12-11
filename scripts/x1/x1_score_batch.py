"""LOAD-ONCE batch scorer for lens files (INTERFACE format, or "identity"): the scoring of auto/evaluate.py (--split
heldout --orchestrator --lite, candidate auto/candidates/x1_lens.py) for many lens files in one process.

  python scripts/x1/x1_score_batch.py --tag 9b --lens a.pt b.pt ... [--prefix x1_9b_] [--filters f4,f1] [--const auto|on|off|both]
  python scripts/x1/x1_score_batch.py --tag 9b --glob '.hf27/x1/lenses/9b/t4_*.pt' --prefix t4_9b_ --loop
  python scripts/x1/x1_score_batch.py --tag 9b --x1-queue --loop          (the x1 9B queue: order of scripts/x1/x1_score_all.py)

Run name = <prefix><lens file stem>[__noconst]_<filter>_heldout, written to auto/runs/<name>/ (summary.json,
readout_filtered.csv, readout_unfiltered.csv; same names, columns and numbers as auto/evaluate.py; summary "lens" =
auto/candidates/x1_lens.py, plus "lens_file", "batch": true). Results go to $OLENS_RUNS (default /dev/shm/olens/runs)
first, then are copied to auto/runs/<name>/ with summary.json last.
Loaded once: lite model (final norm + unembedding), bench (from $OLENS_STATIC = /dev/shm/olens/static when present),
filters f4 / f1, held-out residuals on the GPU. ctx.J / ctx.JPP are not loaded (x1_lens.py does not use them).
Per lens: torch.load, transport per layer exactly as x1_lens.py (h @ W[l].float().T (+ b[l])), readout_rows for the
filtered and unfiltered score at that filter level, pass_at_k from auto/evaluate.py.
Constants: auto = on if the file has b, and a second "__noconst" run when --const both. A run is skipped when its
summary.json is newer than the lens file. Locks: mkdir auto/runs/<name>.lock (taken over after 30 min), as x1_score_all.py.
--loop: after a pass, sleep 60 s and look again (new files are picked up); stop after --idle passes with nothing to do.
"""
import argparse
import glob as globmod
import importlib.util
import json
import os
import shutil
import sys
import time
from pathlib import Path

import torch

R = Path("/workspace/o-lens-improvement")
sys.path.insert(0, str(R / "src"))
sys.path.insert(0, str(R / "scripts" / "perf1"))
sys.path.insert(0, str(R / "scripts" / "x1"))
T0 = time.time()
TIMES = {}


def tick(k, t):
    TIMES[k] = TIMES.get(k, 0) + time.time() - t


def static(rel):
    st = os.environ.get("OLENS_STATIC", "/dev/shm/olens/static")
    return Path(st) / rel if st and (Path(st) / rel).exists() else R / rel


class Scorer:
    def __init__(self, tag):
        t = time.time()
        spec = importlib.util.spec_from_file_location("eval_cfg", R / "auto" / "evaluate.py")
        self.ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(self.ev)
        from olens.readout import Bench, readout_rows, write_csv
        from lite_model import get_lite_model
        self.readout_rows, self.write_csv = readout_rows, write_csv
        tick("imports", t)
        self.model_name = {"9b": "Qwen/Qwen3.5-9B", "2b": "Qwen/Qwen3.5-2B"}[tag]
        cfg = self.ev.MODELS[self.model_name]
        self.layers = list(cfg["layers"])
        torch.set_grad_enabled(False)
        torch.manual_seed(0)
        t = time.time()
        self.bench = Bench.load(static(cfg["bench"]))
        split = json.loads(static(f"auto/split_{cfg['tag']}.json").read_text())
        pos = {k: i for i, k in enumerate(zip(self.bench.eval_slugs, self.bench.item_names, strict=True))}
        fit_idx = sorted(pos[tuple(k)] for k in split["fit"])
        assert fit_idx == self.bench.index("fit")
        self.idx = self.bench.index("held-out")
        assert not set(self.idx) & set(fit_idx)
        tick("bench", t)
        t = time.time()
        self.model = get_lite_model(self.model_name)
        self.d = self.model.d_model
        tick("model", t)
        t = time.time()
        fs = importlib.util.spec_from_file_location("w1_filters", R / "auto" / "filters.py")
        fm = importlib.util.module_from_spec(fs); fs.loader.exec_module(fm); sys.modules["w1_filters"] = fm
        self.FL = fm.Filters(self.model.tokenizer, self.model._lm_head.weight.shape[0], [self.bench])
        self.F = {"f1": self.FL.get("f1"), "f4": self.FL.get("f4")}
        self.f1_excl = self.bench.excluded_ids.clone()
        tick("filters", t)
        si = torch.as_tensor(self.idx, dtype=torch.long)
        self.rows_resid = {l: v[si].to("cuda").float() for l, v in self.bench.resid.items()}

    def set_level(self, level):
        """= Filters.apply(level) for f4; back to the bench's own list for f1 (evaluate.py leaves the bench untouched)."""
        ex = self.F["f4"].excluded_ids if level == "f4" else self.f1_excl
        self.bench.excluded_ids = ex.clone()
        self.bench._pairs_cache.pop(("excluded_set",), None)
        return self.F[level].group_ids

    def score(self, lens_path, const, flt, name, out_root):
        t0 = time.time()
        t = time.time()
        if lens_path == "identity":
            W = b = None
        else:
            d = torch.load(lens_path, map_location="cpu", weights_only=False)
            W = {int(l): v.to("cuda").float() for l, v in d["W"].items()}
            b = {int(l): v.to("cuda").float() for l, v in d["b"].items()} if (const and d.get("b") is not None) else None
            if const and d.get("b") is None:
                raise ValueError(f"{lens_path}: constants requested but no b")
        tick("lens load", t)
        t = time.time()
        gid = self.set_level(flt)
        vecs = {}
        for layer in self.layers:
            h = self.rows_resid[layer].clone()
            v = h.clone() if W is None else h @ W[layer].T
            if b is not None:
                v = v + b[layer]
            v = v.detach().float()
            if not torch.isfinite(v).all():
                raise ValueError(f"non-finite read-out at layer {layer}")
            vecs[layer] = v
        rows = {True: [], False: []}
        for layer, v in vecs.items():
            for f in (True, False):
                rows[f] += self.readout_rows(name, layer, self.bench, v, self.model, filtered=f, items=self.idx,
                                             chunk_size=1, group_ids=gid)
        tick("read-out", t)
        t = time.time()
        od = Path(out_root) / name
        od.mkdir(parents=True, exist_ok=True)
        self.write_csv(od / "readout_filtered.csv", rows[True])
        self.write_csv(od / "readout_unfiltered.csv", rows[False])
        pk = self.ev.pass_at_k
        p10, per_task = pk(rows[True], 10)
        p1, _ = pk(rows[True], 1)
        p10u, _ = pk(rows[False], 10)
        p1u, _ = pk(rows[False], 1)
        (od / "summary.json").write_text(json.dumps(dict(
            lens=str(R / "auto/candidates/x1_lens.py"), model=self.model_name, split="heldout", pass10=p10, pass1=p1,
            pass10_unf=p10u, pass1_unf=p1u, per_task_pass10=per_task, build_seconds=0.0, peak_vram_gb=0.0,
            n_items=len(self.idx), total_seconds=time.time() - t0, filter=flt, lite=True,
            lens_file=str(lens_path), constants=bool(b is not None), batch=True), indent=1))
        tick("write", t)
        return p10, p1


def copy_back(out_root, name):
    src, dst = Path(out_root) / name, R / "auto/runs" / name
    dst.mkdir(parents=True, exist_ok=True)
    for f in ("readout_filtered.csv", "readout_unfiltered.csv", "summary.json"):  # summary last
        with open(src / f, "rb") as a, open(dst / f, "wb") as o:
            shutil.copyfileobj(a, o)
    shutil.rmtree(src)


def done(name, lens):
    s = R / "auto/runs" / name / "summary.json"
    if not s.exists():
        return False
    return lens == "identity" or s.stat().st_mtime > Path(lens).stat().st_mtime


def claim(name):
    lk = R / "auto/runs" / f"{name}.lock"
    try:
        lk.mkdir()
        return lk
    except FileExistsError:
        if time.time() - lk.stat().st_mtime > 1800:
            os.utime(lk)
            return lk
        return None


def jobs_from_args(a):
    """[(lens path, const bool, filter, run name)] in order."""
    if a.x1_queue:
        import x1_score_all as Q
        return [(str(j[1]), j[4] == "1", j[3], f"{j[2]}_{j[3]}_heldout") for j in Q.plan()]
    files = list(a.lens)
    for g in a.glob:
        files += sorted(globmod.glob(str(R / g) if not g.startswith("/") else g))
    out = []
    for f in files:
        stem = "identity" if f == "identity" else Path(f).stem
        hb = False
        if f != "identity" and a.const in ("auto", "both", "off"):
            hb = torch.load(f, map_location="cpu", weights_only=False, mmap=True).get("b") is not None
        consts = {"on": [True], "off": [False], "auto": [hb], "both": [True, False] if hb else [False]}[a.const]
        for c in consts:
            suf = "__noconst" if (hb and not c) else ""
            for flt in a.filters.split(","):
                out.append((f, c, flt, f"{a.prefix}{stem}{suf}_{flt}_heldout"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="9b", choices=["9b", "2b"])
    ap.add_argument("--lens", nargs="*", default=[])
    ap.add_argument("--glob", action="append", default=[])
    ap.add_argument("--x1-queue", action="store_true")
    ap.add_argument("--prefix", default=None)
    ap.add_argument("--filters", default="f4,f1")
    ap.add_argument("--const", default="auto", choices=["auto", "on", "off", "both"])
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--loop", action="store_true")
    ap.add_argument("--idle", type=int, default=3)
    a = ap.parse_args()
    if a.prefix is None:
        a.prefix = f"x1_{a.tag}_"
    out_root = os.environ.get("OLENS_RUNS", "/dev/shm/olens/runs")
    S = Scorer(a.tag)
    print(f"[batch] setup {time.time() - T0:.0f}s: " + ", ".join(f"{k} {v:.0f}s" for k, v in TIMES.items()), flush=True)
    idle, failed = 0, set()
    while True:
        ran = 0
        for lens, const, flt, name in jobs_from_args(a):
            if name in failed or (not a.force and done(name, lens)):
                continue
            lk = claim(name)
            if lk is None:
                continue
            try:
                if not a.force and done(name, lens):
                    continue
                t = time.time()
                p10, p1 = S.score(lens, const, flt, name, out_root)
                copy_back(out_root, name)
                ran += 1
                print(f"{name} {time.time() - t:.0f}s batch heldout_pass10: {p10:.4f} heldout_pass1: {p1:.4f}", flush=True)
            except Exception as e:  # keep going; the run has no summary.json and is retried next process
                failed.add(name)
                print(f"FAILED {name}: {type(e).__name__}: {e}", flush=True)
            finally:
                try:
                    lk.rmdir()
                except OSError:
                    pass
        print(f"[batch] pass: {ran} runs; times so far: " + ", ".join(f"{k} {v:.0f}s" for k, v in TIMES.items()), flush=True)
        if not a.loop:
            break
        idle = 0 if ran else idle + 1
        if idle >= a.idle:
            break
        time.sleep(60)
    print("[batch] finished", flush=True)


if __name__ == "__main__":
    main()
