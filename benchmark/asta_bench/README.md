# AstaBench

Setup loads a task in the benchmark's own harness and runs one command in each sample's room; grading is its own
step, after the harness has ended. The launch is the one command `python -m episode_runtime`, handed to setup after
`--`. Where the harness's environment, the datasets, the trials and the logs are is said once, in `places.sh` (under
`runs/bench/asta`, never in git). A benchmark's folder holds what is particular to it: `task_file` (which file of the
benchmark it is), `keys.sh` (its judge's key, and what loading it needs), `fix.py` (a fix of its tool code, made on our
side), `graded_in_the_run` (its scorer reads the sample's container, so the harness scores it in the run, and why),
`data_names` (the names of its data's files, which the proof looks for inside the wall).

## On this machine

Once, the harness's environment: `benchmark/asta_bench/env.sh`.

Setup and launch, in one line (`TASK/SAMPLE` for one sample, `TASK` for every sample; `{trial}` is a sample's own
folder), then grading:

    R=/home/chia/repos/OpenChia; S=$R/benchmark/asta_bench; E=$R/gpal/episodic_workflow/root; T=$R/runs/bench/asta/official/<a new name>
    $S/setup.sh litqa2_validation/<sample id> $T --model inkling-2-small --show $E -- /usr/bin/env -C $R $R/.venv/bin/python -B -m episode_runtime --episodes $E --problem /task/instruction.md --work /work --out {trial}/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high
    $S/grade.sh $T

Every sample of a task is the same line with the task alone (`litqa2_validation`), with `--at-once N` and `--gap S`
for how many run together and how far apart they start. The same setup line again takes up a run that was cut off.
`grade.sh` writes `$T/grade`: the scored log, `score.json`, and for a whole task the submission's files. Answers
given as files, one a sample named by its id, are graded with `$S/setup.sh sqa_dev $T --answers DIR` and then
`$S/grade.sh $T`. While a run goes, `BENCH_ROUND=$T/round.txt $R/.venv/bin/python -B $R/benchmark/common/watch.py line`
shows each sample; `prove.sh [TASK[/SAMPLE]]` proves the wall.

## On Aurora

For the tasks that give their agent a container. The repository arrives as one tarball in the project's `code/`
folder (see `../mle_bench/README.md`). A job reads `benchmark/common/aurora/node_setup.sh` out of it, which unpacks it
once (`REPO`), then calls the suite's two steps:

    S=$REPO/benchmark/asta_bench/aurora; OUT=$W/results/LABEL
    SAMPLES=<id> bash $S/setup.sh inspect_eval_wrappers/ds1000.py@ds1000_validation $OUT -- env -C $INSIDE $INSIDE/.venv/bin/python -B -m episode_runtime --episodes $INSIDE/gpal/episodic_workflow/root --problem {trial}/wall/task/instruction.md --work {work} --out {trial}/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high
    bash $S/grade.sh $OUT

One test job: `qsub ... -v TASK=...,SAMPLES=...,LABEL=...,CODE=openchia-NAME.tgz,FOLDER=gpal/episodic_workflow/root try.pbs`.
Grading again on this machine, once `OUT` is fetched: `$R/benchmark/asta_bench/grade.sh OUT`.
