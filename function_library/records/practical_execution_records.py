"""Closed factual contracts for selected practical execution actions.

These functions inspect supplied records only. They execute no command, inspect
no filesystem and make no episode decision. Facts come from caller-bound real
operations; validation compares those facts with the original assignment.
"""
from __future__ import annotations

from collections.abc import Mapping
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import PurePosixPath
import re

from function_library.instructions.launch_instructions import (
    SELECTION_SCHEMA as LAUNCH_INSTRUCTION_SELECTION_SCHEMA,
    validate_selection,
)

ASSIGNMENT_VERSION = 'practical_assignment'
RECEIPT_VERSION = 'practical_action_receipt'
COMPLETION_VERSION = 'practical_completion'
# Execution uses the ordinary general terminal action and authenticates its
# actual native command custody.
JOB_TOOLS = frozenset({'exec_command', 'practical.job.start', 'practical.job.status', 'practical.job.collect'})
PREDICATE_FIELDS = {
    'context_cwd': {'kind', 'path'},
    'context_environment': {'kind', 'name', 'value'},
    'path_exists': {'kind', 'path', 'object_type'},
    'file_sha256': {'kind', 'path', 'sha256'},
    'command_exit': {'kind', 'argv', 'returncode'},
    'requested_job_handoff': {'kind'},
    'requested_job_outputs': {'kind', 'output_paths'},
}
COMPLETION_FIELDS = {'version', 'run_id', 'episode_id', 'assignment_sha256',
    'endpoint', 'operation_key', 'receipt_sha256', 'validation_keys'}
RECEIPT_FIELDS = {'version', 'run_id', 'episode_id', 'assignment_sha256',
    'operation_key', 'tool_name', 'arguments', 'context_before', 'context_after',
    'outcome', 'validations', 'started_at', 'finished_at'}


def _schema_object(properties):
    return {'type': 'object', 'properties': properties, 'required': list(properties),
        'additionalProperties': False}


_TEXT_SCHEMA = {'type': 'string', 'minLength': 1}
_PATH_SCHEMA = {'type': 'string', 'pattern': '^/'}
_DIGEST_SCHEMA = {'type': 'string', 'pattern': '^[0-9a-f]{64}$'}
_ARGV_SCHEMA = {'type': 'array', 'minItems': 1, 'items': _TEXT_SCHEMA}
_ENV_SCHEMA = {'type': 'object', 'propertyNames': {'pattern': '^[A-Za-z_][A-Za-z0-9_]*$'},
    'additionalProperties': {'type': 'string'}}
CONTEXT_SCHEMA = _schema_object({'revision': {'type': 'integer', 'minimum': 0},
    'cwd': _PATH_SCHEMA, 'environment': _ENV_SCHEMA})
GENERIC_REQUESTED_JOB_SCHEMA = _schema_object({'argv': _ARGV_SCHEMA, 'environment': _ENV_SCHEMA})
from function_library.forms.native_hmmer_contracts import NATIVE_HMMER_REQUESTED_JOB_SCHEMA
from function_library.forms.native_hmmer_preparation_job_schema import NATIVE_HMMER_PREPARATION_REQUESTED_JOB_SCHEMA
from function_library.forms.native_blast_contracts import NATIVE_BLAST_REQUESTED_JOB_SCHEMA
from function_library.forms.native_blast_masking_contracts import NATIVE_BLAST_MASKING_REQUESTED_JOB_SCHEMA
from function_library.forms.native_blast_utility_contracts import NATIVE_BLAST_UTILITY_REQUESTED_JOB_SCHEMA
from function_library.forms.native_blast_database_contracts import NATIVE_BLAST_DATABASE_REQUESTED_JOB_SCHEMA
from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts import (
    NATIVE_BLAST_STANDARD_DATABASE_REQUESTED_JOB_SCHEMA,
)
REQUESTED_JOB_SCHEMA = {'anyOf': [GENERIC_REQUESTED_JOB_SCHEMA,
    NATIVE_HMMER_REQUESTED_JOB_SCHEMA, NATIVE_HMMER_PREPARATION_REQUESTED_JOB_SCHEMA,
    NATIVE_BLAST_REQUESTED_JOB_SCHEMA,
    NATIVE_BLAST_MASKING_REQUESTED_JOB_SCHEMA,
    NATIVE_BLAST_UTILITY_REQUESTED_JOB_SCHEMA,
    NATIVE_BLAST_DATABASE_REQUESTED_JOB_SCHEMA, NATIVE_BLAST_STANDARD_DATABASE_REQUESTED_JOB_SCHEMA]}
