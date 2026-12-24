# pod: wait for the base env, then weights to /dev/shm/hf (another agent may share it), then the half-A gate
until [ -f /root/setup.exit ]; do sleep 5; done
[ "$(cat /root/setup.exit)" = 0 ] || exit 1
bash /workspace/o-lens-improvement/scripts/o8/o8_setup_pod2.sh || exit 1
bash /workspace/o-lens-improvement/scripts/o8hb/gate.sh
