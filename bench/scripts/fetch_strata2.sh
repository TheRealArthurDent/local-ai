#!/bin/bash
# Like fetch_strata.sh, but retries each file until it has the size Hugging Face lists (curl -C - resumes), then checks sha256.
. "$(dirname "$0")/env.sh"
set -u
repo=strata-engine/Qwen4-35B-A3B-Strata; dir=$MODELS_DIR/$repo; mkdir -p "$dir"
sums=$(curl -sL "https://huggingface.co/$repo/resolve/main/SHA256SUMS.txt")
tree=$(curl -s "https://huggingface.co/api/models/$repo/tree/main")
for f in Qwen4-35B-A3B-Compact.strata Qwen4-35B-A3B-PLE-Q4.gguf; do
  size=$(echo "$tree" | python3 -I -c "import json,sys;print(next(x['size'] for x in json.load(sys.stdin) if x['path']==sys.argv[1]))" "$f")
  while [ "$(stat -c %s "$dir/$f" 2>/dev/null || echo 0)" -lt "$size" ]; do
    echo "$(date +%T) fetching $f from $(stat -c %s "$dir/$f" 2>/dev/null || echo 0) of $size"
    curl -L --retry 10 --retry-all-errors -C - -s -o "$dir/$f" "https://huggingface.co/$repo/resolve/main/$f" || sleep 30
  done
  exp=$(echo "$sums" | awk -v f="$f" '$2==f{print $1}' | head -1); got=$(sha256sum "$dir/$f" | awk '{print $1}')
  printf "%s\t%s\t-\t%s\t%s\t%s\n" "$repo" "$f" "$(stat -c %s "$dir/$f")" "$got" "$([ "$got" = "$exp" ] && echo OK || echo MISMATCH)" | tee -a $INVENTORY_DIR/models.tsv
done
echo DONE