_PREDICATE_OPERANDS = {
    'context_cwd': {'path': _PATH_SCHEMA},
    'context_environment': {'name': {'type': 'string', 'pattern': '^[A-Za-z_][A-Za-z0-9_]*$'},
        'value': {'type': 'string'}},
    'path_exists': {'path': _PATH_SCHEMA, 'object_type': {'enum': ['file', 'directory']}},
    'file_sha256': {'path': _PATH_SCHEMA, 'sha256': _DIGEST_SCHEMA},
    'command_exit': {'argv': _ARGV_SCHEMA, 'returncode': {'type': 'integer'}},
    'requested_job_handoff': {},
    'requested_job_outputs': {'output_paths': {'type': 'array', 'minItems': 1,
        'uniqueItems': True, 'items': _PATH_SCHEMA}},
}
PREDICATE_SCHEMA = {'anyOf': [_schema_object({'kind': {'const': kind}, **operands})
    for kind, operands in _PREDICATE_OPERANDS.items()]}
REQUIREMENT_SCHEMA = _schema_object({'key': _TEXT_SCHEMA,
    'credit': {'type': 'number', 'minimum': 0}, 'predicate': PREDICATE_SCHEMA})
ASSIGNMENT_SCHEMA = _schema_object({'version': {'const': ASSIGNMENT_VERSION},
    'assignment_id': _TEXT_SCHEMA, 'resource_kind': {'enum': ['local', 'hpc']},
    'workspace': _PATH_SCHEMA, 'endpoint': {'enum': ['usable_handoff', 'completed_job_outputs']},
    'requested_job': REQUESTED_JOB_SCHEMA,
    'progress_requirements': {'type': 'array', 'items': REQUIREMENT_SCHEMA},
    'completion_keys': {'type': 'array', 'minItems': 1, 'uniqueItems': True, 'items': _TEXT_SCHEMA},
    'initial_context': CONTEXT_SCHEMA, 'inventory_snapshot': {'type': 'object'},
    'constraints': {'type': 'object'}})
ASSIGNMENT_SCHEMA['properties']['launch_instructions'] = deepcopy(LAUNCH_INSTRUCTION_SELECTION_SCHEMA)
ASSIGNMENT_SCHEMA['properties']['resource_id'] = deepcopy(_TEXT_SCHEMA)
ASSIGNMENT_SCHEMA['required'].append('resource_id')
ASSIGNMENT_SCHEMA['properties']['scientific_manifest'] = _schema_object({
    'path': _PATH_SCHEMA, 'sha256': _DIGEST_SCHEMA,
    'size_bytes': {'type': 'integer', 'minimum': 0},
    'format': {'enum': ['native_blast_database_run_plan',
        'native_blast_standard_database_run_plan']}})
VALIDATION_SCHEMA = _schema_object({'key': _TEXT_SCHEMA, 'satisfied': {'type': 'boolean'},
    'predicate': PREDICATE_SCHEMA, 'evidence_refs': {'type': 'array', 'uniqueItems': True,
        'items': _TEXT_SCHEMA}, 'evidence': _schema_object({'source': {'enum': ['context', 'outcome']},
        'value': {}}), 'checked_at': {'type': 'string', 'format': 'date-time'}})
RECEIPT_SCHEMA = _schema_object({'version': {'const': RECEIPT_VERSION},
    'run_id': _TEXT_SCHEMA, 'episode_id': _TEXT_SCHEMA, 'assignment_sha256': _DIGEST_SCHEMA,
    'operation_key': _TEXT_SCHEMA, 'tool_name': _TEXT_SCHEMA, 'arguments': {'type': 'object'},
    'context_before': CONTEXT_SCHEMA, 'context_after': CONTEXT_SCHEMA,
    'outcome': {'type': 'object'}, 'validations': {'type': 'array', 'items': VALIDATION_SCHEMA},
    'started_at': {'type': 'string', 'format': 'date-time'},
    'finished_at': {'type': 'string', 'format': 'date-time'}})
