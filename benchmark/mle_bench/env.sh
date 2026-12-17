#!/usr/bin/env bash
# Build the Python a command an Episode runs gets inside the wall: env.sh
#
# The benchmark's agent image (mle-bench/environment/Dockerfile) makes a conda environment "agent" with Python
# 3.11, installs environment/requirements.txt into it, then tensorflow[and-cuda]==2.17 and torch==2.2.0,
# torchaudio==2.2.0, torchtext==0.17.0, torchvision==0.17.0, and puts that environment's python first for the
# agent (agents/*/start.sh: conda activate agent). Here the same list is installed with uv into env/agent, read
# from the benchmark's own requirements file and never copied. What differs, because this machine has no GPU:
#  - tensorflow is the plain tensorflow==2.17.0 of the requirements; the "and-cuda" extra (the CUDA libraries) is
#    left out;
#  - torch, torchaudio, torchtext and torchvision are the CPU builds of the same versions, from PyTorch's CPU index.
# Everything uv fetches or builds stays under env/: the interpreter, its cache, its scratch.
set -euo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
uv=/home/chia/.local/bin/uv
export UV_CACHE_DIR=$KEEP/env/uv-cache UV_PYTHON_INSTALL_DIR=$KEEP/env/python XDG_CACHE_HOME=$KEEP/cache \
       TMPDIR=$KEEP/env/tmp UV_PYTHON_PREFERENCE=only-managed UV_NO_CONFIG=1
mkdir -p "$TMPDIR"
# The Dockerfile's PYTHON_VERSION, read from it.
version=$(sed -n 's/^ARG PYTHON_VERSION=//p' "$B/environment/Dockerfile")
# The torch versions are the Dockerfile's own line, read from it; each gets the CPU build of that version.
torch=$(grep -o 'pip install torch==[^&]*' "$B/environment/Dockerfile" | sed 's/^pip install //')
cpu=()
for pin in $torch; do
  case $pin in torchtext*) cpu+=("$pin") ;; *) cpu+=("$pin+cpu") ;; esac
done
"$uv" python install --no-bin "$version"
"$uv" venv --seed --python "$version" "$KEEP/env/agent"
"$uv" pip install --python "$KEEP/env/agent/bin/python" \
  --extra-index-url https://download.pytorch.org/whl/cpu --index-strategy unsafe-best-match \
  -r "$B/environment/requirements.txt" "${cpu[@]}"
# The grading server the benchmark gives an agent (environment/grading_server.py) runs in the image's "mleb"
# environment: mlebench and flask. The benchmark's own interpreter here has mlebench but not flask, and is not
# ours to change, so flask (unpinned in the Dockerfile) goes into a folder of its own, put on that interpreter's
# path only when the server runs (setup.sh).
"$uv" pip install --python "$B/.venv/bin/python" --target "$KEEP/env/grader" "flask>=3.1,<4"
rm -rf "$TMPDIR"
