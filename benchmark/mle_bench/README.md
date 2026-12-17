# MLE-bench

Setup makes the room and starts the one command in it; grading is its own step, after the run has ended. Where the
data, environments, caches and trials are is said once, in `places.sh` (under `runs/bench/mle`, never in git). A
competition's folder holds what is particular to it: `layout.py`, how its training set is laid out for a draw
(`draw.py`).

## On this machine

Once per competition, then once for the run's Python:

    benchmark/mle_bench/prepare_rest.sh spooky-author-identification
    benchmark/mle_bench/env.sh

Setup and launch, in one line (the room runs the command after `--`), then grading:

    R=/home/chia/repos/OpenChia; E=$R/gpal/episodic_workflow/root; C=spooky-author-identification; T=$R/runs/bench/mle/trials/$C-1
    $R/benchmark/mle_bench/setup.sh $C $T --show $E -- env -C $R $R/.venv/bin/python -B -m episode_runtime --episodes $E --problem /task/instruction.md --work /home --out $T/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high
    $R/benchmark/mle_bench/grade.sh $C $T

The same setup line again takes up a run that was cut off. `prove.sh [COMPETITION]` proves the room.

## On Aurora

The repository arrives as one tarball, made here and put in the project's `code/` folder:

    tar -czf /tmp/openchia-NAME.tgz --exclude=./runs --exclude=./tests --exclude=./docs --exclude=./.git --exclude=./.claude --exclude=./.hermes --exclude=./.venv_old --exclude=./venv --exclude=./cache --exclude='./.env*' --exclude=./.pytest-cache --exclude=./.pytest_cache --exclude=./.ruff_cache --exclude=__pycache__ -C /home/chia/repos/OpenChia .

On a node, a job reads `benchmark/common/aurora/node_setup.sh` out of the tarball, which unpacks it once (`REPO`), and
then calls the suite's two steps (`try.pbs`, `memory.pbs`, `../common/aurora/node_work.sh` do this):

    S=$REPO/benchmark/mle_bench/aurora; C=spooky-author-identification; N=2; T=$W/results/LABEL/$C-$N
    bash $S/setup.sh $C $N $T DEADLINE -- env -C $INSIDE $INSIDE/.venv/bin/python -B -m episode_runtime --episodes $INSIDE/gpal/episodic_workflow/root --problem /task/instruction.md --work /home --out $T/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high
    bash $S/grade.sh $C $N $T      # once setup.sh has said 0; 3 means to be continued in a later job

One test job, from this machine:

    benchmark/common/aurora/aurora.sh "qsub -q debug -l select=1 -l walltime=00:30:00 -N mle-try -o $W/results/LABEL.out -v LABEL=LABEL,CODE=openchia-NAME.tgz,FOLDER=gpal/episodic_workflow/root,CLUSTER=tara,IDS=spooky-author-identification.2,TOTAL_SECONDS=600,FIRST=240 -" < benchmark/mle_bench/aurora/try.pbs

Preparing a competition there: `fetch.sh` (archives, from the links `links.py` prints here), then `prepare.pbs`.
