#!/bin/bash
# wait until GPU 0 or 2 has >= 20 GB free, then run b2_jfit2.sh there: b2_jguard.sh <layout> <n> "<posts>"
while true; do
  g=$(nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | tr -d ',' | awk '$1==0||$1==2' | sort -k2 -n -r | awk '$2>=20480{print $1; exit}')
  [ -n "$g" ] && break; sleep 30
done
echo "gpu $g $(date +%T)"
exec bash /root/b2_jfit2.sh $g "$@"
