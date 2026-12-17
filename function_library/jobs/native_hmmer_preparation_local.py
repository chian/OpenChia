"""Reserve the selected preparation producer using the existing native lifecycle.

Reservation does not dispatch, poll or retry. Reopening checks the original
request, owner, driver environment and caller-owned policy before returning it.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import sys

from function_library.jobs import sequence_homology_evidence_native_lifecycle as native
from function_library.jobs.sequence_homology_evidence_local_jobs import LocalJobPolicy
from function_library.records.native_record_identity import native_record_digest
from function_library.jobs.native_worker_files import _absolute_directory, _confined_file, _read_json
from function_library.forms.native_hmmer_preparation_contracts import validate_native_hmmer_preparation_requested_job
from function_library.tools.native_hmmer_preparation_driver import OWNER_NAME, PLAN_VERSION, validate_preparation_plan
from function_library.jobs.practical_execution_state import _immutable, _read


PLAN_NAME = "hmmer-preparation-plan.json"
ATTEMPT_NAME = "hmmer-preparation-attempt"
INVOKE_NAME = "invoke.json"
HANDLE_NAME = "native.json"


def _command(root):
    return [sys.executable, "-m", "function_library.tools.native_hmmer_preparation_driver",
        str(root / PLAN_NAME)]


def _driver_environment(root):
    return {"PYTHONPATH": str(Path(__file__).resolve().parents[2]),
        "PYTHONDONTWRITEBYTECODE": "1", "TMPDIR": str(root), "XDG_CACHE_HOME": str(root / "cache")}


def _invoke(request, attempt):
    return {"cwd": str(attempt), "argv": request["argv"], "environment": request["environment"],
        "native_hmmer_preparation_plan": "hmmer-preparation-plan.json"}


def _expected_root(assignment, identity):
    workspace = _absolute_directory(assignment["workspace"])
    return workspace / ".episode-operations" / native_record_digest({
        "run": identity["run_id"], "episode": identity["episode_id"]}) / native_record_digest(identity["operation_key"])


def prepare_local_hmmer_preparation(state, operation_key, *, root, policy):
    """Prepare or qualify an immutable reservation without starting native work."""
    if not isinstance(policy, LocalJobPolicy):
        raise TypeError("local_job_policy_required")
    request = validate_native_hmmer_preparation_requested_job(state.assignment["requested_job"])
    root = _absolute_directory(str(root))
    handle = native.NativeJobHandle(root / "native.json")
    attempt = root / "hmmer-preparation-attempt"
    resource_id = state.assignment.get("resource_id")
    if type(resource_id) is not str or not resource_id:
        raise ValueError("native_hmmer_preparation_resource_identity_required")
    if state.assignment.get("resource_kind") != "local":
        raise ValueError("native_hmmer_preparation_local_resource_required")
    plan = validate_preparation_plan({"version": PLAN_VERSION, "identity": {
        "run_id": state.run_id, "episode_id": state.episode_id, "resource_id": resource_id,
        "execution_id": str(handle.path), "attempt_id": native_record_digest(operation_key),
        "operation_key": operation_key, "requested_job_sha256": native_record_digest(request)},
        "requested_job": request, "attempt_directory": str(attempt), "policy": policy.to_dict()})
    if root != _expected_root(state.assignment, plan["identity"]):
        raise ValueError("native_hmmer_preparation_original_attempt_directory_conflict")
    for name in ("hmmer-preparation-plan.json", "invoke.json", "native.json"):
        _confined_file(root, name)
    prior_reservation = (root / "hmmer-preparation-plan.json").exists() or (root / "invoke.json").exists()
    if not handle.path.exists() and (prior_reservation or attempt.exists()):
        # Missing evidence never licenses a replacement physical identity. A
        # new selected repair can reserve a different operation explicitly.
        raise ValueError("native_hmmer_preparation_missing_reservation_execution_uncertain")
    _immutable(root / "hmmer-preparation-plan.json", plan)
    _immutable(root / "invoke.json", _invoke(request, attempt))
    if not handle.path.exists():
        native.prepare_job(_command(root), cwd=root, policy=policy,
            handle_path=handle.path, env=_driver_environment(root))
    local_hmmer_preparation_plan(state.assignment, str(handle.path))
    return handle


def local_hmmer_preparation_plan(assignment, execution_id):
    """Read and validate the original preparation reservation, without dispatch."""
    request = validate_native_hmmer_preparation_requested_job(assignment["requested_job"])
    if (type(execution_id) is not str or not Path(execution_id).is_absolute()
            or Path(execution_id).name != "native.json"):
        raise ValueError("native_hmmer_preparation_original_attempt_conflict")
    handle = Path(execution_id)
    root = _absolute_directory(str(handle.parent))
    for name in ("native.json", "hmmer-preparation-plan.json", "invoke.json"):
        _confined_file(root, name)
    plan = validate_preparation_plan(_read(root / "hmmer-preparation-plan.json"))
    owner = plan["identity"]
    original = native.NativeJobHandle(handle).read()
    if (plan["requested_job"] != request or assignment.get("resource_kind") != "local"
            or owner["execution_id"] != str(handle) or owner["resource_id"] != assignment.get("resource_id")
            or root != _expected_root(assignment, owner) or original.get("command") != _command(root)
            or original.get("cwd") != str(root) or original.get("metadata", {}).get("policy") != plan["policy"]
            or plan["attempt_directory"] != str(root / "hmmer-preparation-attempt")
            or _read(root / "invoke.json") != _invoke(request, Path(plan["attempt_directory"]))):
        raise ValueError("native_hmmer_preparation_original_attempt_conflict")
    paths = original.get("paths", {})
    if type(paths) is not dict or "request" not in paths:
        raise ValueError("native_hmmer_preparation_original_driver_request_conflict")
    for value in paths.values():
        if type(value) is not str or not Path(value).is_relative_to(root):
            raise ValueError("native_hmmer_preparation_original_driver_path_conflict")
        _confined_file(root, str(Path(value).relative_to(root)))
    for role in ("stdout", "stderr"):
        if original.get(role) != str(root / (role + ".log")):
            raise ValueError("native_hmmer_preparation_original_driver_path_conflict")
        _confined_file(root, role + ".log")
    native_request_path = Path(paths["request"])
    raw = native_request_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != original.get("request_sha256"):
        raise ValueError("native_hmmer_preparation_original_driver_request_digest_conflict")
    native_request = _read_json(native_request_path)
    expected = {"command": _command(root), "cwd": str(root), "file_bytes": plan["policy"]["scratch_bytes"],
        "ready_path": paths.get("ready"), "release_path": paths.get("release"),
        "result_path": paths.get("result"), "stdin_path": None, "env": _driver_environment(root)}
    if native_request != expected:
        raise ValueError("native_hmmer_preparation_original_driver_request_conflict")
    owner_path = _confined_file(Path(plan["attempt_directory"]), OWNER_NAME)
    if owner_path.exists() and _read_json(owner_path, sealed=True) != plan:
        raise ValueError("native_hmmer_preparation_original_attempt_owner_conflict")
    return plan


__all__ = ["PLAN_NAME", "ATTEMPT_NAME", "INVOKE_NAME", "HANDLE_NAME",
    "prepare_local_hmmer_preparation", "local_hmmer_preparation_plan"]
