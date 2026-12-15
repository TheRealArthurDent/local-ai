#!/bin/bash
# Resumable download of the Strata Qwen4-35B-A3B Compact pack + PLE-Q4 lookup table, checked against the repo's SHA256SUMS.txt
. "$(dirname "$0")/env.sh"
set -u
repo=strata-engine/Qwen4-35B-A3B-Strata; dir=$MODELS_DIR/$repo; mkdir -p "$dir"
sums=$(curl -sL "https://huggingface.co/$repo/resolve/main/SHA256SUMS.txt")
for f in Qwen4-35B-A3B-Compact.strata Qwen4-35B-A3B-PLE-Q4.gguf; do
  echo "$(date +%T) fetching $f"
  curl -L --retry 10 -C - -s -o "$dir/$f" "https://huggingface.co/$repo/resolve/main/$f"
  exp=$(echo "$sums" | awk -v f="$f" '$2==f{print $1}' | head -1); got=$(sha256sum "$dir/$f" | awk '{print $1}')
  printf "%s\t%s\t-\t%s\t%s\t%s\n" "$repo" "$f" "$(stat -c %s "$dir/$f")" "$got" "$([ "$got" = "$exp" ] && echo OK || echo MISMATCH)" | tee -a $INVENTORY_DIR/models.tsv
done
echo DONE
