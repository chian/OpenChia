# Contributing to OpenChia

OpenChia builds Episodes on GPAL. Before changing code, read
[README.md](README.md) for what the repository is,
[OPENCHIA_ARCHITECTURE.md](OPENCHIA_ARCHITECTURE.md) for its four parts, and
[AGENTS.md](AGENTS.md) for the rules every change follows (naming, the rules
for code that touches Episodes, code shape, testing). The folder contract is
[`docs/openchia/episode_folder.md`](docs/openchia/episode_folder.md).

---

## Where a change goes

| Change | Where |
|---|---|
| The folder contract, the loop, the runner and its record | `method_loop/` |
| GPAL's root or designing Episode | `gpal/episodic_workflow/root/`, `root/design_child/` |
| A tool GPAL's own Episodes bind by name | `gpal/episodic_workflow/episode_support/` (private to GPAL; nothing only one Episode uses goes in it) |
| A shared function or an example Episode a designer copies from | `function_library/<type>/`, as a standalone file that imports nothing from `gpal/` |
| The model transport | `llm_call_library/` |
| The `openchia` interface | `cli.py`, `openchia_cli/` |
| The Hermes tools GPAL wraps (terminal, file, web) | `tools/`, wrapped by `function_library/commands/`, `file_tools/`, `web_reading/` |
| Dependency ownership and the test interpreter | `pm/` |
| Machine facts and resource lookup | `hermes_platform/` |

Search the source before adding a module: the library may already hold the
function, and an Episode's own folder may be the right place for code only it
uses.

---

## Development Setup

### Prerequisites

| Requirement | Notes |
|-------------|-------|
| **Git** | With the `git-lfs` extension installed |
| **Python 3.14** | The project requires `>=3.14,<3.15`; PM provides the pinned interpreter |

### Activation

Activate from the repository root in each new shell. Activation provisions a
fresh checkout and syncs stale dependencies.

Bash:

```bash
source ./activate
openchia --help
```

PowerShell:

```powershell
. .\activate.ps1
openchia --help
```

Activation defines `openchia` (the interface) and `hermes` (PM only:
`hermes pm lock`, `hermes pm install`, `hermes pm repair`) as functions for this
checkout; they refuse outside it. `deactivate` restores the prior shell.

A GPAL run needs no interface: `python -m episode_runtime --episodes gpal/episodic_workflow/root --problem F
--work DIR --out DIR --model-url URL --model NAME` (`--help` lists the rest).

### Test environment

Build an independent interpreter for tests and editor tools with the
checkout's prepared Python:

```bash
python -m pm.build_env --source . --out .venv --group dev --group test
```

PM builds from the committed lock and checks dependency consistency before
returning the new interpreter. If tests require a declared feature, add its
`--extra`.

The output must not exist, even as an empty directory or symlink. To regenerate
it after a dependency change, stop its processes and intentionally remove only
that disposable environment first. PM does not delete an existing destination.
Do not run raw pip or uv commands to change a PM-built environment.

`scripts/run_tests.sh` uses the activated checkout's test interpreter,
activating the checkout when that environment is missing or stale. Without an
activation it honours an explicit `HERMES_PYTHON` that has pytest, such as
`HERMES_PYTHON=.venv/bin/python` for the environment built above, or a fresh
absolute path outside the checkout. The runner clears `PYTHONPATH`, so pytest
must be installed in the interpreter's own environment.

### Run tests

Use the canonical runner on every host:

```bash
scripts/run_tests.sh
scripts/run_tests.sh tests/gpal/ tests/method_loop/ tests/function_library/
```

It clears credentials, isolates `HERMES_HOME`, and runs each test file in a
separate subprocess through `scripts/run_tests_parallel.py`. Never run bare
`pytest`. Tests assert how two pieces of data relate, never a current value,
and never read source code (AGENTS.md, Testing).

For GPAL, a green suite shows only the plumbing: a change to how Episodes work
is shown by a real run of a real task with a real model.

---

## Code Style

- **PEP 8** with practical exceptions (no strict line length).
- **Comments**: only when explaining non-obvious intent, trade-offs, or API quirks.
- **Error handling**: catch specific exceptions. Log with `logger.warning()`/`logger.error()`, with `exc_info=True` for unexpected errors.
- **Error messages** name the actual cause and what to do about it, never the proximate symptom. If you know the cause, say it; if you don't, say what you do know plus what to check.
- **Fail loud at integration boundaries.** A configuration value, credential or user-supplied input that is unusable is rejected where it is read, with the problem named, never turned into a silent no-op.
- **Cross-platform**: never assume Unix (below).

---

## Cross-Platform Compatibility

The interface, the wrapped tools and PM run on Linux, macOS and native Windows
(plus WSL2). When writing code that touches the OS, assume any platform can hit
your code path.

