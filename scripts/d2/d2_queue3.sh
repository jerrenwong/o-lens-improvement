#!/bin/bash
# d2: run a queue of d2_dump.sh lines (ON THE POD). Queue line: <tag>|<candidate.py>|<lens name>|VAR=value ...
# Lines may be appended while it runs; it re-reads the file and stops when every line is done and the file ends with
# a line "END". Waits for >= 25 GB free on GPU 0 before each dump.
cd /workspace/o-lens-improvement
q=$1; done_f=/workspace/.fleet/jobs/wong-olens6/$(basename $q).done; touch $done_f
while true; do
  line=$(grep -v '^#' "$q" | grep -v '^\s*$' | grep -vxF -f "$done_f" | head -1)
  [ -z "$line" ] && { sleep 30; continue; }
  [ "$line" = "END" ] && break
  until [ "$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)" -ge 25000 ]; do sleep 30; done
  IFS='|' read -r tag cand name vars <<< "$line"
  # shellcheck disable=SC2086
  flock /root/d2gpu_c.lock bash scripts/d2/d2_dump.sh "$tag" "$cand" "$name" $vars
  echo "$line" >> "$done_f"
done
echo "queue $q finished"
