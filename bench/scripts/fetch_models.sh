#!/bin/bash
# Download GGUF files from Hugging Face into $MODELS_DIR/<repo>/ and verify sha256 against the LFS oid.
. "$(dirname "$0")/env.sh"
set -u
LIST=(
 "unsloth/Qwen3.5-4B-GGUF Qwen3.5-4B-Q4_K_M.gguf"
 "unsloth/gemma-4-12b-it-GGUF gemma-4-12b-it-Q4_K_M.gguf"
 "unsloth/gemma-4-12b-it-GGUF mmproj-F16.gguf"
 "Qwen/Qwen3-VL-8B-Instruct-GGUF Qwen3VL-8B-Instruct-Q4_K_M.gguf"
 "Qwen/Qwen3-VL-8B-Instruct-GGUF mmproj-Qwen3VL-8B-Instruct-F16.gguf"
 "unsloth/Qwen4-35B-A3B-GGUF UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf"
 "unsloth/Qwen4-35B-A3B-GGUF UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00002-of-00002.gguf"
 "unsloth/Qwen4-35B-A3B-GGUF mmproj-F16.gguf"
)
OUT=$INVENTORY_DIR/models.tsv
for e in "${LIST[@]}"; do
  set -- $e; repo=$1; f=$2; dst=$MODELS_DIR/$repo/$f; mkdir -p "$(dirname "$dst")"
  d=$(dirname "$f"); [ "$d" = "." ] && d=""
  exp=$(curl -s "https://huggingface.co/api/models/$repo/tree/main${d:+/$d}" | python3 -I -c "import json,sys; n=sys.argv[1]; [print(x['lfs']['oid']) for x in json.load(sys.stdin) if x['path']==n]" "$f")
  sha=$(curl -sI "https://huggingface.co/$repo/resolve/main/$f" | grep -i '^x-repo-commit' | awk '{print $2}' | tr -d '\r')
  echo "$(date +%T) fetching $repo/$f"
  curl -L --retry 5 -C - -s -o "$dst" "https://huggingface.co/$repo/resolve/main/$f"
  got=$(sha256sum "$dst" | awk '{print $1}')
  st=$([ "$got" = "$exp" ] && echo OK || echo MISMATCH)
  printf "%s\t%s\t%s\t%s\t%s\t%s\n" "$repo" "$f" "$sha" "$(stat -c %s "$dst")" "$got" "$st" | tee -a $OUT
done
echo DONE
