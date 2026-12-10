# x1 gate (9B, test split, full filter f4)

Scorer: auto/evaluate.py executed by scripts/x1/x1_cpu_eval.py on the hub CPU (device cpu; nothing else changed).

| lens | registered run | rerun | top-10 reg / rerun | top-1 reg / rerun | top-10 unf | top-1 unf | exact |
|---|---|---|---|---|---|---|---|
| J-lens | w1_9b_J0_f4_test | x1_gate_J0_f4_test | 40.8 / 40.8 | 21.7 / 21.7 | 31.0 / 31.0 | 13.6 / 13.6 | yes |
| released J++ | w1_9b_JPP0_f4_test | x1_gate_JPP0_f4_test | 59.1 / 59.1 | 37.4 / 37.4 | 54.5 / 54.5 | 32.2 / 32.2 | yes |

Exact = pass10, pass1, pass10_unf, pass1_unf and per-task pass10 equal as floats.

## Wrapper check

released J++ written as an INTERFACE file (float16 on disk; scripts/x1/x1_convert.py released JPP), scored through auto/candidates/x1_lens.py, compared row by row with auto/candidates/jpp.py (plain h @ JPP.T) on CPU (all columns except `lens` = run name):

- readout_filtered.csv: 1673 rows vs 1673 rows, identical: yes (sha1 db18cc7d2066 / db18cc7d2066)
- readout_unfiltered.csv: 1673 rows vs 1673 rows, identical: yes (sha1 889b966021d5 / 889b966021d5)
- fp16 INTERFACE file, readout_filtered.csv: 0 of 1673 ranks differ (max abs diff 0)
- fp16 INTERFACE file, readout_unfiltered.csv: 0 of 1673 ranks differ (max abs diff 0)
- fp16 INTERFACE file: top-10 59.06 / top-1 37.45 vs jpp.py 59.06 / 37.45; summary numbers equal: True
- fp32 copy (diagnostic), readout_filtered.csv: 0 of 1673 ranks differ (max abs diff 0)
- fp32 copy (diagnostic), readout_unfiltered.csv: 0 of 1673 ranks differ (max abs diff 0)
- fp32 copy (diagnostic): top-10 59.06 / top-1 37.45 vs jpp.py 59.06 / 37.45; summary numbers equal: True
- for information: w1_alens.py JPP0 (the registered J++ row) vs plain jpp.py, readout_filtered.csv: 936 of 1673 ranks differ (max 725); w1_alens normalises the transported vector, which moves deep ranks through the final norm's epsilon / bf16
- for information: registered GPU run vs CPU rerun, readout_filtered.csv: 106 of 1673 ranks differ (max 131); summary numbers equal (table above)
- for information: w1_alens.py JPP0 (the registered J++ row) vs plain jpp.py, readout_unfiltered.csv: 989 of 1673 ranks differ (max 1004); w1_alens normalises the transported vector, which moves deep ranks through the final norm's epsilon / bf16
- for information: registered GPU run vs CPU rerun, readout_unfiltered.csv: 130 of 1673 ranks differ (max 172); summary numbers equal (table above)
- registered GPU run vs CPU rerun, readout_filtered.csv identical row by row: no
- registered GPU run vs CPU rerun, readout_unfiltered.csv identical row by row: no

CPU wall time per run: x1_gate_JPP0_f4_test 598s; x1_gate_J0_f4_test 596s; x1_gate_wrapJPP_f4_test 629s; x1_gate_wrapJPP32_f4_test 647s; x1_gate_jppplain_f4_test 648s

**GATE PASSED**
