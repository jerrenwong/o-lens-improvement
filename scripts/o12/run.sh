# run.sh: whole o12 chain on wong-olens10 (4 GPUs). Logs in /root/o12/logs, copied to /workspace/.fleet/jobs/wong-olens10/o12 every minute.
cd /root/o12; L=/root/o12/logs; W=/workspace/.fleet/jobs/wong-olens10/o12; mkdir -p $L $W; V=/root/vllmenv/bin/python; P=/root/o9venv/bin/python; C=/workspace/o-lens-improvement/.hf27/o10/ckpt; F="--fams association_hard,poetry"
export HF_HOME=/dev/shm/hf HF_HUB_CACHE=/dev/shm/hf/hub HF_HUB_OFFLINE=1 TMPDIR=/dev/shm PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
( while true; do for f in $L/*.log; do [ -f "$f" ] && tail -c 200000 "$f" > "$W/$(basename "$f")"; done; sleep 60; done ) & CP=$!
die() { echo "FAILED $1" >> $L/run.log; sleep 70; kill $CP; exit 1; }
if [ ! -s /dev/shm/o12/rows.pt ]; then
  ps_=(); for g in 0 1 2 3; do CUDA_VISIBLE_DEVICES=$g $V label.py $g 4 > $L/label$g.log 2>&1 & ps_+=($!); done; for p in ${ps_[@]}; do wait $p || die label; done
  $P prep.py > $L/prep.log 2>&1 || die prep
fi
ps_=(); for g in 0 1 2 3; do [ -s /dev/shm/o12/vec_$g.pt ] || { CUDA_VISIBLE_DEVICES=$g $P cap.py $g 4 > $L/cap$g.log 2>&1 & ps_+=($!); }; done; for p in ${ps_[@]}; do wait $p || die cap; done
echo "DATA READY $(date -u)" >> $L/run.log
reads() { $P wsb_gen.py o12_$1 $1 128 0 $F; $P gen.py $1 $1; }
arm() { export CUDA_VISIBLE_DEVICES=$2; { [ -s $C/AR_$1.safetensors -a -s /dev/shm/o12/inv_$1.pt ] || $P ar.py $1; } && { [ -s $C/INV_$1.safetensors ] || $P reader.py $1; } && { [ -s $C/RL150_$1.safetensors ] || $P rl.py $1; } && reads RL150_$1 && { [ $1 = SHOTS ] || reads INV_$1; } && echo "ARM DONE $1"; }
fourth() { export CUDA_VISIBLE_DEVICES=3; until [ -s $C/INV_SHOTS.safetensors ]; do sleep 20; done; sleep 40; reads INV_SHOTS; $P rl.py SHOTS --kl 0.1 && reads RL150_SHOTS_kl0.1 && echo "ARM DONE fourth"; }
arm SHOTS 0 > $L/arm_SHOTS.log 2>&1 & a=$!; arm SHOTS_SCR 1 > $L/arm_SHOTS_SCR.log 2>&1 & b=$!; arm NEXT_SCR 2 > $L/arm_NEXT_SCR.log 2>&1 & c=$!; fourth > $L/fourth.log 2>&1 & d=$!
wait $a $b $c $d; echo "ALL DONE $(date -u)" >> $L/run.log; sleep 70; kill $CP
