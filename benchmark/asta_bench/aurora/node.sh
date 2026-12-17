# AstaBench's side of an Aurora node, read with `.` by the suite's setup.sh and grade.sh there, each a process of its
# own: the node as every suite has it (node_setup.sh: W, R, T, P, REPO, COMMON, INSIDE, say, podman), the suite's
# places as they are on the node (../places.sh, given the ASTA_* variables), and:
#   engine_ready     the tools and a container engine the harness reaches as Docker (Podman's service)
#   checkout_ready   the benchmark's checkout, at the commit the workstation runs
#   images_ready     the benchmark's image (built from its unchanged Dockerfile) and the image a run is put in
#   harness_ready    the harness's environment: the benchmark's locked packages on Python 3.11
# What takes long to make is kept in the project folder and made only when it is not there.
. "$(dirname "${BASH_SOURCE[0]}")/../../common/aurora/node_setup.sh" || return 1
ASTA_COMMIT=36c9bc14a83b95851a4f5c4baaccdde6d1c0cafb
export ASTA_CHECKOUT=$W/asta-bench ASTA_HARNESS=$R/harness-venv ASTA_KEEP=$R/asta ASTA_KEYS=$W/keys ASTA_JUDGE_LIB=$R/judge-lib
. "$(dirname "${BASH_SOURCE[0]}")/../places.sh"
SANDBOX_IMAGE=$W/images/astabench-sandbox-${ASTA_COMMIT:0:8}.tar
RUNNER_IMAGE=$W/images/gpal-runner.tar
HARNESS_KEPT=$W/envs/harness-venv-${ASTA_COMMIT:0:8}.tgz
# The lock the harness on the workstation was installed from: the benchmark's repository holds none.
HARNESS_LOCK=$W/ship/uv.lock

