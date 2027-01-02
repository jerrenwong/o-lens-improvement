# pull.sh <gpu> <arm> <seed>: RL with KL .1 from an existing reader, then readouts
cd /root/o12; L=/root/o12/logs; P=/root/o9venv/bin/python; export CUDA_VISIBLE_DEVICES=$1 HF_HOME=/dev/shm/hf HF_HUB_CACHE=/dev/shm/hf/hub HF_HUB_OFFLINE=1 TMPDIR=/dev/shm PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
n=$2_kl0.1; s=""; [ $3 != 0 ] && { n=${n}_s$3; s="--seed $3"; }
{ $P rl.py $2 --kl 0.1 $s && $P wsb_gen.py o12_RL150_$n RL150_$n 128 0 --fams association_hard,poetry && $P gen.py RL150_$n RL150_$n && echo "PULL DONE $n"; } > $L/pull_$n.log 2>&1; echo "EXIT $?" >> $L/pull_$n.log
