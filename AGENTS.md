# Development Guide

**Never give up on the right solution.**

**Naming:** The thing that does work is always an **Episode**. Do not write "worker",
"sub-agent" or "child agent" for it, in code, prompts, documentation or
conversation, and do not substitute another word to sound plainer.

**GPAL (general purpose agentic loop)** lives in `gpal/`. It is a standalone tool
for long benchmark tasks with no human in the loop. One fixed root Episode stays
for the whole task and builds its own child Episodes as it works; a child Episode
may itself be an orchestrator. For each Episode it builds, the root has the
designing Episode write that Episode's whole folder: its goal, its credit, the
messages to it and back, and its yield estimator and stop rule. Run it with
`python -m gpal --task-file F --out DIR`; run records stay untracked inside the
repository, and nothing is written outside it. The folder contract, the tools,
the checks and graders, and both Episodes are described in
`docs/openchia/episode_folder.md`.

**Organization of `gpal/`:**

- `gpal/episodic_workflow/root/` is the root Episode's folder. Its first
  `name_measures` choice sets up, from the task statement, its measures, each
  with its value without work and its target (the best the task could ask
  for), the subject and the conditions on what counts, what must be handed in,
  what is limited (uses, seconds) and the truths the task returns, each quoted
  and checked, fixed once made; only the subject and the conditions can move,
  and only to a reading of the task statement (below). It
  enters task scores through a statistical test, by one of three ways of
  learning (observed, calculated, simulated); it is shown what its yield
  estimator expects of each way and what a scarce use costs, and chooses for
  itself. Its credit is of three kinds, each scored on its own
  principle: sussing credit, for sussing out what the task provides; task
  credit, for the task scores its work establishes on a measure; and forecast
  credit, for a task score worked out ahead of the truth, by how accurate it is
  expected to be and, once a trial has returned the truth, by how accurate it was.
  Beside them, an Episode it built is worth at most what its design's tests say,
  a fifth of that (`design_alone`) on its design alone and the rest as its runs
  bring back the pieces asked of them as the found thing itself, each piece
  counted once by its name and nothing of it ever falling. It
  asks an Episode it had built for what would move its next choice: each piece
  comes back as the found thing itself or as one word (`outcome_words`), a task
  score comes with the command and the printed line that show it, and the root
  reads no go of a child for it. It is shown the pieces each built Episode
  knows by name (`knows_by_name`) and passes it those it chooses and anything
  else it has learned, under names of its own, which the Episode takes too;
  nothing it writes into a run request is dropped. A score the root works out itself counts only
  as far as its entry shows, by words a command of the run printed, that its
  evidence meets the subject and each condition and that what must be handed in
  holds it. Trouble showing the subject or a condition again and again is told
  to it as a hint that its evidence, or its reading of the task, may be wrong,
  with an outlet: once in a run it may have the statement read again
  (`read_requirements`) by a reader shown only the statement, which gives three
  different readings of what the task restricts in one reply (the same model
  asked the same question once more is no second look), and it chooses between
  them (`take_reading`), writing none of its own. Of its own past work it is
  shown no history cut to its latest goes but a list of what it has tried, each
  thing once with how many times and what came of it, a line for each kind of
  step with what its goes added, and what its commands printed for as long as
  that fits, the parts of a file it read among them. No choice ends the root. Its stop rule reads, for each measure, how
  far the measure is established toward its target: how far its best score has
  moved from the value without work, times how certain that score is and how
  far it is shown to meet what was asked. It reads that with the library's
  completion estimator, one for each measure, so the root is stopped when every
  measure stands at its target or has stopped moving for long enough that more
  is unlikely. Goes of one way of working say nothing of another, so short of
  its target a measure is read as stopped moving only when no way of working
  the root can choose (by hand, having an Episode built, running one) is still
  expected to add something: a way never tried stands at
  its starting value, so a root is not stopped short of its target with one
  untried. It is never stopped while a scarce use can still be made, and always
  once the task's time is used up. It is shown which measure is fulfilled and which is
  lacking and what it lacks (a better score, a more certain one, evidence shown
  to meet what was asked, the result shown handed in), and for each way of
  working, work by hand among them, the credit that way's own goes added and
  what one more is expected to add, each go counted for the real time it took:
  a way that earns nothing stops being worth choosing, and when its last goes added nothing while another open way is
  expected to add far more, the last lines it is shown say so plainly and name
  the ways still open; nothing is closed by code. Every way starts from the same starting value, which its own goes
  then move; a way never tried is shown at that value and said to be untried.
