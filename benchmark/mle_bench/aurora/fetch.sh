#!/bin/bash
# On an Aurora login node: read "COMPETITION<TAB>LINK" lines from standard input and download each archive into
# $W/mle/zips, four at a time, detached from the connection that started it. The links are held in memory only: never
# in a file, a log or a command line, which other users of the node could read.
W=/lus/flare/projects/BioReason-Aurora-Test/chian/gpal-bench
Z=$W/mle/zips; mkdir -p "$Z"
lines=$(cat)
one() {
  name=$1
  [ -s "$Z/$name.zip" ] && { echo "$(date -u +%T) $name is there"; return; }
  said=$(printf 'url = "%s"\n' "$link" | curl -fsS --retry 5 --retry-delay 10 -C - -o "$Z/$name.zip.part" -K - 2>&1); code=$?
  if [ $code = 0 ]; then mv "$Z/$name.zip.part" "$Z/$name.zip"; echo "$(date -u +%T) $name $(stat -c %s "$Z/$name.zip")"
  else echo "$(date -u +%T) $name FAILED with curl's code $code: $(printf '%s' "$said" | sed 's/http[^ ]*/LINK/g' | tail -1)"; fi
}
(
  while IFS=$'\t' read -r name link; do
    while [ "$(jobs -rp | wc -l)" -ge 4 ]; do sleep 1; done
    one "$name" < /dev/null &
  done <<< "$lines"
  wait; echo "all ended"
) >> "$Z/fetch.log" 2>&1 < /dev/null &
disown; echo "started $(printf '%s\n' "$lines" | wc -l) downloads"
