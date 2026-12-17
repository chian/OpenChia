#!/bin/bash
# memory.sh CONTAINER PROGRAM RECORD OUT: while the container runs, a line every 30 seconds: the memory GPAL's own
# process holds and the most it has held, what everything in the container holds, the log's size and the goes made.
container=$1; program=$2; record=$3; out=$4; began=$(date +%s)
printf 'seconds\tgpal_MB\tgpal_most_MB\teverything_MB\tlog_MB\tgoes\n' > "$out"
for _ in $(seq 120); do [ "$(podman inspect --format '{{.State.Running}}' "$container" 2>/dev/null)" = true ] && break; sleep 5; done
while top=$(podman inspect --format '{{.State.Pid}}' "$container" 2>/dev/null) && [ "${top:-0}" -gt 0 ]; do
  size=$(stat -c %s "$record" 2>/dev/null || echo 0); goes=$(grep -c '^{"event": "go"' "$record" 2>/dev/null)
  ps -eo pid=,ppid=,rss=,args= | awk -v top="$top" -v s="$(( $(date +%s) - began ))" -v log_mb="$(( size / 1048576 ))" -v goes="${goes:-0}" -v program="$program" '
    { up[$1]=$2; rss[$1]=$3; if (index($0, program) && $0 !~ /relay.py|podman|conmon/) g=$1 }
    END { for (p in up) { q=p; n=0; while (q in up && q != top && n++ < 60) q=up[q]; if (q == top) all+=rss[p] }
          most=0; f="/proc/" g "/status"; if (g) while ((getline line < f) > 0) if (line ~ /^VmHWM/) { split(line, a, /[ \t]+/); most=a[2] }
          printf "%s\t%.0f\t%.0f\t%.0f\t%s\t%s\n", s, rss[g]/1024, most/1024, all/1024, log_mb, goes }' >> "$out"
  sleep 30
done
