#!/bin/bash
# Usage: run_bench.sh <label> <model path relative to $MODELS_DIR> "<llama-bench args>" [image]
# Runs bench.yaml through Ansible on deepthought, logs wall power (Shelly via sub.py) and GPU stats (nvidia-smi) meanwhile.
. "$(dirname "$0")/env.sh"
set -u
label=$1; model=$2; args=$3; image=${4:-ghcr.io/ggml-org/llama.cpp:full-cuda-b13235}
ts=$(date +%Y%m%dT%H%M%S); R=$RESULTS_DIR; mkdir -p $R
name="$label-$ts"
$POWER_PY $POWER_METER 7200 > $R/$name.power.log 2>&1 & PM=$!
nvidia-smi --query-gpu=timestamp,memory.used,power.draw,utilization.gpu --format=csv,noheader,nounits -l 1 > $R/$name.gpu.csv & NV=$!
start=$(date +%s)
cd "$ANSIBLE_DIR"
$ANSIBLE_PLAYBOOK $BENCH_DIR/ansible/bench.yaml --limit deepthought \
  -e "$(python3 -c 'import json,sys;print(json.dumps({"bench_model":sys.argv[1],"bench_args":sys.argv[2],"bench_image":sys.argv[3],"bench_name":sys.argv[4]}))' "$model" "$args" "$image" "$name")" \
  > $LOG_DIR/$name.ansible.log 2>&1; rc=$?
end=$(date +%s)
sleep 2; kill $PM $NV 2>/dev/null; wait 2>/dev/null
python3 $BENCH_DIR/scripts/summarize.py "$R/$name" "$start" "$end" "$rc"
