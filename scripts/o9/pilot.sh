until [ -f /workspace/.fleet/jobs/wong-olens10/setup.exit ]; do sleep 5; done
[ "$(cat /workspace/.fleet/jobs/wong-olens10/setup.exit)" = 0 ] || exit 1
CUDA_VISIBLE_DEVICES=0 /root/o9venv/bin/python collect.py pilot