COMPLETION_PROOF_SCHEMA = _schema_object({'version': {'const': COMPLETION_VERSION},
    'run_id': _TEXT_SCHEMA, 'episode_id': _TEXT_SCHEMA, 'assignment_sha256': _DIGEST_SCHEMA,
    'endpoint': {'enum': ['usable_handoff', 'completed_job_outputs']},
    'operation_key': _TEXT_SCHEMA, 'receipt_sha256': _DIGEST_SCHEMA,
    'validation_keys': {'type': 'array', 'minItems': 1, 'uniqueItems': True, 'items': _TEXT_SCHEMA}})


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False,
        allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode('utf-8')).hexdigest()


def _json(value):
    if isinstance(value, Mapping):
        value = {key: _json(item) for key, item in value.items()}
    elif isinstance(value, (tuple, list)):
        value = [_json(item) for item in value]
    return json.loads(canonical(value))


def _object(value, fields=None, *, code='invalid_practical_record'):
    if not isinstance(value, Mapping):
        raise ValueError(code)
    try:
        value = _json(value)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError(code) from error
    if fields is not None and set(value) != set(fields):
        raise ValueError(code)
    return value


def _text(value):
    return isinstance(value, str) and bool(value) and '\0' not in value


def _path(value):
    if (not _text(value) or not value.startswith('/')
            or '..' in PurePosixPath(value).parts or str(PurePosixPath(value)) != value):
        raise ValueError('invalid_practical_absolute_path')
    return value


def _sha(value):
    if not isinstance(value, str) or re.fullmatch('[0-9a-f]{64}', value) is None:
        raise ValueError('invalid_practical_digest')
    return value


def _strings(value, *, nonempty=False, unique=False):
    if (not isinstance(value, list) or nonempty and not value
            or any(not _text(item) for item in value)
            or unique and len(set(value)) != len(value)):
        raise ValueError('invalid_practical_string_array')
    return value


def _environment(value):
    value = _object(value, code='invalid_practical_environment')
    if any(re.fullmatch('[A-Za-z_][A-Za-z0-9_]*', key) is None
            or not isinstance(item, str) or '\0' in item for key, item in value.items()):
        raise ValueError('invalid_practical_environment')
    return value


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError('invalid_practical_timestamp')
    try:
        result = datetime.fromisoformat(value)
        if result.utcoffset() is None:
            raise ValueError
    except (ValueError, TypeError) as error:
        raise ValueError('invalid_practical_timestamp') from error
    return result


def validate_context(value, *, workspace=None):
    value = _object(value, {'revision', 'cwd', 'environment'}, code='invalid_practical_context')
    if type(value['revision']) is not int or value['revision'] < 0:
        raise ValueError('invalid_practical_context_revision')
    _path(value['cwd'])
    value['environment'] = _environment(value['environment'])
    if workspace is not None:
        _path(workspace)
        if not PurePosixPath(value['cwd']).is_relative_to(workspace):
            raise ValueError('practical_context_outside_workspace')
    return value


def validate_predicate(value):
    value = _object(value, code='invalid_practical_predicate')
    kind = value.get('kind')
    if kind not in PREDICATE_FIELDS or set(value) != PREDICATE_FIELDS[kind]:
        raise ValueError('invalid_practical_predicate')
    if 'path' in value:
        _path(value['path'])
    if kind == 'context_environment':
        _environment({value['name']: value['value']})
    if kind == 'path_exists' and value['object_type'] not in {'file', 'directory'}:
        raise ValueError('invalid_practical_predicate')
    if kind == 'file_sha256':
        _sha(value['sha256'])
    if kind == 'command_exit':
        _strings(value['argv'], nonempty=True)
        if type(value['returncode']) is not int:
            raise ValueError('invalid_practical_returncode')
    if kind == 'requested_job_outputs':
        for path in _strings(value['output_paths'], nonempty=True, unique=True):
            _path(path)
    return value


