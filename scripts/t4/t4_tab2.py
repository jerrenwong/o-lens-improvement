"""t4 tables: python t4_tab.py <exp> ; rows defined here; writes runs/t4/table_<exp>.md and table_<exp>_diff.md via x1_table.py"""
import os, subprocess, sys
R = "/workspace/o-lens-improvement"
PY = os.environ.get("PY", "/root/jpp_lens/.venv/bin/python")
REF = [("Jpp_released", "x1_9b_ref_jpp"), ("logit", "x1_9b_ref_logit")]
A_REF = [("A_T1ridge_all", "x1_9b_map__asked__nall__ridge"), ("A_T1recipe_all", "x1_9b_map__asked__nall__ce")]
S_REF = [("S_T1ridge", "x1_9b_map__next_same__nall__ridge"), ("S_T1recipe_tuned", "x1_9b_map__next_same__nall__ce")]
T_REF = [("T33_T1ridge_n16k", "x1_9b_map__next_33__n16384__ridge"), ("T33_T1recipe_n16k", "x1_9b_map__next_33__n16384__ce")]
t = lambda s: "t4_9b_t4__" + s
EXP = {}
EXP["i"] = ([("A_none_all", t("asked__nall__ridge__none__T1")), ("A_none_n1024", t("asked__n1024__ridge__none__T1")),
             ("A_T1ridge_n1024", "x1_9b_map__asked__n1024__ridge"), ("A_T1recipe_n1024", "x1_9b_map__asked__n1024__ce"),
             ("S_jppfree", t("next_same__nall__jppfree__none__T1")), ("S_jppprox", t("next_same__nall__jppprox100__none__T1")),
             ("S_ridge", t("next_same__nall__ridge__none__T1")), ("S_jppprox1", t("next_same__nall__jppprox1__none__T1")),
             ("T33_jppfree", t("next_33__n16384__jppfree__none__T1")), ("T33_jppprox", t("next_33__n16384__jppprox100__none__T1")),
             ("T33_ridge", t("next_33__n16384__ridge__none__T1"))] + A_REF + S_REF + T_REF + REF,
            ["A_none_all-A_T1ridge_all", "A_none_all-A_T1recipe_all", "A_none_n1024-A_T1recipe_n1024", "A_none_n1024-A_T1ridge_n1024",
             "S_jppfree-Jpp_released", "S_jppprox1-Jpp_released", "S_jppprox-Jpp_released", "S_ridge-S_T1ridge", "S_ridge-S_T1recipe_tuned", "S_jppprox-S_T1recipe_tuned",
             "T33_jppfree-Jpp_released", "T33_jppprox-Jpp_released", "T33_ridge-T33_T1ridge", "T33_ridge-T33_T1recipe_n16k"])
FORMS = ["none", "tokens", "words", "top10"]
EXP["ii"] = ([(f"A_{f}", t(f"asked__nall__ridge__{f}__T1")) for f in FORMS] +
             [(f"S_jppprox_{f}", t(f"next_same__nall__jppprox100__{f}__T1")) for f in FORMS] +
             [(f"S_jppfree_{f}", t(f"next_same__nall__jppfree__{f}__T1")) for f in FORMS] +
             [(f"T33_jppprox_{f}", t(f"next_33__n16384__jppprox100__{f}__T1")) for f in FORMS] + A_REF + S_REF + T_REF + REF,
             [f"A_{f}-A_T1recipe_all" for f in FORMS[:3]] + [f"A_{f}-A_T1ridge_all" for f in FORMS] +
             [f"S_jppprox_{f}-Jpp_released" for f in FORMS] + [f"T33_jppprox_{f}-Jpp_released" for f in FORMS] +
             ["A_tokens-A_none", "A_words-A_tokens", "S_jppprox_tokens-S_jppprox_none", "T33_jppprox_tokens-T33_jppprox_none"])
TS = ["0.25", "0.5", "1", "2", "4", "top1"]
TT = lambda x: x.replace(".", "p")
EXP["iii"] = ([(f"A_{f}_T{TT(x)}", t(f"asked__nall__ridge__{f}__T{x}")) for f in ("none", "tokens") for x in TS] +
              [(f"S_{f}_T{TT(x)}", t(f"next_same__nall__jppprox100__{f}__T{x}")) for f in ("none", "tokens") for x in TS] +
              [(f"T33_{f}_T{TT(x)}", t(f"next_33__n16384__jppprox100__{f}__T{x}")) for f in ("none", "tokens") for x in TS] + A_REF + REF,
              [f"A_{f}_T{TT(x)}-A_{f}_T1" for f in ("none", "tokens") for x in TS if x != "1"] +
              [f"S_{f}_T{TT(x)}-S_{f}_T1" for f in ("none", "tokens") for x in TS if x != "1"] +
              [f"T33_{f}_T{TT(x)}-T33_{f}_T1" for f in ("none", "tokens") for x in TS if x != "1"])
e = sys.argv[1]
rows, pairs = EXP[e]
have = lambda s: os.path.exists(f"{R}/auto/runs/{s}_f4_heldout/summary.json")
ok = [(n, s) for n, s in rows if have(s)]
names = {n for n, _ in ok}
pairs = [p for p in pairs if all(x in names for x in p.split("-"))]
cmd = ["env", "-u", "PYTHONPATH", PY, f"{R}/scripts/x1/x1_table.py"]
args = [f"{n}={s}" for n, s in ok]
subprocess.run(cmd + ["table"] + args + ["--out", f"{R}/runs/t4/table_{e}.md"], check=True, stdout=subprocess.DEVNULL)
if pairs:
    subprocess.run(cmd + ["diff"] + args + sum([["--pair", p] for p in pairs], []) + ["--out", f"{R}/runs/t4/table_{e}_diff.md"],
                   check=True, stdout=subprocess.DEVNULL)
print(f"exp {e}: {len(ok)}/{len(rows)} rows, {len(pairs)} pairs; missing: {[n for n, s in rows if not have(s)]}")
