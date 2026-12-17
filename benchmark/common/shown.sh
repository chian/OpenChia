# What every wall takes after its own arguments: [--show FOLDER]... -- ARGV...   Read with `.` by each wall.sh, whose
# own arguments it takes these off. It leaves
#   shown    bwrap's words that show each FOLDER read-only at its own path. A wall hides runs/; a command run in it
#            reads an Episode folder kept there only when it is named here;
#   inside   ARGV, the command to run in the wall.
# Nothing is copied: the folder inside is the folder outside. Nothing that is, or holds, or lies in a folder where
# benchmarks keep answers is ever shown: runs/bench (prepared data, caches, the harnesses' logs, trials) and runs/hpc
# (the logs of the runs made elsewhere, with their targets). Links are followed first, so a link shows what it leads to.
shown=()
while [ "${1:-}" = "--show" ]; do
  folder=$(realpath -e "${2:-}") && [ -d "$folder" ] || { echo "wall: --show ${2:-} is not a folder" >&2; exit 1; }
  shift 2
  case "$folder/" in "$R"/*) ;; *) echo "wall: $folder is not in $R, so it is not shown" >&2; exit 1 ;; esac
  for answers in "$R/runs/bench" "$R/runs/hpc"; do
    case "$answers/" in "$folder"/*) echo "wall: $folder holds $answers, where benchmarks' answers are, and is not shown" >&2; exit 1 ;; esac
    case "$folder/" in "$answers"/*) echo "wall: $folder is in $answers, where benchmarks' answers are, and is not shown" >&2; exit 1 ;; esac
  done
  shown+=(--ro-bind "$folder" "$folder")
done
if [ "${1:-}" != "--" ] || [ $# -lt 2 ]; then
  echo "wall: after its own arguments a wall takes [--show FOLDER]... -- ARGV..., the command to run in it; got: $*" >&2; exit 1
fi
shift
inside=("$@")
