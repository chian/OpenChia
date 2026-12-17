"""Terminal backend setup: the ``gpal.terminal`` settings a run is started with as ``GPAL_TERMINAL``.

Which backend runs a run's commands (local, Docker/Podman, Singularity/Apptainer,
Modal, Daytona, Vercel Sandbox, SSH) and its settings, written as the
``terminal:`` section the wrapped terminal tool reads, without ``cwd`` (the
working directory is its own setting). Secrets a backend's SDK reads (Modal and
Daytona tokens, the Vercel token) go to ``.env``. setup.py names are resolved
through the module object; setup.py re-exports ``setup_terminal_backend``.
"""

import json
import os
import shutil
from pathlib import Path

from openchia_cli.config_defaults import DEFAULT_SANDBOX_IMAGE as _SANDBOX_IMAGE
from openchia_cli import setup_gpal

_RUN_KW = dict(capture_output=True, text=True, encoding="utf-8", errors="replace")


def _prompt_secret_env(label: str, env_var: str) -> None:
    """Prompt for a secret and persist it to .env when non-empty."""
    value = _setup.prompt(label, password=True)
    if value:
        _setup.save_env_value(env_var, value)


def _existing_secret_keeps(env_var: str, label: str, question: str) -> bool:
    """True when ``env_var`` is already set and the user declines to update it."""
    if not _setup.get_env_value(env_var):
        return False
    _setup.print_info(f"  {label}: already configured")
    return not _setup.prompt_yes_no(question, False)


def _ensure_sdk(extra: str) -> None:
    """Enable a declared SDK extra without mutating the running interpreter."""
    import pm

    try:
        __import__(extra)
    except ImportError:
        _setup.print_info(f"Installing {extra} SDK...")
        try:
            pm.sync_venv([extra], explicit=True)
        except (pm.InstallError, OSError, ValueError) as exc:
            _setup.print_warning(f"Install failed: {exc}")
            _setup.print_info("Retry with: openchia setup terminal")
        else:
            _setup.print_success(f"{extra} SDK installed.")


def _report_binary(found: str | None, missing: str, install_hint: str) -> None:
    if found:
        _setup.print_info(f"Found: {found}")
    else:
        _setup.print_warning(missing)
        _setup.print_info(install_hint)


