# Where this suite's outside things are, said once and read by everything of the suite (status.py reads these lines
# as NAME=VALUE, so each is a plain path). On Aurora the containers show the same things at the same paths.
# This repository, where the run's own code is read from (on Aurora, where the containers show the unpacked tarball).
REPO=/home/chia/repos/OpenChia
# The benchmark's checkout, whose tools/run_local.py, task folders and .venv are used where they are.
B=/home/chia/repos/as-bench
# Where the checkout's .venv finds its interpreter.
UVPY=/home/chia/.local/share/uv/python
# Where this suite's trials (trials/) and its proof (proof/) are kept: never in git, never shown to a run.
RUNS=/home/chia/repos/OpenChia/runs/bench
