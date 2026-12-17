#!/bin/bash
# Prepare one MLE-bench competition on an Aurora node with the benchmark's own code, from its archive already fetched
# (fetch.sh), and keep its public folder as GIVEN/ID.tar (never its answers); then try draw 1 of it (../draw.py):
#   prepare.sh COMPETITION
# Expects node_setup.sh read. Its outcome is one line, also kept as GIVEN/ID.txt, and what the benchmark said is GIVEN/ID.log.
id=$1
. "$(dirname "$0")/node.sh"
log=$GIVEN/$id.log; at=$(date +%s); data=$R/mle/data
mkdir -p "$GIVEN" "$data"
mle_ready > /dev/null || { echo "$id: the MLE-bench room could not be made on $(hostname)"; exit 1; }
if [ ! -s "$GIVEN/$id.tar" ]; then
  bench_python "-v $ZIPS:$ZIPS:ro -v $data:$data -v $SUITE/aurora:/aurora:ro" /aurora/prepare_zip.py "$id" "$ZIPS/$id.zip" "$data" > "$log" 2>&1
  code=$?
  if [ $code != 0 ] || [ ! -s "$data/$id/prepared/public/description.md" ]; then echo "$id: NOT PREPARED, code $code, $(( $(date +%s) - at ))s" | tee "$GIVEN/$id.txt"; exit 1; fi
  tar cf "$GIVEN/$id.tar.part" -C "$data/$id/prepared/public" . && mv "$GIVEN/$id.tar.part" "$GIVEN/$id.tar"
  # The benchmark's own answers are not needed on the node any more: a training problem's are drawn from the public folder.
  rm -rf "${data:?}/$id"
fi
ready=$(( $(date +%s) - at )); at=$(date +%s)
drew=$(drawn "$id" 1 2> "$R/mle/drawn-$id.said"); said=$(tail -1 "$R/mle/drawn-$id.said")
same=$(diff <(tar tf "$GIVEN/$id.tar" | awk -F/ '$2 != "" { print $2 }' | sort -u) <(ls -A "$drew/$id/prepared/public" 2> /dev/null | sort) > /dev/null && echo "the same files at the top" || echo "OTHER FILES at the top")
echo "$id | prepared ${ready}s | $(stat -c %s "$GIVEN/$id.tar") bytes | draw $(( $(date +%s) - at ))s | ${said:-THE DRAW FAILED} | $same" | tee "$GIVEN/$id.txt"