- `root/design_child/` is the designing Episode's folder, which writes or revises
  one Episode folder, one step a go: it reads, searches, writes or patches one
  file, looks up example Episodes like the one it is writing (the lookup brings
  the files of the most alike whole), checks the folder,
  replays the folder's stop rule under other settings over its recorded real
  runs, or makes a longer real run of it. It is shown a checklist of the
  folder's parts, one line for its files as a whole and one line each, each
  opening with a marker code works out (to write, how many things to address,
  not all tested, done), with one part open in full (its files and what the
  tests and graders say against them); every file of the folder written and
  every example Episode's file it has read or a lookup brought stand whole
  whichever part is open, those files first and what was asked and the
  checklist last, and an answer may name the part to show next. Every change is a version of the folder, kept in a
  tree beside it (`.versions/<name>/`); an answer may name the version to work
  from, which is how a change is taken back, and the folder on disk is left at
  the best-judged version: one that is ready first, then one whose real run did
  not fail, then one never run, then one whose real runs failed. A revision
  continues the tree of the folder it revises. What it keeps from go to go is a list of what it has tried, each
  thing once with how many times and what came of it, and what its latest reads
  and searches returned; never a history cut to its last goes. After every go that changed the folder, the tests that change
  triggers run by themselves (they are built ahead of time and need nothing
  made up), then the code checks, and the graders judge it; a failing test
  shows the lines of what it saw, and a search for a test's name is answered
  with what that test does. Code itself makes one real go of each new whole
  version, inside the go that saved it, and shows it as it happened; a real go,
  a try and the scripted goes are sent the message the root's code will send,
  with what the root's request says it will pass in (`pass_in`). Its credit is the
  scoring sheet's of its best-judged version, each version scored on its own
  evidence, on which what the folder does counts for more than what its
  files say: a static reading least, goes made with scripted parts more, a real
  run most. Writing a folder is a job with a finite target, so it is stopped by
  the library's estimator for completions, read in the mean time an action
  takes, not the one for an open search. A fixed
  fraction of its credit is kept for the criteria share: the tests of whether
  the folder's report serves what its parent asked. Its own report says the
  folder, whether code finds it ready to run, and the share of each level, all
  of the best-judged version; the checks and the sheets stay with it.
- `gpal/episodic_workflow/episode_support/` is GPAL's support: the reusable tools
  Episodes bind by name (the single command, the file tools that read, write,
  patch and search and hand back each Python edit tested, asking the model, the
  printed-number check, the statistical tests, the clock, the four words for how what was tried came out
  (`outcome_words`), the lookup of example Episodes like the one being designed,
  which hands back the text of the most alike one's own files
  (`example_lookup`, with a worked parent and child in `example_episodes/`), the
  ready stop rules a built Episode binds in its `yield_estimator.py`
  (`stop_rules`: `finite_target`, `bounded_quality` and `open_search`, each
  counting a go for the real time it took and refusing a credit above the most
  it was declared with), what the library says of itself and when that is
  worth showing (`library_entries`), the tree of versions of a folder
  (`version_tree`), the checks of an
  Episode folder, the graders that judge one, and the tests of a folder built
  ahead of time: a static reading, goes made with scripted parts, what each
  function reads against what it is handed, whether each choice an ask offers is
  shown written out as an answer its check admits (`answers_shown`), whether its
  credit stays within the most its stop rule declares, whether it takes in
  pieces its parent passes that it was not told of (`takes_in`), the reading of a real run, the pairs of scripted runs
  that test whether a report tells apart what its parent must choose between
  (`tells_apart`), the lines of what a failing test saw (`seen_lines`), and the
  table of which test a change to which file triggers and what each needs in
  place). Nothing only one Episode uses goes in it.
