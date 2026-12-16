#!/bin/bash
# Usage: serve_run.sh <runtime: llamacpp|ik|ollama> <label> <model path under $MODELS_DIR> [ollama name]
# Starts the server container via serve.yaml, runs serve_bench.py against it, then removes the container.
. "$(dirname "$0")/env.sh"
set -u
rt=$1; label=$2; model=$3; oname=${4:-}
P=$ANSIBLE_PLAYBOOK; Y=$BENCH_DIR/ansible/serve.yaml
L=$LOG_DIR/serve-$label-$(date +%Y%m%dT%H%M%S).log
cd "$ANSIBLE_DIR"
case $rt in
  llamacpp|ik)
    img=ghcr.io/ggml-org/llama.cpp:server-cuda-b13235; [ $rt = ik ] && img=${IK_IMAGE:-ghcr.io/ikawrakow/ik-llama-cpp:cu12-server-5325}
    ex=$(python3 -c 'import json,sys;print(json.dumps({"serve_image":sys.argv[1],"serve_command":f"-m /models/{sys.argv[2]} -ngl 99 -c 8192 --host 0.0.0.0 --port 8080 --jinja {sys.argv[3]}","serve_ready_path":"/health"}))' "$img" "$model" "${SERVE_EXTRA:-}")
    name=$(basename $model .gguf); base=http://127.0.0.1:18080/v1 ;;
  ollama)
    ex=$(python3 -c 'import json,os,sys;print(json.dumps({"serve_image":"ollama/ollama:0.40.22","serve_port":11434,"serve_env":{"OLLAMA_KEEP_ALIVE":"-1","OLLAMA_HOST":"0.0.0.0:11434"},"serve_volumes":["ollama-bench:/root/.ollama",os.environ["BENCH_DIR"]+"/modelfiles:/modelfiles:ro"],"serve_exec":[["ollama","create",sys.argv[1],"-f",f"/modelfiles/{sys.argv[1]}.Modelfile"]]}))' "$oname")
    name=$oname; base=http://127.0.0.1:18080/v1 ;;
esac
$P $Y --limit deepthought -e "$ex" -e "serve_models_dir=$MODELS_DIR" > $L 2>&1 || { echo "start failed, see $L"; tail -20 $L; $P $Y --limit deepthought -e serve_state=absent >> $L 2>&1; exit 1; }
if [ -n "${RUN_CMD:-}" ]; then
  BASE=$base MODEL_NAME=$name LABEL=$label bash -c "$RUN_CMD"; rc=$?
elif [ "${COLLECT:-0}" = 1 ]; then
  python3 -I $BENCH_DIR/quality/collect.py --base $base --model "$name" --label "$label" ${COLLECT_ARGS:-}; rc=$?
else
  python3 -I $BENCH_DIR/scripts/serve_bench.py --base $base --model "$name" --label "$label"; rc=$?
fi
$P $Y --limit deepthought -e serve_state=absent -e "$ex" -e "serve_models_dir=$MODELS_DIR" >> $L 2>&1
exit $rc