def validate_assignment(value):
    value = _object(value, code='invalid_practical_assignment')
    required = {'version', 'assignment_id', 'resource_kind', 'workspace',
        'endpoint', 'requested_job', 'progress_requirements', 'completion_keys',
        'initial_context', 'inventory_snapshot', 'constraints'}
    if not required <= set(value) or set(value) - required - {
            'launch_instructions', 'resource_id', 'scientific_manifest'}:
        raise ValueError('invalid_practical_assignment')
    if 'resource_id' not in value:
        raise ValueError('practical_assignment_resource_id_required')
    if not _text(value['resource_id']):
        raise ValueError('invalid_practical_resource_id')
    if 'launch_instructions' in value:
        value['launch_instructions'] = validate_selection(value['launch_instructions'])
    if (value['version'] != ASSIGNMENT_VERSION or not _text(value['assignment_id'])
            or value['resource_kind'] not in {'local', 'hpc'}
            or value['endpoint'] not in {'usable_handoff', 'completed_job_outputs'}):
        raise ValueError('invalid_practical_assignment')
    _path(value['workspace'])
    job = _object(value['requested_job'], code='invalid_practical_job')
    if 'scientific_manifest' in value:
        manifest = _object(value['scientific_manifest'], {'path', 'sha256', 'size_bytes', 'format'})
        _path(manifest['path'])
        _sha(manifest['sha256'])
        if (type(manifest['size_bytes']) is not int or manifest['size_bytes'] < 0
                or value['resource_kind'] != 'hpc'
                or not PurePosixPath(manifest['path']).is_relative_to(value['workspace'])
                or not any(key in job and manifest['format'] == key + '_run_plan'
                    for key in ('native_blast_database', 'native_blast_standard_database'))):
            raise ValueError('native_database_scientific_manifest_invalid')
    if 'native_blast_utility' in job:
        from function_library.forms.native_blast_utility_contracts import validate_native_blast_utility_requested_job
        job = validate_native_blast_utility_requested_job(job)
        if value['resource_kind'] != 'local':
            raise ValueError('native_blast_utility_local_resource_required')
    elif 'native_blast_masking' in job:
        from function_library.forms.native_blast_masking_contracts import validate_native_blast_masking_requested_job
        job = validate_native_blast_masking_requested_job(job)
        if value['resource_kind'] != 'local':
            raise ValueError('native_blast_masking_local_resource_required')
    elif 'native_blast_standard_database' in job:
        from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts import (
            validate_standard_blast_database_requested_job,
        )
        job = validate_standard_blast_database_requested_job(job)
        if value['resource_kind'] != 'hpc':
            raise ValueError('native_blast_standard_database_hpc_resource_required')
    elif 'native_blast_database' in job:
        from function_library.forms.native_blast_database_contracts import validate_native_blast_database_requested_job
        job = validate_native_blast_database_requested_job(job)
        if value['resource_kind'] != 'hpc':
            raise ValueError('native_blast_database_hpc_resource_required')
    elif 'native_blast' in job:
        from function_library.forms.native_blast_contracts import validate_native_blast_requested_job
        job = validate_native_blast_requested_job(job)
        if value['resource_kind'] != 'local':
            raise ValueError('native_blast_resource_binding_unfinished:' + value['resource_kind'])
    elif 'native_hmmer' in job:
        from function_library.forms.native_hmmer_contracts import validate_native_hmmer_requested_job
        job = validate_native_hmmer_requested_job(job)
    elif 'native_hmmer_preparation' in job:
        from function_library.forms.native_hmmer_preparation_contracts import (
            validate_native_hmmer_preparation_requested_job,
        )
        job = validate_native_hmmer_preparation_requested_job(job)
        if value['resource_kind'] != 'local':
            raise ValueError('native_hmmer_preparation_resource_binding_unfinished:' + value['resource_kind'])
    elif set(job) != {'argv', 'environment'}:
        raise ValueError('invalid_practical_job')
    _strings(job['argv'], nonempty=True)
    _environment(job['environment'])
    value['initial_context'] = validate_context(value['initial_context'], workspace=value['workspace'])
    if value['initial_context']['revision'] != 0:
        raise ValueError('practical_initial_context_requires_revision_zero')
    _object(value['inventory_snapshot'], code='invalid_practical_inventory_snapshot')
    _object(value['constraints'], code='invalid_practical_constraints')
    if not isinstance(value['progress_requirements'], list):
        raise ValueError('invalid_practical_requirements')
    keys = set()
    requirements = []
    for raw in value['progress_requirements']:
        requirement = _object(raw, {'key', 'credit', 'predicate'}, code='invalid_practical_requirement')
        credit = requirement['credit']
        try:
            valid_credit = type(credit) in (int, float) and math.isfinite(credit) and credit >= 0
        except OverflowError:
            valid_credit = False
        if (not _text(requirement['key']) or requirement['key'] in keys
                or not valid_credit):
            raise ValueError('invalid_practical_requirement')
        requirement['predicate'] = validate_predicate(requirement['predicate'])
        keys.add(requirement['key'])
        requirements.append(requirement)
    value['progress_requirements'] = requirements
    completion = _strings(value['completion_keys'], nonempty=True, unique=True)
    if not set(completion) <= keys:
        raise ValueError('unknown_practical_completion_key')
    endpoint_kind = ('requested_job_handoff' if value['endpoint'] == 'usable_handoff'
        else 'requested_job_outputs')
    if not any(item['key'] in completion and item['predicate']['kind'] == endpoint_kind
            for item in requirements):
        raise ValueError('practical_completion_requires_requested_job_endpoint')
    # Overflow in the total is invalid even when every individual credit is finite.
    try:
        total = math.fsum(item['credit'] for item in requirements)
    except OverflowError as error:
        raise ValueError('nonfinite_practical_credit_total') from error
    if not math.isfinite(total):
        raise ValueError('nonfinite_practical_credit_total')
    return value