1. **Never call `os.kill(pid, 0)` for liveness checks.** On Windows Python maps
   `sig=0` to `CTRL_C_EVENT` and broadcasts Ctrl+C to the target's whole
   console process group ([bpo-14484](https://bugs.python.org/issue14484)).
   Use `psutil.pid_exists(pid)`, or `hermes_platform.host.processes.pid_exists`.
   Audit grep: `rg "os\.kill\([^,]+,\s*0\s*\)"`.
2. **Don't assume Windows has the tools Linux has.** `ps`, `kill`, `pgrep`,
   `lsof` and most POSIX CLI tools do not exist there. Resolve a tool through
   `hermes_platform` (AGENTS.md, Code Shape Rules) and fall back to a
   Windows-native equivalent, usually PowerShell.
3. **File encoding.** Windows may save `.env` files in `cp1252`; config files
   may carry a UTF-8 BOM. Handle `UnicodeDecodeError`, and read files a Windows
   editor may have touched with `encoding="utf-8-sig"`.
4. **Process management.** `os.setsid()`, `os.killpg()`, `os.fork()`,
   `os.getuid()` and POSIX signal handling differ on Windows. Guard them, and
   kill a process tree with `psutil` (children first, then the parent).
5. **Signals that don't exist on Windows** (`SIGALRM`, `SIGCHLD`, `SIGHUP`,
   `SIGUSR1`, `SIGUSR2`, `SIGPIPE`, `SIGQUIT`, `SIGKILL`) raise
   `AttributeError`. Use `getattr(signal, "SIGKILL", signal.SIGTERM)`;
   `loop.add_signal_handler` raises `NotImplementedError` on Windows.
6. **Paths.** Use `pathlib.Path`; convert with `str(path)` at the subprocess
   boundary.
7. **POSIX file modes are not enforced on NTFS.** A test of
   `stat().st_mode & 0o777` belongs on a POSIX host.
8. **Don't use shebangs to run Python.** Invoke it explicitly:
   `[sys.executable, "script.py"]`.
9. **Installers in lockstep.** A change to `scripts/install.sh` gets the
   equivalent change in `scripts/install.ps1`.
10. **CRLF in generated scripts.** Write `.cmd` / `.bat` files with
    `newline="\r\n"`.

### Testing cross-platform

Tests of host-specific behavior run on that host. Apply one `platforms`
marker to each test, never a bare `skipif` on the host and never a patched
`sys.platform`:

```python
@pytest.mark.platforms("linux", "macos")
def test_posix_signal_path():
    ...
```

Tests of pure functions that accept a platform as data need no host marker.
See [AGENTS.md](AGENTS.md#dont-fake-the-host-os) for the complete contract.

---

## Security Considerations

An Episode runs commands. A benchmark's answers are kept from Episodes by an
enforced sandbox around the whole run (its terminal backend, `GPAL_TERMINAL`),
never by instruction.

| Layer | Implementation |
|-------|---------------|
| **Dangerous command detection** | `tools/approval*.py`: on the human's own machine, the interface asks; a refusal goes back to the Episode as that command's answer |
| **Sudo password piping** | `shlex.quote()` against shell injection |
| **Write deny list** | Protected paths resolved with `os.path.realpath()` against symlink bypass |
| **Credential scrub** | Provider credentials are removed from a command's environment (`tools/environments/credential_env_names.py`) |
| **Web reading** | A query or address carrying a secret is refused before it leaves the run; private and local addresses are never read (`function_library/web_reading/`) |
| **Container backends** | Docker: all capabilities dropped, no privilege escalation, PID limits, size-limited tmpfs |

When contributing security-sensitive code:

- Use `shlex.quote()` when interpolating input into shell commands.
- Resolve symlinks with `os.path.realpath()` before path-based access checks.
- Never log secrets: API keys, tokens and passwords never appear in output or in a run's record.

If your PR affects security, say so in its description.

### Dependency pinning policy (supply chain hardening)

After the [litellm supply chain compromise](https://github.com/BerriAI/litellm/issues/24512) in March 2026 and the [Mini Shai-Hulud worm campaign](https://socket.dev/blog/tanstack-npm-packages-compromised-mini-shai-hulud-supply-chain-attack) in May 2026, all dependencies follow these rules:

| Source type | Required treatment | Rationale |
|---|---|---|
| **PyPI package** | `>=floor,<next_major` | A `<next_major` ceiling stops a 1.x install from upgrading to a malicious 2.0.0. |
| **Git URL** | Full commit SHA | Branches and tags are mutable refs; a SHA is content-addressed. |
| **GitHub Actions** | Full commit SHA + version comment | Action tags are mutable refs. Pin as `uses: owner/action@<sha>  # vX.Y.Z` |
| **CI-only pip installs** | `==exact` | Hermetic CI builds. |

How to determine the ceiling: at `1.x.y`, use `<2`; at `0.x.y`, use
`<0.(current_minor + 2)`, e.g. `>=0.29,<0.32`.

After changing `pyproject.toml`, run `hermes pm lock`, re-source `./activate`,
and commit `pyproject.toml` with `uv.lock`.

---

## Pull Request Process

### Before submitting

1. **Run tests** with `scripts/run_tests.sh`.
2. **Run it for real.** A change to GPAL or an Episode is shown by a real run;
   a change to the interface by using `openchia` on the code path you changed.
3. **Check cross-platform impact** if you touch file I/O, process management
   or terminal handling.
4. **Keep PRs focused**: one logical change per PR.

### PR description

- **What** changed and **why**
- **How to test** it
- **What platforms** you tested on
- Related issues

### Commit messages

[Conventional Commits](https://www.conventionalcommits.org/):
`<type>(<scope>): <description>`, with types `fix`, `feat`, `docs`, `test`,
`refactor`, `chore`, and scopes such as `gpal`, `method_loop`,
`function_library`, `cli`, `providers`, `tools`, `pm`, `security`.

```
feat(gpal): the root names who judges its work
fix(method_loop): continue a run whose last line was cut short
```

---

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).
