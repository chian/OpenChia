#!/usr/bin/env bash
# Build the harness's environment: env.sh   (once; setup.sh and grade.sh use it, at HARNESS in places.sh)
#
# The benchmark's checkout has a .venv, but on Python 3.14, where its pinned datasets 3.2 and dill 0.3.8 cannot
# pickle (Pickler._batch_setitems), so no Hugging Face dataset loads in it. The benchmark's own image runs Python
# 3.11 (docker/Dockerfile: FROM python:3.11.3). So the same locked packages (the checkout's uv.lock, unchanged) are
# installed here on 3.11. The checkout is only read: the benchmark's package is not built or installed into it, but
# found where it is, as an editable install finds it. Its Inspect entry point (astabench.evals._registry) is not
# declared: that module imports paper_finder_utils.py, which makes an OpenAI client when imported and so fails with
# no OPENAI_API_KEY. harness.sh names each task by its own file instead, which imports only that task's code.
set -euo pipefail
. "$(dirname "${BASH_SOURCE[0]}")/places.sh"
B=$CHECKOUT
E=$(dirname "$HARNESS")
mkdir -p "$E/tmp"
UV_PROJECT_ENVIRONMENT=$HARNESS UV_CACHE_DIR=$E/uv-cache UV_PYTHON_DOWNLOADS=never UV_NO_CONFIG=1 TMPDIR=$E/tmp \
  /home/chia/.local/bin/uv sync --frozen --no-install-project --project "$B" --python 3.11
site=$("$HARNESS/bin/python" -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')
version=$("$HARNESS/bin/python" -c 'import sys, tomllib; print(tomllib.load(open(sys.argv[1], "rb"))["project"]["version"])' "$B/pyproject.toml")
# The folders pyproject.toml's [tool.setuptools.packages.find] takes the packages from.
printf '%s\n%s\n' "$B" "$B/inspect_evals/src" > "$site/astabench-checkout.pth"
info=$site/astabench-$version.dist-info
mkdir -p "$info"
printf 'Metadata-Version: 2.1\nName: astabench\nVersion: %s\n' "$version" > "$info/METADATA"
echo "env.sh: $HARNESS is ready (Python $("$HARNESS/bin/python" -c 'import platform; print(platform.python_version())'), astabench $version from $B)"