- `gpal/run.py`, `config.py`, `__main__.py`, `__init__.py` are the entry; it
  calls `episode_runtime.folder_runner.run_tree` on the root folder, or
  `continue_tree` when DIR already holds that task's record. A start it refuses
  leaves nothing behind.
- Nothing else lives in `gpal/`. The loop, folder loading and message checks
  live in `method_loop/`.

**An Episode** is a bounded attempt to settle one question when nobody knows in
advance how. It is found by its folder, and its children are folders. It owns its
parts and can be tuned alone; Episodes share only reusable library tools, bound
by name in its `episode.py`:

- Goal: what is being settled (`goal.py`).
- Task: how it works on the goal (`task.py`, `go(summary, tools, children)`).
  A go is one iteration the Episode itself governs: at most one model call that
  picks one step, which code carries out with a library tool; what is kept for
  the next go is what the Episode's own summary keeps.
- Credit: its own measure of how much is now established (`credit.py`).
- Yield estimator and stop: its own record of credit ends it (`yield_estimator.py`).
- Messages (`messages/`): what its parent needs settled, what it reports, and
  to itself only what its next choice needs.

**Nobody supervises an Episode.** Nobody holds a handle to it, watches
it, limits it or stops it; its credit and its yield estimator do. A child's whole
run is one go of its parent: a go that returns `"commission"` has the system run
each named child to its own stop and come back with what came of it. There is no
"while the child runs" for the parent, and `children` in a task is information
only, with no way to run, wait for, stop or reach a child. What an Episode can do
is what its own files bind from the library; what it knows is its goal and what
its parent's message tells it. That is all the control there is.

**Where an Episode acts.** Every Episode acts in the run's working folder, so none
needs an absolute path to it; a location in a message is relative to it. A new
run has no memory of an earlier run: it starts from its message and finds the
working folder as the work so far has left it. Goes, tool calls, commands and
runs are all counted from 1. A number counts as a row only where a command of a
library terminal tool (`run_command`) worked it out and printed it:
not on a line that stands whole in the command's own text (`echo "count: 2"`),
and not as a number of three or more digits that text holds written the same
way (a script that holds 0.142 and prints 0.142); what an Episode
expects from a step is written as a plain number and is not a row. A command ends
whatever it started, and a run that is continued answers a call that already came
back from the record and never makes it twice.

**Rules that always hold:**

- A child Episode reports once, at its end, and can never ask its parent
  anything. It is sent one message when commissioned and sends one report; the
  parent responds only by what it commissions next, and a new commission is a new
  run that has no memory of an earlier run: it starts from its message and finds
  the working folder as the work so far has left it.
- A report says what came of the whole run, not of each step. Each piece asked
  comes back as the found thing itself, with where it stands, or as one word:
  `nothing_there`, `not_looked` or `could_not_look`. That nothing was found is a
  result the parent steers by, however many goes it took; it is never told as a
  count of steps. What an Episode tried on the way stays in its own summary.
- The root does the spending itself. A step that uses up something finite or
  cannot be undone is never given to a child and a child is never told how to take
  it; a child works out what the best move is and reports the exact step, prepared,
  with what it expects, and the root decides when and carries it out.
