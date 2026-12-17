# Development Guide

**Never give up on the right solution.**

**Naming:** The thing that does work is always an **Episode**. Do not write "worker",
"sub-agent" or "child agent" for it, in code, prompts, documentation or
conversation, and do not substitute another word to sound plainer.

**GPAL (general purpose agentic loop)** lives in `gpal/`. It is a standalone tool
for long benchmark tasks with no human in the loop. Run it with
`python -m episode_runtime --episodes gpal/episodic_workflow/root --problem F --work DIR --out DIR --model-url URL --model NAME`,
the command that launches any Episode folder; run records stay untracked inside the
repository, and nothing is written outside it. What its Episodes do when they run
is not described here: the folder contract, the tools, the checks and graders, and
both Episodes are described in `docs/openchia/episode_folder.md`.

**Organization of `gpal/`:**

- `gpal/episodic_workflow/root/` is the root Episode's folder.
- `root/design_child/` is the designing Episode's folder, which writes or revises
  one Episode folder.
- `gpal/episodic_workflow/episode_support/` is GPAL's support, private to GPAL and
  not part of the lookup: GPAL's own copies of the reusable tools its Episodes
  bind by name (the single command, the file tools that read, write,
  patch and search and hand back each Python edit tested, asking the model, the
  printed-number check, the statistical tests, the stand-in judge of a handed-in
  file (`judging`), the clock, the four words for how what was tried came out
  (`outcome_words`), the lookup of the library's example Episodes like the one
  being designed (`example_lookup`, which reads `function_library/episodes/`), the
  lookup of the library's lessons (`lesson_lookup`, which reads each type's
  `lessons/` folder), the search of the library for what bears on a need
  (`library_search`: a map of its folders, a ranking of the lessons that hold the
  need's words by how rare each word is and how directly the example Episodes use
  the thing, then a reading of the leading ones by the model, which says which fit
  and sums them up; it imports no library file), the
  ready stop rules a built Episode binds in its `yield_estimator.py`
  (`stop_rules`: `finite_target`, `bounded_quality` and `open_search`, fitting the
  `completion` and `accumulation` formulas), what the
  library says of itself and when that is worth showing (`library_entries`), the
  tree of versions of a folder (`version_tree`), the checks of an Episode folder,
  the graders that judge one, and the tests of a folder built ahead of time
  (among them `answers_shown`, `takes_in`, `tells_apart`, `failures_reported`, `results_kept`,
  `failures_said`, `seen_lines`, and the
  table of which test a change to which file triggers and what each needs in
  place). Nothing only one Episode uses goes in it.
- `gpal/run.py`, `config.py`, `__main__.py`, `__init__.py` are the entry; it
  calls `episode_runtime.folder_runner.run_tree` on the root folder, or
  `continue_tree` when DIR already holds that task's record. `gpal/run.py` is
  also the only GPAL module the `openchia` interface imports (the design entry
  `design_folder` and the test-and-attach call `version_tested` among it); the
  interface never imports `episode_support/`.
- Nothing else lives in `gpal/`. The central code is two packages at the
  repository root, organized as in `gene_annotation_episode`: `method_loop/` is
  the loop itself (the Episode loop, its forms, the Episode type), and
  `episode_runtime/` is the runner, apart from it: the folder runner GPAL and the
  hand designs run on (folder loading, message checks, `folder_runner.py`, the
  tree of versions of a folder) and the runner of Episodes declared as classes
  (`runner.py` with its journal, store and services). `python -m episode_runtime`
  is the one way a tree of Episodes is launched. `yield_control/` holds the
  yield controllers the Episode type binds.

**The library** is `function_library/` at the repository root, where both
OpenChia and GPAL reach it: every shared function and example Episode GPAL has
built, kept by type, for lookup reference and inspiration (`episodes/`,
`yield_estimators/`, `credit_assignors/`, `commands/`, `file_tools/`,
`model_asking/`, `printed_numbers/`, `statistical_tests/`, `judging/`,
`outcome_words/`, `clock/`, `reports/`, `web_reading/`), and the
working code of the gene annotation system, copied as it is (only import lines and
what names a place differ from the originals, which `brought_from.json` records):
its Episodes under `episodes/gene_annotation/` and its support library by its own
groups (`grading/`, `forms/`, `readers/`, `records/`, `tools/`, `jobs/`,
`acquisition/`, `calculations/`, `configuration/`, `findings/`, `instructions/`,
`literature/`, `model_exchange/`) and the older modules they still import
(`gene_annotation_episode/`). That system's method loop and runner are not in the
library: the copied files import them as the originals do. Central code (the method
loop, the runner, the tree of versions of a folder, `episode_runtime/version_tree.py`)
is never a library entry. Those copies run on that system and are examples to
read; the folders GPAL built are ready to copy and bind. The designing Episode reads
it through the lookup; a built Episode gets its own copy of what it takes from it
(a shared function into that Episode's support, an Episode file into its place in
the folder). A library file is a standalone copy: it imports nothing from
`gpal/`, and a helper it needs is in the library too.