def validate_outcome(value):
    """Qualify the closed factual subrecord of an otherwise operation-owned outcome."""
    value = _object(value, code='invalid_practical_outcome')
    facts = _object(value.get('facts', {}), code='invalid_practical_outcome_facts')
    if set(facts) - {'paths', 'command', 'requested_job'}:
        raise ValueError('invalid_practical_outcome_facts')
    paths = facts.get('paths', [])
    if not isinstance(paths, list):
        raise ValueError('invalid_practical_path_facts')
    seen = set()
    for path in paths:
        _object(path, {'path', 'exists', 'object_type', 'sha256'}, code='invalid_practical_path_fact')
        _path(path['path'])
        if (path['path'] in seen or type(path['exists']) is not bool
                or path['object_type'] not in {'file', 'directory', 'other', 'missing'}
                or path['exists'] != (path['object_type'] != 'missing')):
            raise ValueError('invalid_practical_path_fact')
        seen.add(path['path'])
        if path['sha256'] is not None:
            _sha(path['sha256'])
            if not path['exists'] or path['object_type'] != 'file':
                raise ValueError('invalid_practical_path_fact')
    for name in ('command', 'requested_job'):
        if name not in facts:
            continue
        fields = {'argv', 'environment', 'returncode', 'execution_id'}
        if name == 'requested_job':
            fields |= {'requested_job_sha256', 'resource_kind', 'status', 'output_paths', 'handoff'}
        item = _object(facts[name], fields, code='invalid_practical_' + name + '_fact')
        _strings(item['argv'], nonempty=True)
        _environment(item['environment'])
        if not _text(item['execution_id']) or item['returncode'] is not None and type(item['returncode']) is not int:
            raise ValueError('invalid_practical_' + name + '_fact')
        if name == 'requested_job':
            _sha(item['requested_job_sha256'])
            if (item['resource_kind'] not in {'local', 'hpc'}
                    or item['status'] not in {'submitted', 'running', 'completed', 'failed', 'unknown'}):
                raise ValueError('invalid_practical_requested_job_fact')
            if item['status'] == 'completed' and item['returncode'] is None:
                raise ValueError('completed_practical_job_requires_returncode')
            for path in _strings(item['output_paths'], unique=True):
                _path(path)
            if item['handoff'] is not None:
                handoff = _object(item['handoff'], {'execution_id', 'monitor_operation', 'results_operation'},
                    code='invalid_practical_job_handoff')
                if (any(not _text(part) for part in handoff.values())
                        or handoff['execution_id'] != item['execution_id']):
                    raise ValueError('invalid_practical_job_handoff')
    if 'evidence_refs' in value:
        _strings(value['evidence_refs'], unique=True)
    detail = value.get('native_outcome')
    if isinstance(detail, dict) and 'native_blast_utility_validation' in detail:
        _validate_utility_validation(detail)
    value['facts'] = facts
    return value