- Every Episode is stopped only by its own yield estimator and stop rule, never
  by a model saying "done" and never by a counter; no Episode has a choice that
  says it is done. The estimator fits a formula whose parameters can be tuned.
  It reads credit, go by go (the root's reads how far each of its measures is
  established), and may read real time: each go's entry in the record it is
  handed holds the go's seconds, its children's runs included and no pause of
  a run that was cut off in them. A go on which
  nothing could happen (its request refused, its choice unusable) is no
  observation: the fit leaves it out, never counts it as a zero. Every other go
  is registered with the credit it added, so an Episode whose own work has
  stopped paying is shown that, and for how long. The estimator's numbers are
  its `SETTINGS`; a folder may hold `yield_estimator_settings.json` beside it,
  which replaces matching keys, so an Episode can be tuned and keep its name.
  The one exception to an Episode's own stop: a commission may give a run a
  time (`"seconds"`), after which the runner ends it between goes, records
  `"ended_by": "time_given"` and still asks it for its report. It is for the
  short real runs a designing Episode makes of the folder it is writing, and
  for nothing else.
- Behaviour is changed through credit, never by a gate or a rule that forces or
  forbids a choice. The credit pays for what code can check (a number a
  command of the run printed, a quote found in a folder), with no order of
  choices imposed; the same piece again adds nothing.
- Every statistical test has its own grader, which fills its own sheet, and so
  does every grader of an Episode folder; sheets are combined afterwards by a
  scoring sheet, in which an empty column erases nothing.
- A changed Episode design is a new Episode with a fresh record: a continued run
  does not resume a child run whose folder has changed, and refuses to continue
  when the root's folder has changed.
- The model is a swappable transport, never a design decision.
- No agent of anyone else's runs inside an Episode. GPAL uses no Hermes agent
  and no Hermes concept; a single tool of that code may be wrapped in GPAL's own
  library (`terminal_command`, `file_tools`) and is then called as one step of a
  go. A tool that makes many model-chosen steps inside one call hides those
  choices from the Episode's credit, yield estimator and messages, and is never
  added (`tests/gpal/test_no_outside_agent.py`).
- A benchmark's answers are kept from Episodes by an enforced sandbox around the
  whole run, never by instruction, and a run follows the rules of the benchmark
  it is run on.

## Contribution Rubric — What We Want / What We Don't

### What we want

- **Fix real bugs, well.** Reproduce the symptom on current `main`, point to the exact line
  where it manifests, and fix the whole bug class — sibling call paths included.
- **Extend, don't duplicate.** Check whether existing infrastructure covers the use case
  before adding a module/manager/hook.
- **Behavior contracts over snapshots.** Tests assert how two pieces of data relate, never
  freeze a current value (see Testing).
- **E2E validation, not just green unit mocks.** Anything touching security boundaries or
  file/network I/O must exercise the real path with real imports. Mocks hide integration bugs.

### What we don't want (rejected even when well-built)

- **Speculative infrastructure.** Hooks/callbacks/extension points with no concrete consumer.
  A hook with a real, stated use case is NOT speculative even if the consumer ships separately.
- **"Fixes" that destroy the feature they secure.** Read the original intent
  (`git log -p -S`) before restricting behavior; find a fix that preserves the feature.
- **Change-detector tests, dead code wired in without E2E proof.**

### Before you call it a bug — verify the premise

- **"Overreached / resurrected an approach we moved past."** Scope creep beyond the agreed
  base, or reviving a direction maintainers closed, is rejected even when it works. Offer the
  rest as a focused follow-up.

Throughline: **verify the claim AND the intent against the codebase before writing or merging
a fix.** A reproduction on current `main` plus a line-level account beats a plausible
rationale. When unsure about intent, asking is cheaper than shipping a fix that fights the
design.

## Development Environment

