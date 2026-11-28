#!/bin/bash
# hub: wait until the pod sees the hub's version of each file (md5), up to 5 min.  bash scripts/d2/podsync.sh <files...>
cd /workspace/o-lens-improvement
for f in "$@"; do
  m=$(md5sum "$f" | cut -d' ' -f1)
  ssh wong-olens6 "cd /workspace/o-lens-improvement; for i in \$(seq 60); do [ \"\$(md5sum $f 2>/dev/null | cut -d' ' -f1)\" = $m ] && { echo synced $f; exit 0; }; sleep 5; done; echo NOT synced $f; exit 1"
done