def _read_nearest_vercel_project(start: Path | None = None) -> dict[str, str]:
    """Read project/team defaults from the nearest Vercel link file."""
    current = (start or Path.cwd()).resolve()
    if current.is_file():
        current = current.parent
    for directory in (current, *current.parents):
        project_file = directory / ".vercel" / "project.json"
        if not project_file.exists():
            continue
        try:
            data = json.loads(project_file.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            return {}
        if not isinstance(data, dict):
            return {}
        return {key: data[key] for key in ("projectId", "orgId")
                if isinstance(data.get(key), str) and data[key].strip()}
    return {}


def _setup_backend_local(terminal: dict) -> None:
    _setup.print_info("Commands run directly on this machine, in the working directory.")


def _setup_backend_docker(terminal: dict) -> None:
    from tools.environments.docker import find_docker
    _report_binary(find_docker(), "Docker or Podman not found in PATH!",
                   "Install Docker: https://docs.docker.com/get-docker/ "
                   "or Podman: https://podman.io/docs/installation")
    terminal["docker_image"] = _setup.prompt("  Image", terminal.get("docker_image") or _SANDBOX_IMAGE)


def _setup_backend_singularity(terminal: dict) -> None:
    _report_binary(shutil.which("apptainer") or shutil.which("singularity"),
                   "Singularity/Apptainer not found in PATH!",
                   "Install: https://apptainer.org/docs/admin/main/installation.html")
    terminal["singularity_image"] = _setup.prompt(
        "  Image", terminal.get("singularity_image") or f"docker://{_SANDBOX_IMAGE}")


def _setup_backend_modal(terminal: dict) -> None:
    _setup.print_info("Serverless cloud sandboxes on your own Modal account: https://modal.com")
    terminal["modal_mode"] = "direct"
    _ensure_sdk("modal")
    _setup._info(None, "Modal authentication:", "  Get your token at: https://modal.com/settings")
    if _existing_secret_keeps("MODAL_TOKEN_ID", "Modal token", "  Update Modal credentials?"):
        return
    _prompt_secret_env("    Modal Token ID", "MODAL_TOKEN_ID")
    _prompt_secret_env("    Modal Token Secret", "MODAL_TOKEN_SECRET")


def _setup_backend_daytona(terminal: dict) -> None:
    _setup._info("Persistent cloud development environments: https://daytona.io")
    _ensure_sdk("daytona")
    if not _existing_secret_keeps("DAYTONA_API_KEY", "Daytona API key", "  Update API key?"):
        _prompt_secret_env("    Daytona API key", "DAYTONA_API_KEY")
    terminal["daytona_image"] = _setup.prompt("  Image", terminal.get("daytona_image") or _SANDBOX_IMAGE)


def _setup_backend_vercel(terminal: dict) -> None:
    _setup._info("Cloud microVM sandboxes with snapshot-backed filesystem persistence.",
                 "Snapshots restore files only; live processes do not continue after sandbox recreation.")
    _ensure_sdk("vercel")
    from tools.terminal_tool_backends import _SUPPORTED_VERCEL_RUNTIMES
    current_runtime = terminal.get("vercel_runtime") or "node24"
    runtime = _setup.prompt(f"  Runtime ({', '.join(_SUPPORTED_VERCEL_RUNTIMES)})", current_runtime)
    if runtime not in _SUPPORTED_VERCEL_RUNTIMES:
        _setup.print_warning(f"Unsupported Vercel runtime '{runtime}', keeping {current_runtime}.")
        runtime = current_runtime if current_runtime in _SUPPORTED_VERCEL_RUNTIMES else "node24"
    terminal["vercel_runtime"] = runtime
    terminal["container_persistent"] = _setup.prompt_yes_no(
        "  Persist filesystem with snapshots?", bool(terminal.get("container_persistent", True)))
    linked = _read_nearest_vercel_project()
    _setup.remove_env_value("VERCEL_OIDC_TOKEN")
    # (label, env var, linked-project fallback key, secret) — prompted in order, saved when non-empty.
    for label, env_var, linked_key, secret in (
        ("    Vercel access token", "VERCEL_TOKEN", None, True),
        ("    Vercel project ID", "VERCEL_PROJECT_ID", "projectId", False),
        ("    Vercel team ID", "VERCEL_TEAM_ID", "orgId", False)):
        default = _setup.get_env_value(env_var) or (linked.get(linked_key, "") if linked_key else "")
        value = _setup.prompt(label, default, password=secret)
        if value:
            _setup.save_env_value(env_var, value)


def _setup_backend_ssh(terminal: dict) -> None:
    _setup.print_info("Run commands on a remote machine via SSH.")
    host = terminal["ssh_host"] = _setup.prompt("  SSH host (hostname or IP)", terminal.get("ssh_host") or "")
    user = terminal["ssh_user"] = _setup.prompt("  SSH user", terminal.get("ssh_user") or os.getenv("USER", ""))
    port = _setup.prompt("  SSH port", str(terminal.get("ssh_port") or 22))
    terminal["ssh_port"] = int(port) if port.isdigit() else 22
    key = terminal["ssh_key"] = _setup.prompt(
        "  SSH private key path", terminal.get("ssh_key") or str(Path.home() / ".ssh" / "id_rsa"))
    if host and _setup.prompt_yes_no("  Test SSH connection?", True):
        import subprocess
        ssh_cmd = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=5", *(["-i", key] if key else []),
                   "-p", str(terminal["ssh_port"]), f"{user}@{host}" if user else host, "echo ok"]
        result = subprocess.run(ssh_cmd, timeout=10, **_RUN_KW)
        if result.returncode == 0:
            _setup.print_success("  SSH connection successful!")
        else:
            _setup.print_warning(f"  SSH connection failed: {result.stderr.strip()}")


# backend -> (menu label, settings prompt)
_TERMINAL_BACKENDS = {
    "local": ("Local - run directly on this machine (default)", _setup_backend_local),
    "docker": ("Docker/Podman - isolated container", _setup_backend_docker),
    "singularity": ("Singularity/Apptainer - HPC-friendly container", _setup_backend_singularity),
    "modal": ("Modal - serverless cloud sandbox", _setup_backend_modal),
    "daytona": ("Daytona - persistent cloud development environment", _setup_backend_daytona),
    "vercel_sandbox": ("Vercel Sandbox - cloud microVM with snapshot filesystem persistence", _setup_backend_vercel),
    "ssh": ("SSH - run on a remote machine", _setup_backend_ssh),
}


def setup_terminal_backend(config: dict):
    """Choose where a run's commands and file tools act, and that backend's settings."""
    _setup.print_header("Terminal Backend")
    _setup._info("Where every command and file tool of a run act. A run's terminal is set once,",
                 "when the run starts, and every Episode of the run acts in it.", None)
    settings = setup_gpal.writable_section(config)
    terminal = dict(settings.get("terminal") or {})
    current = str(terminal.get("backend") or "local")
    names = list(_TERMINAL_BACKENDS)
    choices = [_TERMINAL_BACKENDS[name][0] for name in names] + [f"Keep current ({current})"]
    idx = _setup.prompt_choice("Select terminal backend:", choices, len(names))
    if not 0 <= idx < len(names):
        _setup.print_info(f"Keeping current backend: {current}")
        return
    backend = names[idx]
    if backend != current:
        terminal = {}  # the old backend's settings mean nothing to the new one
    terminal["backend"] = backend
    _setup.print_success(f"Terminal backend: {backend}")
    _TERMINAL_BACKENDS[backend][1](terminal)
    settings["terminal"] = terminal
    _setup.save_config(config)
    print()
    _setup.print_success(f"GPAL_TERMINAL will be {json.dumps(terminal)}")


import openchia_cli.setup as _setup  # noqa: E402  (bottom: openchia_cli.setup imports this module)