def _validate_utility_validation(detail):
    """Check saved executor evidence, without rereading files or running work."""
    from function_library.forms.native_blast_utility_contracts import (
        validate_native_blast_utility_bundle,
        validate_native_blast_utility_plan,
    )
    plan = validate_native_blast_utility_plan(detail.get('native_blast_utility_plan'))
    owner = plan['identity']
    if (detail.get('attempt_id') != owner['attempt_id']
            or detail.get('attempt_operation_key') != owner['operation_key']):
        raise ValueError('native_blast_utility_validation_attempt_conflict')
    record = _object(detail['native_blast_utility_validation'], {
        'version', 'bundle', 'bundle_sha256', 'files_validated', 'failure_code'},
        code='native_blast_utility_validation_invalid')
    if (record['version'] != 'native_blast_utility_validation'
            or type(record['files_validated']) is not bool
            or record['failure_code'] not in {None, 'sealed_bundle_unavailable',
                'original_bundle_invalid', 'original_bundle_files_invalid'}):
        raise ValueError('native_blast_utility_validation_invalid')
    if record['bundle'] is None:
        if (record['bundle_sha256'] is not None or record['files_validated']
                or record['failure_code'] not in {'sealed_bundle_unavailable', 'original_bundle_invalid'}):
            raise ValueError('native_blast_utility_validation_invalid')
    else:
        bundle = validate_native_blast_utility_bundle(record['bundle'], plan)
        if (record['bundle_sha256'] != digest(bundle)
                or record['failure_code'] != (None if record['files_validated']
                    else 'original_bundle_files_invalid')):
            raise ValueError('native_blast_utility_validation_invalid')
    return plan, record


def _utility_completed_outputs(assignment, outcome, job):
    """Return actual sealed file paths only when the original utility succeeded."""
    detail = outcome.get('native_outcome') or {}
    if 'native_blast_utility_validation' not in detail:
        return None
    plan, record = _validate_utility_validation(detail)
    owner, bundle = plan['identity'], record['bundle']
    native = detail.get('observation', detail)
    if (plan['requested_job'] != assignment['requested_job']
            or owner['resource_id'] != assignment['resource_id']
            or owner['requested_job_sha256'] != job['requested_job_sha256']
            or owner['execution_id'] != job['execution_id']
            or native.get('metadata', {}).get('policy') != plan['policy']
            or not native.get('terminal') or native.get('metadata', {}).get('native_returncode') != 0
            or not record['files_validated'] or bundle is None
            or not bundle['started'] or bundle['returncode'] != 0
            or not bundle['writer_closed'] or not bundle['inventory_complete'] or bundle['failures']):
        return None
    root = PurePosixPath(plan['attempt_directory'])
    return {str(root / 'bundle.json'), *(str(root / row['relative_path'])
        for row in bundle['artifacts'] if row['sha256'] is not None and row['completeness'] == 'complete')}


def terminal_job_matches(assignment, outcome):
    """Qualify an actual scheduler submission/observation, not a worker plan.

    The immutable selected command receipt owns these facts. Its captured
    script and scheduler event bind the native job to the original assignment;
    qsub's actual argv is not the scientific program's argv.
    """
    if assignment['resource_kind'] == 'local':
        from function_library.findings.sequence_homology_evidence_terminal_scientific_evidence import (
            terminal_local_job_matches,
        )
        return terminal_local_job_matches(assignment, outcome)
    job = outcome.get('facts', {}).get('requested_job')
    command = outcome.get('facts', {}).get('command')
    detail = outcome.get('native_outcome') or {}
    actual = detail.get('actual_job')
    executed = detail.get('execution_command')
    if (assignment['resource_kind'] != 'hpc' or not isinstance(job, dict)
            or not isinstance(command, dict) or not isinstance(actual, dict)
            or not isinstance(executed, dict)):
        return False
    script = actual.get('script')
    if not isinstance(script, dict):
        return False
    path = PurePosixPath(script.get('path', ''))
    sha = script.get('sha256')
    if (not path.is_absolute() or '..' in path.parts
            or not path.is_relative_to(assignment['workspace'])
            or not isinstance(sha, str) or len(sha) != 64
            or any(char not in '0123456789abcdef' for char in sha)
            or type(script.get('bytes')) is not int or script['bytes'] < 0):
        return False
    arguments = {key: executed.get(key) for key in ('cmd', 'workdir', 'env')}
    events = detail.get('scheduler_events')
    return bool(isinstance(events, list)
        and executed.get('command_sha256') == digest(arguments)
        and executed.get('intent_path') == command.get('execution_id')
        and command.get('argv') == (executed.get('cmd') if isinstance(executed.get('cmd'), list)
            else ['/bin/bash', '-c', executed.get('cmd')])
        and command.get('environment') == executed.get('env')
        and command.get('returncode') == executed.get('returncode')
        and actual.get('assignment_sha256') == digest(assignment)
        and actual.get('requested_job_sha256') == digest(assignment['requested_job'])
        and job.get('requested_job_sha256') == actual.get('requested_job_sha256')
        and job.get('resource_kind') == 'hpc'
        and job.get('execution_id') == actual.get('job_id')
        and job.get('argv') == actual.get('argv')
        and job.get('environment') == actual.get('environment')
        and job.get('status') == actual.get('status')
        and job.get('returncode') == actual.get('returncode')
        and job.get('handoff') == {'execution_id': actual.get('job_id'),
            'monitor_operation': 'exec_command', 'results_operation': 'exec_command'}
        and any(isinstance(event, dict)
            and event.get('command_intent') == executed.get('intent_path')
            and event.get('native_job') == actual
            and event.get('returncode') == 0
            for event in events))


