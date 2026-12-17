# MLE-bench's side of an Aurora node, read with `.` by the suite's setup, grading and preparing, each a process of its
# own: the node as every suite has it (node_setup.sh), the places on the project filesystem, and:
#   mle_ready                 the benchmark's checkout with its interpreter, the Python of its agent image, and the
#                             image a run is put in, unpacked on the node once and shown to containers at the paths
#                             places.sh names, because they were built there and name those paths inside them
#   bench_python "MOUNTS" ARGV...   the benchmark's own code on its own interpreter, with no network
#   drawn COMPETITION DRAW    prints the folder that holds COMPETITION/prepared/{public,private} of that draw
#                             (../draw.py), made once on the node
. "$(dirname "${BASH_SOURCE[0]}")/../../common/aurora/node_setup.sh" || return 1
. "$(dirname "${BASH_SOURCE[0]}")/../places.sh"
GIVEN=$W/mle/given                  # each competition's public folder as ID.tar (prepare.sh), never its answers
ZIPS=$W/mle/zips                    # each competition's archive as Kaggle gives it (fetch.sh)
ENVS=$W/envs/mle-envs.tar.zst       # the checkout, its interpreter, and KEEP/env, as built on the workstation
PANDAS2=$W/envs/pandas-2.tgz
ROOM=$W/images/mle-room.tar

# Where a path places.sh names is on this node.
on_node() { printf '%s/mle-envs/%s' "$R" "${1#/home/chia/}"; }

mle_ready() {
  if [ ! -d "$R/mle-envs/repos" ]; then
    mkdir -p "$R/mle-envs" && zstd -dc -T16 "$ENVS" | tar xf - -C "$R/mle-envs" || return 1
    # pandas 2 for the benchmark's code: with the pandas 3 its environment was given, the grader of the two
    # text-normalization competitions fails on every submission (a missing value is no longer turned into text).
    mkdir -p "$R/mle-envs/pandas-2" && tar xzf "$PANDAS2" -C "$R/mle-envs/pandas-2" || return 1
    # The name the checkout's interpreter goes by is a link beside the folder that was shipped.
    for real in "$(on_node "$UVPY")"/cpython-3.12.*; do ln -sfn "$UVPY/$(basename "$real")" "$(on_node "$UVPY")/cpython-3.12-linux-x86_64-gnu"; done
  fi
  if ! podman image exists mle-room; then
    if [ -s "$ROOM" ]; then podman load -q -i "$ROOM" | tail -1
    else
      # The system packages of the benchmark's image (environment/Dockerfile), without conda: its Python environment is
      # the one mounted. On Ubuntu 22.04 where the benchmark has 20.04, because two packages of that environment were
      # installed for the newer C library.
      mkdir -p "$R/room" && cat > "$R/room/Dockerfile" <<'D'
FROM docker.io/library/ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y curl wget git vim nano unzip zip p7zip-full python3 python3-pip python3-venv python3-dev python-is-python3 build-essential tmux gettext ffmpeg libsm6 libxext6 libgl1 libgomp1 && rm -rf /var/lib/apt/lists/*
ENV DEBIAN_FRONTEND=
D
      podman build -q --network host --build-arg http_proxy=$P --build-arg https_proxy=$P -t mle-room "$R/room" > "$R/room.log" 2>&1 || { tail -5 "$R/room.log"; return 1; }
      podman save -q -o "$ROOM.part" mle-room && mv "$ROOM.part" "$ROOM"
    fi
  fi
  podman image exists mle-room
}

bench_python() {
  local shown=$1; shift
  podman run --rm --network none -v "$(on_node "$B"):$B:ro" -v "$(on_node "$UVPY"):$UVPY:ro" $shown \
    -v "$R/mle-envs/pandas-2:/opt/pandas-2:ro" -e PYTHONPATH=/opt/pandas-2 -e HOME=/tmp -e XDG_CACHE_HOME=/tmp/cache -e PYTHONDONTWRITEBYTECODE=1 -w /tmp mle-room "$B/.venv/bin/python" "$@"
}

# The draw reads the public folder, and its answers are rows of that folder's training set; the benchmark's own test
# answers are never on a node. What the draw said is kept beside it, and only its last line is shown.
drawn() {
  local id=$1 n=$2 at=$R/mle/drawn/$1-$2
  if ! [ -s "$at/$id/prepared/public/description.md" ]; then
    rm -rf "$at" "$at.given" && mkdir -p "$at" "$at.given" && tar xf "$GIVEN/$id.tar" -C "$at.given" || { echo "$id: the data could not be unpacked" >&2; return 1; }
    # Under one mount, so the files a draw only copies are hard links to the given ones.
    bench_python "-v $R/mle/drawn:$R/mle/drawn -v $SUITE:/suite:ro" /suite/draw.py "$id" "$n" "$at.given" "$at" > "$at.out" 2>&1
    rm -rf "$at.given"
    tail -1 "$at.out" | cut -c1-200 >&2
    [ -s "$at/$id/prepared/public/description.md" ] && grep -q "is valid and scores" "$at.out" || { echo "$id: draw $n could not be made; see $at.out" >&2; return 1; }
  fi
  echo "$at"
}