engine_ready() {
  get() { [ -s "$2" ] && return 0; curl -fsSL --max-time 300 -o "$2.part" "$1" && mv "$2.part" "$2" && echo "fetched $(basename "$2")" || echo "COULD NOT FETCH $1"; }
  mkdir -p "$T/bin" "$T/docker-config/cli-plugins"
  get https://github.com/openSUSE/catatonit/releases/download/v0.2.0/catatonit.x86_64 "$T/bin/catatonit"
  get https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64 "$T/docker-config/cli-plugins/docker-compose"
  if [ ! -s "$T/bin/docker" ]; then
    get https://download.docker.com/linux/static/stable/x86_64/docker-27.3.1.tgz "$T/docker.tgz"
    tar -xzf "$T/docker.tgz" -C "$T" docker/docker && mv "$T/docker/docker" "$T/bin/docker" && rm -rf "$T/docker" "$T/docker.tgz"
  fi
  if [ ! -s "$T/bin/uv" ]; then
    get https://github.com/astral-sh/uv/releases/latest/download/uv-x86_64-unknown-linux-gnu.tar.gz "$T/uv.tgz"
    tar -xzf "$T/uv.tgz" -C "$T" && mv "$T"/uv-x86_64-unknown-linux-gnu/uv "$T/bin/uv" && rm -rf "$T"/uv-x86_64-unknown-linux-gnu "$T/uv.tgz"
  fi
  chmod 755 "$T"/bin/* "$T/docker-config/cli-plugins/docker-compose"
  # The engine's own files are on the node: its storage cannot be on the project filesystem.
  cp -n "$T"/bin/* "$R/tools-bin/" && mkdir -p "$R/docker-config" && cp -rn "$T/docker-config/." "$R/docker-config/"
  export DOCKER_CONFIG=$R/docker-config
  if [ ! -S "$XDG_RUNTIME_DIR/podman.sock" ]; then
    podman system service --time=0 "unix://$XDG_RUNTIME_DIR/podman.sock" > "$R/podman-service.log" 2>&1 &
    for _ in $(seq 50); do [ -S "$XDG_RUNTIME_DIR/podman.sock" ] && break; sleep 0.2; done
  fi
  export DOCKER_HOST=unix://$XDG_RUNTIME_DIR/podman.sock DOCKER_BUILDKIT=0 COMPOSE_DOCKER_CLI_BUILD=0
  docker version --format 'docker client {{.Client.Version}} | engine {{.Server.Version}}' 2>&1 | tail -1; uv --version
}

checkout_ready() {
  if [ ! -d "$CHECKOUT/.git" ]; then
    git clone -q https://github.com/allenai/asta-bench.git "$CHECKOUT" && git -C "$CHECKOUT" checkout -q $ASTA_COMMIT \
      && git -C "$CHECKOUT" submodule update -q --init --depth 1
  fi
  [ "$(git -C "$CHECKOUT" rev-parse HEAD)" = "$ASTA_COMMIT" ] || { echo "the benchmark's checkout is not at $ASTA_COMMIT"; return 1; }
}

images_ready() {
  if ! podman image exists "astabench-sandbox:${ASTA_COMMIT:0:8}"; then
    if [ -s "$SANDBOX_IMAGE" ]; then
      podman load -q -i "$SANDBOX_IMAGE" | tail -1
    else
      rm -rf "$R/build" && mkdir -p "$R/build" "$W/images" && cp -r "$CHECKOUT/astabench/util/sandbox/." "$R/build/"
      podman build -q --build-arg http_proxy=$P --build-arg https_proxy=$P -t "astabench-sandbox:${ASTA_COMMIT:0:8}" "$R/build" > "$R/build.log" 2>&1 \
        || { tail -4 "$R/build.log"; return 1; }
      podman save -q -o "$SANDBOX_IMAGE.part" "astabench-sandbox:${ASTA_COMMIT:0:8}" && mv "$SANDBOX_IMAGE.part" "$SANDBOX_IMAGE"
    fi
  fi
  if ! podman image exists gpal-runner; then
    if [ -s "$RUNNER_IMAGE" ]; then
      podman load -q -i "$RUNNER_IMAGE" | tail -1
    else
      podman pull -q docker.io/library/python:3.14-slim-bookworm > /dev/null && podman tag docker.io/library/python:3.14-slim-bookworm gpal-runner \
        && podman save -q -o "$RUNNER_IMAGE.part" gpal-runner && mv "$RUNNER_IMAGE.part" "$RUNNER_IMAGE"
    fi
  fi
}

harness_ready() {
  [ -x "$HARNESS/bin/inspect" ] && return 0
  # Made on the node's own disk and kept in the project folder as one archive: thousands of small files written
  # straight to the project filesystem did not finish in 45 minutes (job 9218086).
  export UV_CACHE_DIR=$R/uv-cache UV_PYTHON_INSTALL_DIR=$R/uv-python UV_NO_CONFIG=1
  if [ -s "$HARNESS_KEPT" ]; then
    tar -xzf "$HARNESS_KEPT" -C "$R"
  else
    cp "$HARNESS_LOCK" "$CHECKOUT/uv.lock"
    UV_PROJECT_ENVIRONMENT=$HARNESS uv sync --frozen --no-install-project --project "$CHECKOUT" --python 3.11 > "$R/uv.log" 2>&1 \
      || { grep -E "^error" "$R/uv.log" | tail -3; return 1; }
    local site version
    site=$("$HARNESS/bin/python" -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')
    version=$("$HARNESS/bin/python" -c 'import sys, tomllib; print(tomllib.load(open(sys.argv[1], "rb"))["project"]["version"])' "$CHECKOUT/pyproject.toml")
    printf '%s\n%s\n' "$CHECKOUT" "$CHECKOUT/inspect_evals/src" > "$site/astabench-checkout.pth"
    mkdir -p "$site/astabench-$version.dist-info" && printf 'Metadata-Version: 2.1\nName: astabench\nVersion: %s\n' "$version" > "$site/astabench-$version.dist-info/METADATA"
    mkdir -p "$W/envs" && tar -czf "$HARNESS_KEPT.part" -C "$R" "$(basename "$HARNESS")" $([ -d "$R/uv-python" ] && echo uv-python) && mv "$HARNESS_KEPT.part" "$HARNESS_KEPT"
  fi
  # A judge's package the lock does not have, put where a benchmark's keys.sh looks for it (e2e_discovery).
  if [ -s "$W/envs/anthropic-0.88.0.tgz" ] && [ ! -d "$JUDGE_LIB/anthropic-0.88.0" ]; then
    mkdir -p "$JUDGE_LIB/anthropic-0.88.0" && tar -xzf "$W/envs/anthropic-0.88.0.tgz" -C "$JUDGE_LIB/anthropic-0.88.0"
  fi
  [ -x "$HARNESS/bin/inspect" ]
}
