export CUDA_VISIBLE_DEVICES=0; P=/root/o9venv/bin/python; F="--fams association_hard,poetry"
$P gen.py REL150 rl150; $P wsb_gen.py o10_REL150 rl150 128 0 $F; $P wsb_gen.py o10_REL600 rl600 128 0 $F; $P wsb_gen.py o10_RELINV inverter 128 0 $F; echo REF DONE
