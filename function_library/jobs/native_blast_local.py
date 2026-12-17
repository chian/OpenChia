"""Reserve and qualify one selected local paired BLAST attempt.

The ordinary practical episode and native lifecycle own selection and dispatch.
Reading or preparing this reservation never starts, retries, or grades work.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import sys

from function_library.jobs import sequence_homology_evidence_native_lifecycle as native
from function_library.jobs.sequence_homology_evidence_local_jobs import LocalJobPolicy
from function_library.forms.native_blast_contracts import (
    _absolute,
    native_blast_digest,
    validate_native_blast_requested_job,
)
from function_library.tools.native_blast_driver import _confined_file, _read_json, _validate_plan
from function_library.jobs.practical_execution_state import _immutable, _read

PLAN_NAME = "blast-plan.json"
ATTEMPT_NAME = "blast-attempt"
OWNER_NAME = ".native-blast-owner.json"


def _directory(value):
    _absolute(value)
    path = Path(value)
    if path.resolve() != path:
        raise ValueError("native_blast_original_directory_path_escape")
    return path


def _command(root):
    return [sys.executable, "-m", "function_library.tools.native_blast_driver", str(root / PLAN_NAME)]


def _environment(root):
    return {"PYTHONPATH": str(Path(__file__).resolve().parents[2]),
        "PYTHONDONTWRITEBYTECODE": "1", "TMPDIR": str(root), "TMP": str(root),
        "TEMP": str(root), "XDG_CACHE_HOME": str(root / "cache")}


def _invoke(request, attempt):
    return {"cwd": str(attempt), "argv": request["argv"], "environment": request["environment"],
        "native_blast_plan": PLAN_NAME}


def _root(assignment, owner):
    return (_directory(assignment["workspace"]) / ".episode-operations" /
        native_blast_digest({"run": owner["run_id"], "episode": owner["episode_id"]}) /
        native_blast_digest(owner["operation_key"]))


def _resource(assignment):
    if assignment.get("resource_kind") != "local":
        raise ValueError("native_blast_local_resource_required")
    resource = assignment.get("resource_id")
    if type(resource) is not str or not resource or "\0" in resource:
        raise ValueError("native_blast_resource_identity_required")
    return resource


def _policy(assignment, policy):
    constraints = assignment.get("constraints", {})
    if ("allocation" in constraints and constraints["allocation"] != policy
            or any(key in constraints and constraints[key] != value for key, value in policy.items())):
        raise ValueError("native_blast_original_allocation_conflict")


def prepare_local_blast(state, operation_key, *, root, policy):
    """Persist the exact reservation without starting its producer."""
    if not isinstance(policy, LocalJobPolicy):
        raise TypeError("local_job_policy_required")
    request = validate_native_blast_requested_job(state.assignment["requested_job"])
    root = _directory(str(root))
    handle = native.NativeJobHandle(root / "native.json")
    attempt = root / ATTEMPT_NAME
    plan = _validate_plan({"version": "native_blast_run_plan", "identity": {
        "run_id": state.run_id, "episode_id": state.episode_id,
        "resource_id": _resource(state.assignment), "execution_id": str(handle.path),
        "attempt_id": native_blast_digest(operation_key), "operation_key": operation_key,
        "requested_job_sha256": native_blast_digest(request)}, "requested_job": request,
        "attempt_directory": str(attempt), "policy": policy.to_dict()})
    _policy(state.assignment, plan["policy"])
    if root != _root(state.assignment, plan["identity"]):
        raise ValueError("native_blast_original_attempt_directory_conflict")
    for name in (PLAN_NAME, "invoke.json", "native.json"):
        _confined_file(root, name)
    reserved = (root / PLAN_NAME).exists() or (root / "invoke.json").exists()
    if not handle.path.exists() and (reserved or attempt.exists()):
        raise ValueError("native_blast_missing_reservation_execution_uncertain")
    _immutable(root / PLAN_NAME, plan)
    _immutable(root / "invoke.json", _invoke(request, attempt))
    if not handle.path.exists():
        native.prepare_job(_command(root), cwd=root, policy=policy,
            handle_path=handle.path, env=_environment(root))
    local_blast_plan(state.assignment, str(handle.path))
    return handle


def local_blast_plan(assignment, execution_id):
    """Qualify all original command, owner, environment and allocation ports."""
    request = validate_native_blast_requested_job(assignment["requested_job"])
    resource = _resource(assignment)
    _absolute(execution_id)
    handle = Path(execution_id)
    if handle.name != "native.json":
        raise ValueError("native_blast_original_attempt_conflict")
    root = _directory(str(handle.parent))
    for name in ("native.json", PLAN_NAME, "invoke.json"):
        _confined_file(root, name)
    plan = _validate_plan(_read(root / PLAN_NAME))
    owner, original = plan["identity"], native.NativeJobHandle(handle).read()
    _policy(assignment, plan["policy"])
    if (plan["requested_job"] != request or owner["execution_id"] != str(handle)
            or owner["resource_id"] != resource or root != _root(assignment, owner)
            or owner["attempt_id"] != native_blast_digest(owner["operation_key"])
            or original.get("command") != _command(root) or original.get("cwd") != str(root)
            or original.get("metadata", {}).get("policy") != plan["policy"]
            or plan["attempt_directory"] != str(root / ATTEMPT_NAME)
            or _read(root / "invoke.json") != _invoke(request, Path(plan["attempt_directory"]))):
        raise ValueError("native_blast_original_attempt_conflict")
    paths = original.get("paths", {})
    required = {"request", "ready", "release", "status", "result", "launcher"}
    if type(paths) is not dict or not required <= paths.keys():
        raise ValueError("native_blast_original_driver_request_conflict")
    for value in paths.values():
        if type(value) is not str or not Path(value).is_relative_to(root):
            raise ValueError("native_blast_original_driver_path_conflict")
        _confined_file(root, str(Path(value).relative_to(root)))
    if len(set(paths.values())) != len(paths):
        raise ValueError("native_blast_original_driver_path_conflict")
    for role in ("stdout", "stderr"):
        if original.get(role) != str(root / (role + ".log")):
            raise ValueError("native_blast_original_driver_path_conflict")
        _confined_file(root, role + ".log")
    path = Path(paths["request"])
    if hashlib.sha256(path.read_bytes()).hexdigest() != original.get("request_sha256"):
        raise ValueError("native_blast_original_driver_request_digest_conflict")
    expected = {"command": _command(root), "cwd": str(root),
        "file_bytes": plan["policy"]["scratch_bytes"], "ready_path": paths["ready"],
        "release_path": paths["release"], "result_path": paths["result"],
        "stdin_path": None, "env": _environment(root)}
    if _read_json(path) != expected:
        raise ValueError("native_blast_original_driver_request_conflict")
    owner_path = _confined_file(Path(plan["attempt_directory"]), OWNER_NAME)
    if owner_path.exists() and _read_json(owner_path) != plan:
        raise ValueError("native_blast_original_attempt_owner_conflict")
    return plan


__all__ = ["prepare_local_blast", "local_blast_plan"]
