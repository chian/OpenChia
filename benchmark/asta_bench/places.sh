# Where AstaBench's things are on this machine, said once; read with `.` by every script of the suite.
# The code is here, in benchmark/asta_bench/. What it makes or reads and what is never in git (the harness's
# environment, the trials, the logs, the datasets the harness downloads, the proofs) stays under runs/bench/asta.
# Another machine (Aurora) sets the ASTA_* variables before reading this, and nothing else changes.
SUITE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
R=$(cd "$SUITE/../.." && pwd)                                 # the repository
COMMON=$R/benchmark/common                                    # gateway.py, relay.py, shown.sh: every suite's
KEEP=${ASTA_KEEP:-$R/runs/bench/asta}                         # env/, trials/, official/, proof/, ids/
CHECKOUT=${ASTA_CHECKOUT:-/home/chia/repos/asta-bench}        # the benchmark's checkout, only read
HARNESS=${ASTA_HARNESS:-$KEEP/env/venv}                       # the harness's environment (env.sh builds it)
KEYS=${ASTA_KEYS:-/home/chia/.config/asta-bench}              # the owner's key files, outside the repository
HF_TOKEN_FILE=${ASTA_HF_TOKEN_FILE:-/home/chia/.cache/huggingface/token}
JUDGE_LIB=${ASTA_JUDGE_LIB:-$R/runs/hpc/judge-lib}            # packages a judge needs that the harness's lock lacks
# The model service the wall's gateway forwards to, and the command that prints its token (run outside the wall).
MODEL_UPSTREAM=${ASTA_MODEL_UPSTREAM:-https://inference-api.alcf.anl.gov/resource_server/minerva/api/v1}
MODEL_TOKEN_COMMAND=${ASTA_MODEL_TOKEN_COMMAND:-'["/home/chia/alcf-tokens-env/bin/alcf-tokens","get-token","inference"]'}