For tests, use the independent test environment in `CONTRIBUTING.md` (or Nix);
PM activation's `PYTHONPATH` does not survive the test runner's environment scrub.
`scripts/run_tests.sh` probes `.venv`, then `venv`, then `$HOME/.hermes/hermes-agent/venv`
(worktrees sharing the main checkout's venv).

## Project Structure

Counts shift constantly; the filesystem is canonical. Load-bearing entry points:

```
hermes-agent/
├── method_loop/          # generic Episode loop, nesting, identities, and routing
├── numeric_control_library/ # credit, rarefaction, continuation, and composition
├── scripts/              # run_tests.sh, release.py, ci/
└── tests/                # Pytest suite (~39k tests / ~3.7k files, Sep 2026)
```

## Code Shape Rules

- No "defense-in-depth" wrappers, `try/except: pass` around code that cannot fail, or flags
  nobody sets. Docstrings/comments keep the WHY, cut the WHAT.
- **Don't recreate god files.** A file passing ~2,000 lines or a function passing ~300 lines /
  cyclomatic complexity 30 is the signal to split along `<stem>_<topic>` FIRST, in its own
  commit.
- **No `if/elif` ladders ≥ 4 branches keyed on a name/kind** — use a dict/table → handler.
- **No re-export shims for internal moves** ("keep the old name importable"). Internal paths
  are not API.
- **Moving a symbol means fixing its docs in the same PR:** grep every `AGENTS.md` and the
  docs for the old `path.py` + symbol.
- **Machine facts and resource lookup go through `hermes_platform`.** A new bare `shutil.which`
  or a hand-written known-path table outside `hermes_platform/` fails
  `tests/test_managed_runtime_resolution.py` unless allowlisted with a reason; resolvers land in
  `hermes_platform/resolver/`. Lookup never installs, downloads, or starts anything.
- **Argparse alias dispatch:** `add_parser("list", aliases=["ls"])` sets `dest` to the literal
  the user typed (`"ls"`). Dispatch must accept both.
- **Don't wire in dead code without E2E validation.** Unshipped code was dead for a reason;
  E2E the real path with real imports first.

## Dependency Pinning Policy

All dependencies carry upper bounds (litellm compromise #2796/#2810; Mini Shai-Hulud worm,
May 2026). PyPI: `>=floor,<next_major` (`"httpx>=0.28.1,<1"`); pre-1.0: `<0.(minor+2)`
(`>=0.29,<0.32`). Git URLs: 40-char commit SHA. GitHub Actions: SHA + `# vN` comment. CI-only
Python requirements: `==exact`. A bare `>=X.Y.Z` is rejected by CI and reviewers.
After changing `pyproject.toml`, run `hermes pm lock`, re-source `./activate`, and commit
`pyproject.toml` with `uv.lock`. Reference: #2810 (bounds), #9801 (SHA pinning + audit CI).

PM owns Hermes Python dependency changes. Use `pm.sync_venv(['extra'], explicit=True)`
for declared runtime extras, `hermes pm install` for setup/sync, and `hermes pm repair`
for damaged dependencies. Do not mutate Hermes environments with raw pip or uv.
Use `pm.build_environment` for fresh build outputs and `pm.ensure_environment` for
isolated tool environments. Callers receive an interpreter or tool path, not uv.

## Commits, Merges, PRs

- **Squash merges from stale branches silently revert recent fixes.** Before squash-merging,
  bring the branch to `main` (`git fetch origin main && git reset --hard origin/main`, re-apply
  the PR's commits). Verify with `git diff HEAD~1..HEAD` after merging — unexpected deletions
  are a red flag.
- Tests per fix: 1–2 INVARIANT tests (behaviour contract, proven red on base), never
  change-detectors.

## Testing

**ALWAYS use `scripts/run_tests.sh`**, never bare `pytest`. It enforces CI parity: credential
vars unset, `TZ=UTC`, `LANG=C.UTF-8`, `HERMES_HOME` → temp dir, and per-file subprocess
isolation via `scripts/run_tests_parallel.py` (no xdist; workers scale with CPU count) so
module-level dicts/ContextVars cannot leak between files. Direct `pytest` on a big machine
with API keys set has caused repeated "works locally, fails in CI" incidents (and the reverse).

Prepare a test interpreter with the checkout's bootstrapped Python:

```bash
python -m pm.build_env --source . --out .venv --group dev --group test
```

This is a fresh build, not an in-place sync. If the disposable output exists,
stop its processes and intentionally remove it before regeneration. The runner
clears `PYTHONPATH`, so PM shell activation alone does not supply pytest. For a
fresh output outside the checkout, set `HERMES_PYTHON` to its interpreter.

```bash
scripts/run_tests.sh                                    # full suite
scripts/run_tests.sh tests/method_loop/                 # one directory
scripts/run_tests.sh tests/method_loop/test_foo.py -k test_x  # runner is file-granular; -k narrows
scripts/run_tests.sh -v --tb=long                       # pytest flags pass through
```

- **Flake policy:** a failing FILE is retried once in a fresh subprocess (`--file-retries`;
  `HERMES_TEST_FILE_RETRIES=0` disables); a worker killed by signal or the file timeout is never
  retried (relaunching a runaway doubles the damage). Pass-on-retry is green but printed under `⚠ FLAKY`
  with both outputs — a bug to fix, not noise. Timing tests must not assume a quiet runner:
  wall-clock bounds ≥ 2s, event-based sync, no `assert not _wait_until(...)` races.
- **Placement mirrors the source tree.** A test lives in `tests/<top-level source dir>/`.
  No issue numbers in filenames — cite the issue in the module docstring
  (`test_89315_x.py` → `test_x.py`, "Regression for #89315").

### Don't fake the host OS

Behaviour that genuinely differs per host is tested ON that host with `@pytest.mark.platforms("linux")`
/ `platforms("macos")` / `platforms("windows")`, never by patching `sys.platform`. Host-independent things stay
unmarked: pure functions that take the platform as data. The line: **if the test needs the
interpreter to believe it is on another OS to pass, it belongs on that OS.** A test that walks
several platforms in sequence is split — host-native arm on Linux, other arms as their own marked tests.

One marker per test, with any number of spec strings (any-of semantics) plus
optional arch filters. To gate on several OSes, pass several specs to ONE
marker — never stack several `platforms()` decorators on one test (the
conftest rejects that at collection):

```python
@pytest.mark.platforms("linux", "macos")  # ONE marker, two specs: runs on either
def test_posix_signal_path(): ...
```

Specs: `linux`, `macos`, `windows`, `posix`, `any`, and `not <spec>`.
`platforms` is the only host-gating marker in the tree.

**Use the marker, never a bare `skipif`.** `scripts/ci/list_os_marked_tests.py`
decides which files an OS lane imports by resolving the quoted specs inside
`platforms(...)` (`"posix"` reaches the macOS lane, `"not linux"` reaches
both others), and the lane then selects with `-m platforms` while the
conftest's per-test host skips do the actual gating. A test gated with
`@pytest.mark.skipif(sys.platform != "win32")` therefore runs on no host at
all, silently — it is never imported by the lane that would run it, and the
full-suite lanes skip it. A non-host condition (`os.geteuid() == 0`) stays a
separate `skipif` beside the marker. A misspelt spec is a collection error,
not a skip. Don't stack a module-level `pytestmark =
platforms(...)` on a file whose tests carry their own host marker — the
conftest hard-rejects tests carrying two `platforms()` markers (a test
skipped on every host, reported green everywhere).

### Don't write change-detector tests

A change-detector fails whenever data *expected to change* is updated — catalogs, version
numbers, enumeration counts, hardcoded lists. It adds no coverage and taxes every routine
update. Don't: `assert len(models) == 8`. Do: assert how two pieces of data relate. If it
reads like a snapshot, delete it; if it reads like a contract between two pieces of data,
keep it. Reviewers reject new change-detectors; authors convert them before re-review.

### Never read source code in tests

A test that reads a `.py` file's text tests the *shape of the source*, not
behavior — banned outright. It passes when the implementation is subtly broken (regex matches
a mis-wired call site) and fails on correct refactors; it blocks structural cleanup; it gives
false confidence. Do extract the logic into a pure/DI-testable function and call it.
If the logic lives inline in a god-file and extraction feels disruptive, that is the signal to
extract, not to regex around it.

## Routing Table

| Area | Read | Covers |
|---|---|---|
| Episode parent/child communication | `docs/openchia/episode_communication.md` | Parent-owned measurement/report contracts, synthesis, separate credit, and method-owned model-input delivery |
