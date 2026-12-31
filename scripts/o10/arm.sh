# arm.sh <arm> <gpu>: AR done -> reader -> readouts -> RL -> readouts
a=$1; export CUDA_VISIBLE_DEVICES=$2; J=/workspace/.fleet/jobs/wong-olens10; P=/root/o9venv/bin/python; C=/workspace/o-lens-improvement/.hf27/o10/ckpt; F="--fams association_hard,poetry"
until grep -q "AR DONE" $J/ar_$a.log; do grep -qE "Error|OutOfMemory" $J/ar_$a.log && exit 1; sleep 10; done; sleep 15
[ -s $C/INV_$a.safetensors ] || $P reader.py $a || exit 2
[ -s $C/RL150_$a.safetensors ] || $P rl.py $a || exit 3
$P gen.py RL150_$a RL150_$a; $P wsb_gen.py o10_RL150_$a RL150_$a 128 0 $F
$P gen.py INV_$a INV_$a; $P wsb_gen.py o10_INV_$a INV_$a 128 0 $F
echo ARM DONE $a
