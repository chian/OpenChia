#!/usr/bin/env bash
# Submit test jobs of one job file to Aurora's two test queues as each has room (each takes one job of a user at a
# time), keep the model token fresh while any is waiting or running, and print the end of each one's output when all
# have ended:
#   submit_tests.sh JOB_FILE "LABEL|NAME|VARS" ...      VARS is the qsub -v list without LABEL
# JOB_FILE is a job file of this repository; qsub reads it from standard input, so nothing of it is kept on Aurora but
# what the scheduler keeps. WALLTIME (default 00:59:00) is each job's time.
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
W=/lus/flare/projects/BioReason-Aurora-Test/chian/gpal-bench
job=$(realpath -e "${1:-}") && shift || { echo "submit_tests.sh JOB_FILE \"LABEL|NAME|VARS\" ..." >&2; exit 1; }
A() { timeout 60 bash "$here/aurora.sh" "$1" 2>/dev/null; }
pending=("$@"); labels=(); n=0
while :; do
  state=$(A "qstat -u chian 2>/dev/null | awk 'NR>5{print \$3}' | sort | uniq -c | tr '\n' ' '; echo ok" < /dev/null)
  if [ -n "$state" ]; then
    for q in debug debug-scaling; do
      short=${q:0:7}
      if [ ${#pending[@]} -gt 0 ] && ! echo "$state" | grep -q " $short"; then
        IFS='|' read -r label name vars <<< "${pending[0]}"
        got=$(A "qsub -q $q -l select=1 -l walltime=${WALLTIME:-00:59:00} -N $name -o $W/results/$label.out -v LABEL=$label,$vars - 2>&1 | tail -1" < "$job")
        case "$got" in *aurora-pbs*) echo "$(date +%H:%M) submitted $label to $q: ${got%%.*}"; labels+=("$label"); pending=("${pending[@]:1}"); state="$state $short";; esac
      fi
    done
    [ ${#pending[@]} = 0 ] && ! echo "$state" | grep -q "debug" && break
  fi
  n=$((n+1))
  [ $((n % 15)) = 0 ] && /home/chia/alcf-tokens-env/bin/alcf-tokens get-token inference | timeout 40 bash "$here/aurora.sh" "umask 077; cat > $W/model-token.new && mv $W/model-token.new $W/model-token" 2>/dev/null
  sleep 60
done
for label in "${labels[@]}"; do
  echo "=================== $label"
  A "tail -40 $W/results/$label.out" < /dev/null | cut -c1-600
done
