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

Pod env: CUDA_VISIBLE_DEVICES=2 HF_HUB_OFFLINE=1 PYTHONPATH=$R/src /root/jpp_lens/.venv/bin/python.
