# The benchmark's harness as every command of the suite calls it; read with `.` after places.sh.
#
# Everything the harness writes stays under KEEP/env: the Hugging Face cache (where the datasets, with every gold
# answer and rubric, land), the caches of Inspect and the libraries, temporary files. The benchmark's checkout is only
# read: no bytecode is written into it, and the harness records the git commit of a task's folder with optional locks
# off, so git reads the checkout's index without writing into its .git. The Hugging Face token is never read here:
# huggingface_hub reads it from its file, and only to send it to Hugging Face.
E=$KEEP/env
mkdir -p "$E/hf" "$E/cache" "$E/data" "$E/config" "$E/state" "$E/tmp"
export HF_HOME=$E/hf HF_TOKEN_PATH=$HF_TOKEN_FILE HF_HUB_DISABLE_TELEMETRY=1 \
  XDG_CACHE_HOME=$E/cache XDG_DATA_HOME=$E/data XDG_CONFIG_HOME=$E/config XDG_STATE_HOME=$E/state \
  NLTK_DATA=$E/data/nltk TMPDIR=$E/tmp PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
# Every literature task builds the Asta search tools when it is loaded, and they refuse to be made without
# ASTA_TOOL_KEY (astabench/tools/asta_tools.py, make_asta_toolsource). The key is read from the owner's file at the
# moment of the call and given to the harness alone; no wall is given it (wall.sh clears the environment).
[ -z "${ASTA_TOOL_KEY:-}" ] && [ -r "$KEYS/tool_key" ] && { ASTA_TOOL_KEY=$(cat "$KEYS/tool_key"); export ASTA_TOOL_KEY; }

# What the harness needs before a task can be loaded as the benchmark defines it; one line each, nothing when all is there.
lacking() {
  [ -x "$HARNESS/bin/inspect" ] || echo "the harness's environment at $HARNESS: run $SUITE/env.sh first"
  [ -s "$HF_TOKEN_FILE" ] || echo "the Hugging Face token at $HF_TOKEN_FILE, of an account that has accepted the allenai/asta-bench licence"
  [ -n "${ASTA_TOOL_KEY:-}" ] || echo "ASTA_TOOL_KEY in the environment or in $KEYS/tool_key (https://allenai.org/asta/resources/mcp)"
}

# The one file of the benchmark that defines TASK with @task. Not its registry name: the benchmark's registry module
# imports every task's code, and paper_finder_utils.py makes an OpenAI client as it is imported (env.sh).
task_file() { grep -rlE --include='*.py' "^def $1\(" "$CHECKOUT/astabench/evals" | head -1; }

# The folder of this suite that holds what is particular to the benchmark FILE belongs to (its task_file names FILE
# under astabench/evals); nothing when no folder does, and then nothing particular is done.
benchmark_of() {
  local named
  for named in "$SUITE"/*/task_file; do
    [ "$CHECKOUT/astabench/evals/$(cat "$named")" = "$1" ] && { dirname "$named"; return; }
  done
}
