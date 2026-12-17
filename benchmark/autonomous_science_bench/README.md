# Autonomous Science Bench

Setup (`setup.sh`) and grading (`grade.sh`) are two steps; the launch command is handed to setup after `--`.
TASK is one of the task folders here (each holds its `task_path` in the benchmark's checkout). Where the checkout,
its Python and the trials are is said once, in `places.sh`.

```bash
R=/home/chia/repos/OpenChia; A=$R/benchmark/autonomous_science_bench; E=$R/gpal/episodic_workflow/root
TASK=propylene_active_learning; T=$R/runs/bench/trials/propylene-active-learning-inkling-2-small-high-N

# setup, with the launch command after --
$A/setup.sh $TASK $T --show $E -- env -C $R $R/.venv/bin/python -B -m episode_runtime --episodes $E --problem /task/instruction.md --work /app --out $T/gpal --model-url http://127.0.0.1:8081/v1 --model inkling-2-small --effort high

# grading, once the run has ended
$A/grade.sh $TASK $T
```

- To let the run outlive the terminal, put `setsid nohup` before the setup line and `> $T.out 2>&1 < /dev/null &`
  after it. To end it: `systemctl --user stop asb-wall-NAME.scope`, where NAME is the trial folder's name.
- The same setup line again takes up a run that was cut off. The run gets what is left of the task's time.
- The grade goes to `$T/grade/grade.json`, in the form the benchmark's `tools/run_local.py` prints it.
- To prove the room: `$A/prove.sh [TASK]`. Every line must say ok.
- To see where each trial stands: `$R/.venv/bin/python -B $A/status.py`.
- On Aurora: `qsub -q capacity -l select=1 -l walltime=09:00:00 -N asb-NAME -o OUT -v LABEL=NAME,CODE=TARBALL,TASK=$TASK,CLUSTER=tara $A/aurora/science.pbs`
  runs `aurora/setup.sh` with the same launch command, then `grade.sh` in a container that has no network.