def _job_matches(assignment, job, tool_name, outcome):
    if tool_name == 'exec_command':
        return terminal_job_matches(assignment, outcome)
    return bool(job is not None and tool_name in JOB_TOOLS
        and job['requested_job_sha256'] == digest(assignment['requested_job'])
        and job['argv'] == assignment['requested_job']['argv']
        and job['environment'] == assignment['requested_job']['environment']
        and job['resource_kind'] == assignment['resource_kind'])


def assess_validations(assignment, outcome, context, *, checked_at=None, tool_name=None):
    """Assess original requirements actually observed by this action, without I/O.

    Absence of a fact is not a negative observation. Context is always supplied;
    paths and native outcomes qualify only the requirements they actually test.
    """
    assignment = validate_assignment(assignment)
    outcome = validate_outcome(outcome)
    context = validate_context(context, workspace=assignment['workspace'])
    checked_at = checked_at or datetime.now(timezone.utc).isoformat()
    timestamp(checked_at)
    facts = outcome['facts']
    paths = {item['path']: item for item in facts.get('paths', [])}
    values = []
    for requirement in assignment['progress_requirements']:
        predicate = requirement['predicate']
        kind = predicate['kind']
        source, observed, satisfied = 'outcome', None, False
        if kind == 'context_cwd':
            source, observed = 'context', {'cwd': context['cwd']}
            satisfied = context['cwd'] == predicate['path']
        elif kind == 'context_environment':
            source = 'context'
            observed = {'name': predicate['name'], 'value': context['environment'].get(predicate['name'])}
            satisfied = observed['value'] == predicate['value']
        elif kind in {'path_exists', 'file_sha256'}:
            observed = paths.get(predicate['path'])
            if observed is None:
                continue
            if observed is not None and observed['exists']:
                satisfied = (observed['object_type'] == predicate['object_type'] if kind == 'path_exists'
                    else observed['object_type'] == 'file' and observed['sha256'] == predicate['sha256'])
        elif kind == 'command_exit':
            observed = facts.get('command')
            if observed is None or observed['argv'] != predicate['argv']:
                continue
            satisfied = bool(observed is not None and observed['argv'] == predicate['argv']
                and observed['returncode'] == predicate['returncode'])
        elif kind == 'requested_job_handoff':
            observed = facts.get('requested_job')
            if observed is None:
                continue
            satisfied = (_job_matches(assignment, observed, tool_name, outcome)
                and observed['status'] in {'submitted', 'running', 'completed'}
                and observed['handoff'] is not None)
            if 'native_blast_utility' in assignment['requested_job'] and observed['status'] == 'completed':
                satisfied = satisfied and _utility_completed_outputs(assignment, outcome, observed) is not None
        elif kind == 'requested_job_outputs':
            job = facts.get('requested_job')
            if job is None:
                continue
            requested_paths = predicate['output_paths']
            selected_paths = [paths.get(path) for path in requested_paths]
            observed = {'requested_job': job, 'paths': selected_paths}
            satisfied = (_job_matches(assignment, job, tool_name, outcome)
                and job['status'] == 'completed' and job['returncode'] == 0
                and set(requested_paths) <= set(job['output_paths'])
                and all(path is not None and path['exists'] and path['object_type'] == 'file'
                    for path in selected_paths))
            if 'native_blast_utility' in assignment['requested_job']:
                qualified = _utility_completed_outputs(assignment, outcome, job)
                satisfied = satisfied and qualified is not None and set(predicate['output_paths']) <= qualified
                observed['native_blast_utility_validation'] = deepcopy(
                    (outcome.get('native_outcome') or {}).get('native_blast_utility_validation'))
        values.append({'key': requirement['key'], 'satisfied': bool(satisfied),
            'predicate': deepcopy(predicate), 'evidence_refs': list(outcome.get('evidence_refs', [])),
            'evidence': {'source': source, 'value': deepcopy(observed)}, 'checked_at': checked_at})
    return values


