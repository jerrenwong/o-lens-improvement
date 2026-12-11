"""assemble runs/t4/results.md from table_{i,ii,iii}.md, their diffs, table_ii_layers.md, fit logs (validation agreement) and a summary file"""
import glob, json, os
R = "/workspace/o-lens-improvement/runs/t4"
rd = lambda f: open(f"{R}/{f}").read() if os.path.exists(f"{R}/{f}") else "(missing)\n"
fits = []
for f in sorted(glob.glob(f"{R}/fits/t4__*.json")):
    if f.endswith("__smoke.json"):
        continue
    d = json.load(open(f)); L = d["layers"]
    m = lambda k, s="fit": sum(L[l][s][k] for l in L) / len(L)
    fits.append(f"| {os.path.basename(f)[4:-5]} | {m('val_kl', 'start'):.3f} -> {m('val_full'):.3f} | {m('drift'):.3f} | "
                f"{m('agree_val', 'start'):.3f} -> {m('agree_val'):.3f} | {m('junk_top10', 'start'):.2f} -> {m('junk_top10'):.2f} | "
                f"{m('repeat_top10', 'start'):.2f} -> {m('repeat_top10'):.2f} |")
out = [rd("summary_top.md"), "\nSPEC: runs/t4/SPEC.md (commit 3e6c87f, amendment for next_33 n = 16,384). Prox sweep: runs/t4/prox_sweep.md. Reading: runs/t4/reading_notes.md.\n",
       "Row codes: A_ = A-lens side (target asked, ridge start, n = all unless named); S_ = J-lens side, target next_same, n = all; T33_ = J-lens side, target next_33, n = 16,384;",
       "jppfree / jppprox = J++ start free / with prox lambda = 100; ridge = Task 1 ridge start; _T1ridge / _T1recipe = Task 1's ridge map / top-10 CE recipe; Jpp_released = start map of the J++ rows.",
       "Form suffix (exp ii): none / tokens / words / top10. Temperature suffix (exp iii): T0p25 .. T4, Ttop1.\n",
       "## Experiment (i): simple version (form none, T = 1)\n", rd("table_i.md"), "### Paired bootstraps (i)\n", rd("table_i_diff.md"),
       "## Experiment (ii): fit-time form x read-time filter\n", rd("table_ii.md"), "### Paired bootstraps (ii)\n", rd("table_ii_diff.md"),
       "### Unfiltered top-1 and junk share per form, best layer and L24 (benchmark unfiltered read-out; junk / repeat share on pool validation rows)\n", rd("table_ii_layers.md"),
       "## Experiment (iii): target temperature (forms none and tokens)\n", rd("table_iii.md"), "### Paired bootstraps (iii), against T = 1 of the same form\n", rd("table_iii_diff.md"),
       "## Off-benchmark: pool validation rows (fit logs; means over layers)\n",
       "Validation KL to the fit's own target (start -> fit); drift ||W-W0||/||W0||; agreement = target's top-1 word in the lens's top 10 word tokens; junk / repeat = share of the UNFILTERED top-10 slots.\n",
       "| fit | val KL | drift | agreement | junk share | repeat share |", "|---|---|---|---|---|---|"] + fits
open(f"{R}/results.md", "w").write("\n".join(out) + "\n")
print("ok", len(fits))
