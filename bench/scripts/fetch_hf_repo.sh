#!/bin/bash
# Resumable download of a whole HF repo at a pinned revision into $MODELS_DIR/<repo>; LFS files are checked against their sha256.
# Usage: fetch_hf_repo.sh <repo> <revision>
. "$(dirname "$0")/env.sh"
set -u
repo=$1; rev=$2; dir=$MODELS_DIR/$repo; mkdir -p "$dir"
tree=$(curl -s "https://huggingface.co/api/models/$repo/tree/$rev?recursive=1")
echo "$tree" | python3 -I -c "
import json,sys
for f in json.load(sys.stdin):
    if f['type']=='file': print(f['path'], f.get('size',0), (f.get('lfs') or {}).get('oid','-'))" | while read -r f size oid; do
  mkdir -p "$dir/$(dirname "$f")"
  while [ "$(stat -c %s "$dir/$f" 2>/dev/null || echo 0)" -lt "$size" ]; do
    echo "$(date +%T) fetching $f ($(stat -c %s "$dir/$f" 2>/dev/null || echo 0)/$size)"
    curl -L --retry 10 --retry-all-errors -C - -s -o "$dir/$f" "https://huggingface.co/$repo/resolve/$rev/$f" || sleep 30
  done
  if [ "$oid" != "-" ]; then got=$(sha256sum "$dir/$f" | awk '{print $1}'); st=$([ "$got" = "$oid" ] && echo OK || echo MISMATCH)
    printf "%s\t%s\t%s\t%s\t%s\t%s\n" "$repo" "$f" "$rev" "$size" "$got" "$st" | tee -a $INVENTORY_DIR/models.tsv; fi
done
echo DONE
