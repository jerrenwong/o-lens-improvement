# t6: crossed-pair two-hop test (Task 6)

| file | what |
|---|---|
| t6_common.py | half split, alias match, first-token rule (= hop_data STOP / normal_form) |
| t6_verify.py | pod: generation for all candidates -> .hf27/t6/verify_gen.json |
| t6_select.py | hub: keep rules -> probes/twohop_pairs_v1.json, runs/t6/verify.md |
| t6_readout.py | pod: lens read-outs on half A of the frozen set |
| t6_analyze.py | pod (CPU): analysis of runs/t6/SPEC.md -> results.md, examples.md |
| t6_x.py, t6_xanalyze.py | EXPLORATORY (post hoc): name-token split, role shuffle, desc subsets, examples_desc.md |
| launch.sh, commit.sh | launcher; commit with a private index on /dev/shm |

| t6_halfB.py, gate_b.sh, run_b.sh | half B (24 Dec): gate, merge, side-by-side tables |
| t6v2_analyze.py, t6_select_v2md.py, run_v2.sh | easier pair set v2 (`T6_SET=v2 T6_HALF=all`) |
| ../t6v3/ (gen_candidates.py, ver2.sh, merge_gen.py, analyze.py, posthoc*.py) | larger set v3 (`T6_SET=v3 T6_HALF=all`). `launch_c.sh` runs a copy of the code in /root/olens_code on the pod: with code on the network disk, generation was 10 or more times slower |
| launch_b.sh, commit_b.sh | launcher for wong-olens9 GPU 0; commit helper with its own index |

T6_SET / T6_HALF / T6_TAG (t6_common.py) choose the pairs and output folders; without them every script does the original v1 half A run.

Pod env: CUDA_VISIBLE_DEVICES=2 HF_HUB_OFFLINE=1 PYTHONPATH=$R/src /root/jpp_lens/.venv/bin/python.
