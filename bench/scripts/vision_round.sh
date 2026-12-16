#!/bin/bash
# For one llama-server model with its mmproj: OCR all images (synthetic + private), then the classification set.
# Usage: vision_round.sh <label> <model gguf under $MODELS_DIR> <mmproj under $MODELS_DIR> [extra server args]
. "$(dirname "$0")/env.sh"
set -u
label=$1; model=$2; mmproj=$3; extra=${4:-}
P=$BENCH_DIR/paperless
export SERVE_EXTRA="--mmproj /models/$mmproj -c 12288 $extra"
export RUN_CMD="python3 -I $P/ocr_collect.py --base \$BASE --model \$MODEL_NAME --label \$LABEL --images $P/img $P/private/img && \
 if [ -f $P/classify.py ]; then python3 -I $P/classify.py --base \$BASE --model \$MODEL_NAME --label \$LABEL; fi"
$BENCH_DIR/scripts/serve_run.sh llamacpp "$label" "$model"
