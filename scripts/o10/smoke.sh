export CUDA_VISIBLE_DEVICES=3; V=/root/vllmenv/bin/python; P=/root/o9venv/bin/python; O=/workspace/o-lens-improvement/.hf27/o10
until [ -s $O/text_0.jsonl ]; do sleep 5; done; sleep 5
$V relabel.py run 0 0 1 l3 && $P prep.py && $P cap.py 0 1 && $P ar.py ASKL --steps 20
$P rl.py released --steps 3 --smoke
