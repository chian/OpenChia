#!/usr/bin/env bash
# One AstaBench sample's room: wall.sh TRIAL [--show FOLDER]... -- ARGV...
# The solver (solver.py) calls it from inside the benchmark's harness, after it has written the statement to
# TRIAL/wall/task/instruction.md and opened the tool service on TRIAL/wall/tools.sock; a person types setup.sh.
#
# Inside the wall there are: the code of this repository (read-only, without runs/, benchmark/, tests/, docs/ and
# .git), the working folder TRIAL/work at /work, the run's record folder TRIAL/gpal, the statement at /task, the
# `asta-tool` command, and the system's /usr. There is no network. Two unix sockets lead out: one to the model
# gateway, which holds the token outside, and one to the tool service, which serves the sample's own tools and
# nothing else. The benchmark's checkout, its datasets and caches (every gold answer and rubric is in one of them),
# the harness's logs, the grading code, the home folder and every credential do not exist inside.
#
# This is the room and nothing else: it knows nothing of what is run in it. ARGV is whatever command is run inside, and
# --show names a folder of the repository that command reads (benchmark/common/shown.sh). Inside, the command finds the
# statement at /task/instruction.md, the working folder /work, the model at http://127.0.0.1:8081/v1, and TRIAL/gpal
# to write to.
set -euo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
[ $# -ge 1 ] || { echo "wall.sh TRIAL [--show FOLDER]... -- ARGV..." >&2; exit 1; }
trial=$1; shift
. "$COMMON/shown.sh"
side=$trial/wall
mkdir -p "$trial/gpal" "$trial/work"
[ -f "$side/task/instruction.md" ] && [ -S "$side/tools.sock" ] || { echo "wall.sh: $side has no statement or no tool service" >&2; exit 1; }

# Limits. No AstaBench task sets a time, step, cost or tool-call limit (astabench/evals: no Task sets time_limit,
# message_limit, token_limit or working_limit; the paper's 100-step cap belongs to its ReAct agent, not to the task).
# A time limit given to the harness (--time-limit) is held by the harness: it cancels the solver, which ends this
# script's process group. So nothing here cuts the run.
#
# Machine. The benchmark fixes a machine only for the tasks that run in its Docker sandbox (sandbox_compose.yaml:
# 2 processors, 48 GB), and the solver refuses those tasks. For the literature tasks it fixes none, so the run is
# not held to any share of the processors or the memory.

# A unix socket's path may hold at most 107 characters, and a trial's folder is named by its task and sample. So the
# gateway is started in the trial's wall folder and binds the bare name, whose length no trial's name changes (the
# tool socket is made the same way by solver.py). bwrap binds the sockets by their long paths, which is allowed: only
# bind() and connect() are held to the limit.
(cd "$side" && exec /usr/bin/python3 "$COMMON/gateway.py" --socket model.sock --log gateway.log \
  --upstream "$MODEL_UPSTREAM" --token-command "$MODEL_TOKEN_COMMAND") &
gateway=$!
trap 'kill $gateway 2>/dev/null || true' EXIT
for _ in $(seq 100); do [ -S "$side/model.sock" ] && break; sleep 0.1; done

# Only the proof (prove.sh) makes TRIAL/proof: the names, sizes and hashes of the files that hold answers, never
# their contents.
proof=()
[ -d "$trial/proof" ] && proof=(--ro-bind "$trial/proof" /opt/proof)

# Nothing inside reads this script's standard input, so the wall is given none of it.
bwrap \
  --unshare-net --unshare-ipc --unshare-pid --die-with-parent \
  --ro-bind /usr /usr --ro-bind /bin /bin --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /etc /etc \
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /run --tmpfs /home/chia --dir /tmp/home \
  --ro-bind "$R" "$R" --tmpfs "$R/runs" --tmpfs "$R/benchmark" --tmpfs "$R/tests" --tmpfs "$R/docs" --tmpfs "$R/.git" "${shown[@]}" \
  --ro-bind "$SUITE/asta-tool" /opt/tools/bin/asta-tool --ro-bind "$SUITE/probe.sh" /opt/asta/probe.sh \
  --ro-bind "$COMMON/relay.py" /opt/wall/relay.py --ro-bind "$side/task" /task \
  --ro-bind "$side/model.sock" /run/wall/model.sock --ro-bind "$side/tools.sock" /run/wall/tools.sock \
  "${proof[@]}" \
  --bind "$trial/work" /work --bind "$trial/gpal" "$trial/gpal" \
  --chdir /work --clearenv \
  --setenv PATH /opt/tools/bin:/usr/bin:/bin --setenv HOME /tmp/home --setenv TMPDIR /tmp \
  --setenv LANG C.UTF-8 --setenv PYTHONDONTWRITEBYTECODE 1 \
  /usr/bin/python3 -I /opt/wall/relay.py inner 8081=/run/wall/model.sock 8082=/run/wall/tools.sock -- "${inside[@]}" \
  < /dev/null