def validate_validations(value, assignment, outcome, context, *, tool_name=None):
    """Check supplied assessments against exact actual facts, preserving their times."""
    if not isinstance(value, list):
        raise ValueError('invalid_practical_validations')
    expected = {item['key']: item for item in assess_validations(assignment, outcome, context,
        checked_at='1970-01-01T00:00:00+00:00', tool_name=tool_name)}
    result, seen = [], set()
    for raw in value:
        item = validate_validation(raw)
        if item['key'] not in expected or item['key'] in seen:
            raise ValueError('invalid_practical_validation')
        timestamp(item['checked_at'])
        compare = {**item, 'checked_at': expected[item['key']]['checked_at']}
        if canonical(compare) != canonical(expected[item['key']]):
            raise ValueError('practical_validation_does_not_match_actual_facts')
        seen.add(item['key'])
        result.append(item)
    if seen != set(expected):
        raise ValueError('practical_validation_assessment_missing')
    return result


def validate_validation(value):
    """Check closed validation shape; source qualification also needs the action."""
    value = _object(value, {'key', 'satisfied', 'predicate', 'evidence_refs', 'evidence', 'checked_at'},
        code='invalid_practical_validation')
    if not _text(value['key']) or type(value['satisfied']) is not bool:
        raise ValueError('invalid_practical_validation')
    validate_predicate(value['predicate'])
    _strings(value['evidence_refs'], unique=True)
    evidence = _object(value['evidence'], {'source', 'value'}, code='invalid_practical_validation_evidence')
    if evidence['source'] not in {'context', 'outcome'}:
        raise ValueError('invalid_practical_validation_evidence')
    timestamp(value['checked_at'])
    return value


def validate_receipt(value):
    value = _object(value, RECEIPT_FIELDS, code='invalid_practical_action_receipt')
    if value['version'] != RECEIPT_VERSION:
        raise ValueError('invalid_practical_action_receipt')
    for key in ('run_id', 'episode_id', 'operation_key', 'tool_name'):
        if not _text(value[key]):
            raise ValueError('invalid_practical_action_receipt')
    _sha(value['assignment_sha256'])
    _object(value['arguments'])
    validate_context(value['context_before'])
    validate_context(value['context_after'])
    validate_outcome(value['outcome'])
    if timestamp(value['finished_at']) < timestamp(value['started_at']):
        raise ValueError('invalid_practical_action_receipt_time_order')
    if not isinstance(value['validations'], list):
        raise ValueError('invalid_practical_validations')
    seen = set()
    for item in value['validations']:
        validate_validation(item)
        if item['key'] in seen:
            raise ValueError('duplicate_practical_validation_key')
        seen.add(item['key'])
    return value


def validate_completion_proof(value):
    value = _object(value, COMPLETION_FIELDS, code='invalid_practical_completion_proof')
    if value['version'] != COMPLETION_VERSION or value['endpoint'] not in {
            'usable_handoff', 'completed_job_outputs'}:
        raise ValueError('invalid_practical_completion_proof')
    for key in ('run_id', 'episode_id', 'operation_key'):
        if not _text(value[key]):
            raise ValueError('invalid_practical_completion_proof')
    _sha(value['assignment_sha256'])
    _sha(value['receipt_sha256'])
    _strings(value['validation_keys'], nonempty=True, unique=True)
    return value


__all__ = ['ASSIGNMENT_VERSION', 'RECEIPT_VERSION', 'COMPLETION_VERSION', 'JOB_TOOLS',
    'ASSIGNMENT_SCHEMA', 'CONTEXT_SCHEMA', 'REQUESTED_JOB_SCHEMA', 'GENERIC_REQUESTED_JOB_SCHEMA', 'PREDICATE_SCHEMA',
    'REQUIREMENT_SCHEMA', 'VALIDATION_SCHEMA', 'RECEIPT_SCHEMA', 'COMPLETION_PROOF_SCHEMA',
    'canonical', 'digest', 'terminal_job_matches', 'validate_assignment', 'validate_context', 'validate_predicate',
    'validate_outcome', 'assess_validations', 'validate_validations', 'validate_receipt',
    'validate_validation', 'validate_completion_proof']