**Lessons** are a fixed part of the library's folders: what a designer is taught
about a thing of the library is kept in the library beside it, never in GPAL's
words. A function or class `<name>` of `function_library/<type>/<module>.py` has
its lessons in `function_library/<type>/lessons/<module>/<name>/<topic>.py`, and
an example Episode in `function_library/episodes/lessons/<its folder>/<topic>.py`
(beside the Episode folders, since an Episode folder holds only its parts). A
lesson file holds one literal, `LESSON = {...}` (`topic`, `use_when`, `files`,
`says`, and optionally `shows` with `runs`, `when`, `with`, `seen_in`, `leads_to`); a lesson maps
together every library file that is part of it (`seen_in`, each with what to look at
there), the sets of different lessons may overlap, and a lesson says which lessons
it leads to next (`leads_to`); the format is in
`lesson_lookup`'s docstring. A lesson is written for each thing worth teaching, not
for each function: similar files share one lesson that maps them all, and what
differs between them is taught as a variation. Every file that is not a tool
(`tools/` and the older modules in `gene_annotation_episode/`) and every registered
example Episode is taught, by a lesson that lives with it or one that maps it
(`tests/function_library/test_lessons.py`), so adding one to the library means
adding or extending its lesson with it. GPAL names no library entry
in its fixed words and reads nothing of the library at load.

**An Episode** is found by its folder, and its children are folders. It owns its
parts and can be tuned alone; Episodes share only reusable library tools, bound
by name in its `episode.py`:

- Goal (`goal.py`).
- Task (`task.py`, `go(summary, tools, children)`).
- Credit (`credit.py`).
- Yield estimator and stop (`yield_estimator.py`).
- Messages (`messages/`).

**Rules for code that touches Episodes:**

- Every Episode is stopped only by its own yield estimator and stop rule, never
  by a model saying "done" and never by a counter; no Episode has a choice that
  says it is done. The estimator fits a formula whose parameters can be tuned.
- Behaviour is changed through credit, never by a gate or a rule that forces or
  forbids a choice.
- Every statistical test has its own grader, which fills its own sheet, and so
  does every grader of an Episode folder; sheets are combined afterwards by a
  scoring sheet, in which an empty column erases nothing.
- The model is a swappable transport, never a design decision.
- A tool and an Episode differ by iteration that is ours to control, and by
  nothing else. A tool is anything that takes an input and gives back an output,
  however complicated it is inside: a whole workflow of many steps and many
  model calls is a tool. An Episode is work whose iteration is controlled: goes
  chosen in the light of earlier goes, credit, and its own stop rule. Whether a
  thing is a tool or an Episode is decided by whether there is value in
  iterating on it, never by whether a model is inside. A tool is called as one
  step of a go; it gets a child Episode of its own only when its results need
  iterating on and summing up before the parent can use them.
- Episodes pass three messages and no others: one down from a parent to a child
  when the child starts, one from go to go inside an Episode, and one report up
  when the child ends. A child never asks its parent anything, and Episodes
  never converse.
- GPAL uses no Hermes agent and no Hermes concept; a single tool of that code
  may be wrapped in GPAL's own library (`terminal_command`, `file_tools`,
  `web_reading`) and is then called as one step of a go
  (`tests/gpal/test_no_outside_agent.py`).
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
`scripts/run_tests.sh` uses the activated checkout's test interpreter, activating the
checkout when that environment is missing or stale; without an activation it honours an
explicit `HERMES_PYTHON` that has pytest (for example `HERMES_PYTHON=.venv/bin/python`).

## Project Structure

Counts shift constantly; the filesystem is canonical. Load-bearing entry points:

```
OpenChia/
├── gpal/                 # GPAL: entry, root Episode, designing Episode, GPAL's private support
├── method_loop/          # the Episode loop, its forms and the Episode type
├── episode_runtime/      # the runner, apart from the loop: folder contract, message checks, folder_runner.py, version_tree.py, and the runner of Episodes declared as classes
├── yield_control/        # the yield controllers the Episode type binds
├── function_library/     # reference shelves by type that a designer copies from
├── benchmark/            # one folder a benchmark suite, one inside it for each benchmark: its own setup and its own grading, nothing of launching; common/ is what suites share
├── llm_call_library/     # the model transport GPAL calls
├── cli.py, openchia_cli/ # the openchia interface, its providers, and the config the wrapped tools read
├── providers/            # model provider profiles the interface resolves to a transport
├── plugins/              # bundled model-provider and web-search plugins, loaded by file
├── agent/                # per-provider wire adapters and transports, and what the wrapped tools import
├── tools/                # the Hermes tools GPAL wraps (terminal, file, web), approvals, and what they import
├── pm/                   # dependency ownership and the test interpreter
├── hermes_platform/      # machine facts and resource lookup
├── scripts/              # run_tests.sh, run_tests_parallel.py, ci/
└── tests/                # Pytest suite, placed to mirror the source tree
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
| Episode parent/child communication | `docs/openchia/episode_communication.md` | A parent asks for what its next decision needs; the folder's `messages/` files, the message and report forms, and what each side is shown |
| The `openchia` interface | `docs/openchia/openchia_interface.md` | Who the human talks with, the commands, the borrowed Hermes interface parts, how a human edit becomes a version, and what GPAL exposes to the interface |
