#!/usr/bin/env bash
# Prepare the competitions named, one after another, inside a 10 GB memory cap of their own: one that needs more is
# ended alone and said so, and is prepared on an Aurora node instead.
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
for id in "$@"; do
  [ -s "$KEEP/data/$id/prepared/public/description.md" ] && { echo "$(date +%H:%M) $id already prepared"; continue; }
  rm -rf "$KEEP/data/$id/raw" "$KEEP/data/$id/prepared"
  systemd-run --user --scope --quiet -p MemoryMax=10G -p MemorySwapMax=0 "$B/.venv/bin/python" "$SUITE/prepare.py" $id "$KEEP/data" > "$KEEP/prepare_logs/$id.log" 2>&1
  echo "$(date +%H:%M) $id exit $? | $(du -sh "$KEEP/data/$id" 2>/dev/null | cut -f1) | $(tail -1 "$KEEP/prepare_logs/$id.log" | tail -c 160)"
done
