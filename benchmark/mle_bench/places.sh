# Where MLE-bench's things are, said once; read with `.` by every script of the suite, here and on Aurora.
# The code is here, in benchmark/mle_bench/; a competition's folder beside it holds what is particular to that one.
# What is made or read and never in git stays under KEEP: data/ (prepare.py's), env/ (env.sh's), cache/, trials/,
# proof/, prepare_logs/. The paths are this machine's; on Aurora the containers show the same things at the same paths,
# because the environments under KEEP were built here and name these paths inside them.
SUITE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
COMMON=$(cd "$SUITE/../common" && pwd)                 # gateway.py, relay.py, shown.sh: every suite's
KEEP=/home/chia/repos/OpenChia/runs/bench/mle
B=/home/chia/repos/mle-bench                           # the benchmark's checkout, only read
UVPY=/home/chia/.local/share/uv/python                 # where the checkout's .venv finds its interpreter
