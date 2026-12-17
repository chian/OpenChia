"""The run's one model provider: the standard ``model_provider`` collaborator.

``ModelProvider`` offers exactly the interface the generic runner checks
(``episode_runtime/collaborators.py``)::

    async complete(episode_id, role, instructions, context, output_schema) -> response

Each call sends ``instructions`` as the conversation's developer instructions,
``context`` as one JSON text input and ``output_schema`` as the strict output
schema, and returns the parsed structured response. It renders no episode
prompt: every binding builds its own instructions and context.

The model endpoint is set by the ``[models]`` table of the packaged ``defaults.toml``, or an equivalent mapping
supplied by the caller. Its ``connection`` table names one of two endpoints:

- a service with the Responses API, called directly (``_ResponsesService``): ``connection.endpoint``, the address the
  route ``/responses`` is appended to, and ``connection.token_command``, the argv of a command that prints the bearer
  token of the call (the token is used in the request header only and written nowhere);
- the Codex app-server over stdio (``_AppServer``; JSON-RPC, one JSON message per line): ``connection.command``, the
  app-server argv, e.g. ``["codex", "app-server", "--stdio"]``, and optionally ``connection.authentication``:
  ``{mode = "chatgpt_oauth", account_sha256 = <64 hex>, workspace_label = <str>}``; when present the
  server's provider route and signed-in ChatGPT account are verified before
  any inference, and API-key variables are removed from its environment.

Beside the connection, one table per role (``FAST``, ``REASONING``): ``{model, reasoning_effort}``;
the ``role`` argument of ``complete`` names one of them.

``models.routing`` maps the name of a use to a role: a caller that names a use
is answered by that role's model, so the uses that should not share a setting are
set apart there; a caller that names a role is answered by it.

A call of the service is one request of its Responses route. A call of the app-server starts its own app-server
process inside the caller's workflow budget (``one_workflow.sh``), opens one ephemeral thread, runs one turn
and retires the process. Calls are serialized: one model call at a time.
Any failure raises ``ModelCallError``, except a failure on the provider's side (below), which is tried again;
nothing is substituted by another model.

Failures on the provider's side, tried again with the same request until one succeeds (no count cap, no time
limit); the service failed, not the request:

- the transport broke: the app-server's output closed (``model_transport_closed``) or its input pipe broke;
  the service process went away;
- the turn ended with status ``failed`` and ``codexErrorInfo`` ``serverOverloaded``, ``internalServerError``,
  ``rateLimitExceeded``, ``flexUnavailable`` or ``policyCapacityUnavailable`` (the service is busy, broken or short
  of capacity and may be fine later), ``httpConnectionFailed``, ``responseStreamConnectionFailed``,
  ``responseStreamDisconnected`` or ``responseTooManyFailedAttempts`` (the connection to the service failed or
  dropped), or ``other`` (the service's own failure with no class, e.g. 'workspace routing discovery failed'),
  except that the output-length stop (``provider_output_incomplete``) is the request's own and is not tried again;
- of the service called directly: the request did not reach it or its answer did not arrive
  (``model_service_unreachable``), or it answered with status 429 or 500 and above, or its gateway answered
  ``internal_endpoint_error`` under any status (the endpoint behind the gateway is down; ALCF's is, for about ten
  minutes here and there, and the gateway passes on the endpoint's own status, a 404 among them).

Everything else fails as before because the request, the account or the setup is the cause and waiting does not
change it: a turn status other than ``completed``/``failed``; ``contextWindowExceeded``, ``badRequest``,
``modelNotFound``, ``cyberPolicy``, ``misalignmentPolicyViolation``, ``tooManyDenials``, ``unauthorized``,
``usageLimitExceeded``, ``sessionBudgetExceeded``, ``threadRollbackFailed``, ``sandboxError``,
``activeTurnNotSteerable`` or a ``codexErrorInfo`` not named above; a JSON-RPC error answer; a model or reasoning
effort mismatch; an action the model attempted; no final message; a response that is not a JSON object; of the
service called directly, a token command that failed and any other status.

Spacing: the wait before try n+1 is 10 s doubled after each failure, up to 300 s, then 300 s between tries. Each
try has its own directory ``attempt-NNN`` inside the call directory, holding its transport events and stderr (the
app-server) or the service's answer as received (``service-response.txt``) and, when
it failed, its ``error.json``; the call is one call of the journal, whatever the number of tries.
"""
from __future__ import annotations

import asyncio
import base64
from collections.abc import Mapping
from contextlib import closing
from datetime import datetime, timezone
from functools import partial
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import shutil
import signal
import sqlite3
import tomllib
from urllib.parse import urlsplit

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
import requests

from function_library.gene_annotation_episode.boundary_validation import ModelOutputError, parse_json_value


class ModelCallError(RuntimeError):
    """A model call failed; ``diagnostic`` carries the provider's own cause record when it gave one."""

    def __init__(self, *args, diagnostic=None, provider_side=False):
        super().__init__(*args)
        self.diagnostic = diagnostic
        self.provider_side = provider_side


class ModelProviderConfigError(ValueError):
    """The supplied model configuration does not have the required form."""


# The model reasons only; the workflow executes every action.
_BASE_INSTRUCTIONS = ('You are a reasoning component. Return the requested structured data. Do not run commands, '
                      'read files, call tools, or delegate. The caller executes every action.')
_NATIVE_TOOLS_DISABLED = {
    'features.shell_tool': False, 'features.multi_agent': False, 'features.apps': False, 'features.plugins': False,
    'features.browser_use': False, 'features.computer_use': False, 'features.image_generation': False,
    'features.view_image': False, 'features.sleep_tool': False, 'features.skip_host_skill_discovery': True,
    'features.memories': False, 'features.external_agent_memory_import': False,
    'features.daemon_auto_start': False, 'web_search': 'disabled',
    'mcp_servers.openaiDeveloperDocs.enabled': False}
_CONVERSATION_ITEMS = frozenset({'userMessage', 'agentMessage', 'reasoning', 'contextCompaction'})
_CREDENTIAL_VARIABLES = ('OPENAI_API_KEY', 'CODEX_API_KEY', 'CODEX_ACCESS_TOKEN', 'OPENAI_BASE_URL', 'OPENAI_ORG_ID',
                         'OPENAI_ORGANIZATION', 'OPENAI_PROJECT', 'OPENAI_PROJECT_ID')
_CREDENTIAL_HEADERS = frozenset({'authorization', 'chatgpt-account-id', 'openai-organization', 'openai-project',
                                 'x-api-key'})
_ROUTING_KEY = 'routing'
_PROVIDER_SIDE_ERROR_INFO = frozenset({
    'serverOverloaded', 'internalServerError', 'rateLimitExceeded', 'flexUnavailable', 'policyCapacityUnavailable',
    'httpConnectionFailed', 'responseStreamConnectionFailed', 'responseStreamDisconnected',
    'responseTooManyFailedAttempts', 'other'})
_FIRST_WAIT_SECONDS = 10
_LONGEST_WAIT_SECONDS = 300


def default_config_path():
    """The packaged configuration file holding the ``[models]`` table."""
    return Path(__file__).with_name('defaults.toml')


def load_config(path=None):
    """The ``[models]`` table of ``path`` (the packaged ``defaults.toml`` when not given)."""
    return tomllib.loads(Path(default_config_path() if path is None else path).read_text())['models']


def _non_empty_text(value):
    return isinstance(value, str) and bool(value.strip())


def _authentication_policy(connection):
    if 'authentication' not in connection:
        return None
    value = connection['authentication']
    if (not isinstance(value, Mapping) or set(value) - {'mode', 'account_sha256', 'workspace_label'}
            or value.get('mode') != 'chatgpt_oauth'
            or not isinstance(value.get('account_sha256'), str)
            or not re.fullmatch(r'[0-9a-f]{64}', value['account_sha256'])
            or not isinstance(value.get('workspace_label', ''), str)):
        raise ModelProviderConfigError('invalid_model_oauth_account_policy')
    return dict(value)


def _is_codex_app_server(command):
    return Path(command[0]).name in {'codex', 'codex.exe'} and 'app-server' in command


def _argv(value):
    return isinstance(value, (list, tuple)) and bool(value) and all(_non_empty_text(part) for part in value)


def _parse_connection(connection):
    """The endpoint the ``connection`` table names, as what opens one call of it in a directory: the service with the
    Responses API (``endpoint``, ``token_command``) or the Codex app-server (``command``, optional
    ``authentication``)."""
    if not isinstance(connection, Mapping):
        raise ModelProviderConfigError('model_config_connection_invalid')
    if set(connection) == {'endpoint', 'token_command'}:
        if not _non_empty_text(connection['endpoint']) or not _argv(connection['token_command']):
            raise ModelProviderConfigError('model_config_connection_service_invalid')
        return partial(_ResponsesService, connection['endpoint'], tuple(connection['token_command']))
    if set(connection) - {'command', 'authentication'}:
        raise ModelProviderConfigError('model_config_connection_invalid')
    command = connection.get('command')
    if not _argv(command):
        raise ModelProviderConfigError('model_config_connection_command_invalid')
    command = tuple(command)
    if not _is_codex_app_server(command):
        raise ModelProviderConfigError('model_config_connection_must_be_codex_app_server')
    return partial(_AppServer, command, _authentication_policy(connection))


def _parse_config(config):
    if not isinstance(config, Mapping):
        raise ModelProviderConfigError('model_config_must_be_a_mapping')
    endpoint = _parse_connection(config.get('connection'))
    roles = {}
    for name, table in config.items():
        if name in ('connection', _ROUTING_KEY):
            continue
        if (not isinstance(table, Mapping) or set(table) != {'model', 'reasoning_effort'}
                or not _non_empty_text(table['model']) or not _non_empty_text(table['reasoning_effort'])):
            raise ModelProviderConfigError('model_config_role_invalid:' + str(name))
        roles[name] = (table['model'], table['reasoning_effort'])
    if not roles:
        raise ModelProviderConfigError('model_config_has_no_roles')
    routing = config.get(_ROUTING_KEY, {})
    if (not isinstance(routing, Mapping)
            or any(not _non_empty_text(use) or role not in roles for use, role in routing.items())):
        raise ModelProviderConfigError('model_config_routing_invalid')
    return endpoint, roles, dict(routing)


def _official_endpoint(value, hosts):
    if value is None:
        return True
    try:
        url = urlsplit(value)
        return (url.scheme == 'https' and url.hostname in hosts and url.port in (None, 443)
                and url.username is None and url.password is None and not url.query and not url.fragment)
    except (TypeError, ValueError):
        return False


_ANSWER_FORMAT = ('Answer format. Answer with one JSON object and nothing else: no words before or after it. The object '
                  'is written below as it must look. What is in quotes, and each number, is written exactly as shown. '
                  '| separates alternatives: take exactly one of them. <...> stands for a value you write. [x, ...] is '
                  'a list of items like x. /* ... */ beside a value is a note that says what the value is: no note is '
                  'part of the answer. Every field shown is required, and no other field is allowed.\n\n')


def _as_the_answer_looks(schema, indent=''):
    """``schema`` written as its answer looks: JSON punctuation, every allowed value shown, ``|`` between
    alternatives, the form's own description of a value as a note beside it. A keyword this does not write is an
    error, so nothing of a form is left out of what the model reads."""
    schema = dict(schema)
    description = schema.pop('description', None)
    if 'anyOf' in schema:
        text = ''.join(f'\n{indent}  | ' + _as_the_answer_looks(alternative, indent + '    ')
                       for alternative in schema.pop('anyOf'))
    elif 'enum' in schema:
        schema.pop('type', None)
        schema.pop('minLength', None)  # the listed values are all that is allowed
        text = ' | '.join(json.dumps(value) for value in schema.pop('enum'))
    else:
        kind = schema.pop('type')
        if kind == 'object':
            properties = schema.pop('properties')
            if schema.pop('additionalProperties') is not False or set(schema.pop('required')) != set(properties):
                raise ValueError('answer_form_object_must_require_every_field_and_allow_no_other')
            written = {name: _as_the_answer_looks(value, indent) for name, value in properties.items()}
            text = '{' + ', '.join(json.dumps(name) + ':' + (value if value.startswith('\n') else ' ' + value)
                                   for name, value in written.items())
            text += (f'\n{indent}' if '\n' in text else '') + '}'
        elif kind == 'array':
            least, items = schema.pop('minItems', 0), schema.pop('items')
            item = _as_the_answer_looks(items, indent)
            text = ('[' + (f'({item})' if len(items.get('enum', ())) > 1 else item) + ', ...] '
                    + (f'({least} or more items)' if least else '(any number of items)'))
        elif kind == 'string':
            least, most = schema.pop('minLength', 0), schema.pop('maxLength', None)
            text = ('<text' + (', not empty' if least == 1 else '')
                    + ('' if most is None else f', {most} characters or less') + '>')
        elif kind in ('integer', 'number'):
            least, most = schema.pop('minimum', None), schema.pop('maximum', None)
            over, under = schema.pop('exclusiveMinimum', None), schema.pop('exclusiveMaximum', None)
            text = (f'<{kind}' + (f', from {least} to {most}' if None not in (least, most) else
                                  '' if least is None else f', {least} or more')
                    + (f', {most} or less' if least is None and most is not None else '')
                    + ('' if over is None else f', more than {over}')
                    + ('' if under is None else f', less than {under}') + '>')
        elif kind == 'boolean':
            text = 'true | false'
        elif kind == 'null':
            text = 'null'
        else:
            raise ValueError(f'answer_form_type_not_written: {kind}')
    if schema:
        raise ValueError(f'answer_form_keyword_not_written: {sorted(schema)}')
    if description is not None:
        # alternatives start on a line of their own, so their note goes before them; any other value has it after
        text = f' /* {description} */' + text if text.startswith('\n') else text + f' /* {description} */'
    return text


class ModelProvider:
    """The standard ``model_provider`` collaborator over the Codex app-server.

    ``directory`` is created (it must not exist) and receives one subdirectory
    per call with its request, transport events, stderr and response or error.
    ``cwd`` is the working directory the model process is started in.
    """

    def __init__(self, config, directory, cwd):
        self._endpoint, self._roles, self._routing = _parse_config(config)
        self._config = json.loads(json.dumps(dict(config), allow_nan=False))
        self._directory = Path(directory)
        self._cwd = Path(cwd).resolve()
        if not self._cwd.is_dir():
            raise ModelProviderConfigError('model_provider_cwd_not_a_directory')
        self._directory.mkdir(parents=True, exist_ok=False)
        (self._directory / 'configuration.json').write_text(json.dumps(self._config, indent=2) + '\n')
        self._calls = 0

    @property
    def roles(self):
        """Role name -> ``{'model', 'reasoning_effort'}`` as configured."""
        return {name: {'model': model, 'reasoning_effort': effort} for name, (model, effort) in self._roles.items()}

    def _check_arguments(self, episode_id, role, instructions, context, output_schema):
        if not _non_empty_text(episode_id):
            raise ValueError('model_call_episode_id_required')
        if role not in self._roles:
            raise ValueError('model_call_unknown_role:' + str(role))
        if not _non_empty_text(instructions):
            raise ValueError('model_call_instructions_required')
        if not isinstance(context, Mapping):
            raise TypeError('model_call_context_must_be_a_mapping')
        if not isinstance(output_schema, Mapping) or output_schema.get('type') != 'object':
            raise ValueError('model_call_output_schema_must_describe_an_object')
        try:
            Draft202012Validator.check_schema(output_schema)
        except SchemaError as error:
            raise ValueError('model_call_output_schema_invalid: ' + error.message) from None
        try:
            context_text = json.dumps(context, allow_nan=False)
            schema = json.loads(json.dumps(output_schema, allow_nan=False))
        except (TypeError, ValueError) as error:
            raise ValueError('model_call_arguments_not_json: ' + str(error)) from None
        return context_text, schema

    async def complete(self, episode_id, role, instructions, context, output_schema):
        """Send ``instructions``, ``context`` and the strict ``output_schema``; return the parsed response. ``role``
        names a use of the ``routing`` table, which gives its role, or a role itself."""
        role = self._routing.get(role, role)
        context_text, schema = self._check_arguments(episode_id, role, instructions, context, output_schema)
        # Episodes in flight ask at the same time: a call takes its number and makes its directory before it waits
        # for anything, so each call has its own.
        self._calls += 1
        directory = self._directory / f'call-{self._calls:05}'
        directory.mkdir()
        model, effort = self._roles[role]
        # the model is told the answer form in words of our own: no service is relied on to show the form to it
        answer_format = _ANSWER_FORMAT + _as_the_answer_looks(schema)
        request = {'episode_id': episode_id, 'role': role, 'model': model, 'reasoning_effort': effort,
                   'instructions': instructions, 'context': json.loads(context_text),
                   'answer_format': answer_format, 'output_schema': schema,
                   'started_at': datetime.now(timezone.utc).isoformat()}
        (directory / 'request.json').write_text(json.dumps(request, indent=2) + '\n')
        try:
            attempt, wait = 0, _FIRST_WAIT_SECONDS
            while True:
                attempt += 1
                attempt_directory = directory / f'attempt-{attempt:03}'
                attempt_directory.mkdir()
                try:
                    async with self._endpoint(attempt_directory, self._cwd) as server:
                        text = await server.structured_turn(model, effort, instructions, context_text,
                                                            answer_format, schema)
                    break
                except BaseException as error:
                    (attempt_directory / 'error.json').write_text(json.dumps(
                        {'error': type(error).__name__, 'message': str(error),
                         'diagnostic': getattr(error, 'diagnostic', None),
                         'provider_side': getattr(error, 'provider_side', False),
                         'retry_after_seconds': wait if getattr(error, 'provider_side', False) else None},
                        indent=2) + '\n')
                    if not getattr(error, 'provider_side', False):
                        raise
                await asyncio.sleep(wait)
                wait = min(wait * 2, _LONGEST_WAIT_SECONDS)
            (directory / 'response.txt').write_text(text)
            try:
                response = parse_json_value(text)
            except ModelOutputError as error:
                raise ModelCallError('model_response_not_json: ' + str(error),
                                     diagnostic={'cause_code': error.category}) from None
            if not isinstance(response, dict):
                raise ModelCallError('model_response_not_an_object')
            (directory / 'response.json').write_text(json.dumps(response, indent=2) + '\n')
            return response
        except BaseException as error:
            (directory / 'error.json').write_text(json.dumps(
                {'error': type(error).__name__, 'message': str(error),
                 'diagnostic': getattr(error, 'diagnostic', None)}, indent=2) + '\n')
            raise


class _AppServer:
    """One Codex app-server process for one call, inside the caller's workflow budget."""

    def __init__(self, command, authentication, directory, cwd):
        self._command, self._authentication = command, authentication
        self._directory, self._cwd = directory, cwd
        self._process = self._stderr = self._stderr_reader = self._events = None
        self._pending = []
        self._request_id = 0

    def _launch_command(self):
        from function_library.gene_annotation_episode.workflow_budget import active_budget
        budget = active_budget()
        sqlite_home = (self._directory / 'sqlite').resolve()
        log_dir = (self._directory / 'logs').resolve()
        sqlite_home.mkdir(mode=0o700)
        log_dir.mkdir(mode=0o700)
        environment = dict(os.environ)
        environment['CODEX_SQLITE_HOME'] = str(sqlite_home)
        source = Path(os.environ.get('CODEX_SQLITE_HOME') or os.environ.get('CODEX_HOME')
                      or Path.home() / '.codex').expanduser().resolve()
        # A consistent read-only copy of the existing index, so the server does not rescan every rollout.
        for index in sorted(source.glob('state_*.sqlite')):
            with closing(sqlite3.connect(index.as_uri() + '?mode=ro', uri=True)) as reader:
                with closing(sqlite3.connect(sqlite_home / index.name)) as writer:
                    reader.backup(writer)
        options = ['-c', 'sqlite_home=' + json.dumps(str(sqlite_home)), '-c', 'log_dir=' + json.dumps(str(log_dir))]
        options += [part for key, value in _NATIVE_TOOLS_DISABLED.items() for part in ('-c', key + '=' + json.dumps(value))]
        if self._authentication is not None:
            for name in _CREDENTIAL_VARIABLES:
                environment.pop(name, None)
            options += ['-c', 'model_provider="openai"']
        command = [self._command[0], *options, *self._command[1:]]
        # The CPU quota leaves every host CPU in the affinity mask; native thread pools size from that mask.
        taskset = shutil.which('taskset')
        if taskset is None:
            raise ModelCallError('model_cpu_affinity_tool_unavailable')
        allowed = sorted(os.sched_getaffinity(0))
        count = max(1, budget['environment_bounds']['cpu_percent'] // 100)
        start = os.getpid() % len(allowed)
        cpus = (allowed[start:] + allowed[:start])[:count]
        return [taskset, '--cpu-list', ','.join(map(str, cpus)), *command], environment

    async def __aenter__(self):
        try:
            command, environment = self._launch_command()
            (self._directory / 'transport-launch.json').write_text(
                json.dumps({'command': command, 'cwd': str(self._cwd)}, indent=2) + '\n')
            self._stderr = (self._directory / 'transport-stderr.log').open('wb')
            self._events = (self._directory / 'events.jsonl').open('a')
            self._process = await asyncio.create_subprocess_exec(
                *command, cwd=self._cwd, env=environment, stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE, limit=16 * 1024 * 1024,
                start_new_session=True)
            self._stderr_reader = asyncio.create_task(self._capture_stderr())
            await self._rpc('initialize', {'clientInfo': {'name': 'gene_annotation_episode', 'version': '0.1.0'}})
            await self._send({'method': 'initialized', 'params': {}})
            if self._authentication is not None:
                verified = await self._verify_authentication()
                (self._directory / 'authentication.json').write_text(json.dumps(verified, indent=2) + '\n')
        except BaseException:
            await self._close()
            raise
        return self

    async def __aexit__(self, *exception):
        await self._close()

    async def _close(self):
        closing_task = asyncio.ensure_future(self._shutdown())
        cancelled = False
        while not closing_task.done():
            try:
                await asyncio.shield(closing_task)
            except asyncio.CancelledError:
                cancelled = True
        closing_task.result()
        if cancelled:
            raise asyncio.CancelledError

    async def _shutdown(self):
        if self._process is not None:
            if self._process.stdin is not None and not self._process.stdin.is_closing():
                self._process.stdin.close()
            try:
                os.killpg(self._process.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            await self._process.wait()
            try:
                os.killpg(self._process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        if self._stderr_reader is not None:
            await self._stderr_reader
        for handle in (self._stderr, self._events):
            if handle is not None:
                handle.close()

    async def _capture_stderr(self):
        while chunk := await self._process.stderr.read(8192):
            self._stderr.write(chunk)
            self._stderr.flush()

    async def _send(self, message):
        self._process.stdin.write((json.dumps(message, allow_nan=False) + '\n').encode())
        try:
            await self._process.stdin.drain()
        except (BrokenPipeError, ConnectionResetError):
            raise ModelCallError('model_transport_closed; see transport-stderr.log', provider_side=True) from None

    async def _read(self):
        line = await self._process.stdout.readline()
        if not line:
            raise ModelCallError('model_transport_closed; see transport-stderr.log', provider_side=True)
        message = json.loads(line)
        self._events.write(json.dumps(message) + '\n')
        self._events.flush()
        return message

    async def _rpc(self, method, params):
        self._request_id += 1
        identity = self._request_id
        await self._send({'id': identity, 'method': method, 'params': params})
        while True:
            message = await self._read()
            if message.get('id') == identity and 'method' not in message:
                if 'error' in message:
                    error = message['error']
                    data = error.get('data') if isinstance(error, Mapping) else None
                    diagnostic = None
                    if isinstance(data, Mapping) and data.get('input_error_code') == 'input_too_large':
                        diagnostic = {'cause_code': 'input_too_large'}
                        for reported, shown in (('actual_chars', 'input_chars'), ('max_chars', 'provider_max_chars')):
                            if type(data.get(reported)) is int and data[reported] >= 0:
                                diagnostic[shown] = data[reported]
                    raise ModelCallError(f'{method}: {error}', diagnostic=diagnostic)
                return message['result']
            self._pending.append(message)

    async def _verify_authentication(self):
        """Read the server's provider route and signed-in account; never retain its token."""
        config = (await self._rpc('config/read', {'includeLayers': False})).get('config') or {}
        provider = config.get('model_provider', config.get('modelProvider')) or 'openai'
        selected = (config.get('model_providers', config.get('modelProviders')) or {}).get('openai') or {}
        header_override = any(str(key).lower() in _CREDENTIAL_HEADERS for field in ('http_headers', 'env_http_headers')
                              for key in (selected.get(field) or {}))
        if (provider != 'openai' or header_override
                or not _official_endpoint(selected.get('base_url'), {'api.openai.com'})
                or not _official_endpoint(config.get('chatgpt_base_url'), {'chatgpt.com', 'chat.openai.com'})
                or any(selected.get(key) for key in ('env_key', 'experimental_bearer_token', 'auth', 'gateway_oauth'))):
            raise ModelCallError('model_oauth_provider_route_mismatch')
        account = (await self._rpc('account/read', {'refreshToken': False})).get('account') or {}
        if account.get('type') != 'chatgpt':
            raise ModelCallError('model_oauth_login_required')
        status = await self._rpc('getAuthStatus', {'includeToken': True, 'refreshToken': False})
        if status.get('authMethod') not in {'chatgpt', 'chatgptAuthTokens'}:
            raise ModelCallError('model_oauth_login_required')
        try:
            encoded = status['authToken'].split('.')[1]
            claims = json.loads(base64.urlsafe_b64decode(encoded + '=' * (-len(encoded) % 4)))
            account_id = claims['https://api.openai.com/auth']['chatgpt_account_id']
            if not isinstance(account_id, str) or not account_id:
                raise ValueError
        except (KeyError, IndexError, TypeError, ValueError):
            raise ModelCallError('model_oauth_account_identity_unavailable') from None
        actual = hashlib.sha256(account_id.encode()).hexdigest()
        if not hmac.compare_digest(actual, self._authentication['account_sha256']):
            raise ModelCallError('model_oauth_account_mismatch')
        return {'auth_mode': 'chatgpt_oauth', 'model_provider': provider, 'account_sha256': actual,
                'workspace_label': self._authentication.get('workspace_label'),
                'reported_workspace_name': account.get('workspaceName'), 'plan_type': account.get('planType'),
                'verified_before_inference': True}

    async def structured_turn(self, model, effort, instructions, context_text, answer_format, schema):
        """One ephemeral thread, one turn under ``schema``; the final agent message text."""
        started = await self._rpc('thread/start', {
            'model': model, 'cwd': str(self._cwd), 'ephemeral': True, 'approvalPolicy': 'never',
            'sandbox': 'read-only', 'config': {'model_reasoning_effort': effort, **_NATIVE_TOOLS_DISABLED},
            'baseInstructions': _BASE_INSTRUCTIONS, 'developerInstructions': instructions})
        if started.get('model') != model:
            raise ModelCallError(f"model_mismatch: requested {model}; server selected {started.get('model')}")
        if started.get('reasoningEffort') != effort:
            raise ModelCallError(f"reasoning_effort_mismatch: requested {effort}; "
                                 f"server selected {started.get('reasoningEffort')}")
        thread = started['thread']['id']
        turn = await self._rpc('turn/start', {'threadId': thread, 'model': model, 'effort': effort,
                                              'input': [{'type': 'text', 'text': context_text},
                                                        {'type': 'text', 'text': answer_format}],
                                              'outputSchema': schema})
        turn_id = turn['turn']['id']
        final_text = []
        while True:
            event = self._pending.pop(0) if self._pending else await self._read()
            params = event.get('params') or {}
            if params.get('threadId') != thread:
                continue
            if 'id' in event and 'method' in event:
                await self._send({'id': event['id'], 'error': {'code': -32601,
                                                               'message': 'Only structured reasoning is bound here'}})
                raise ModelCallError('model_side_request: ' + str(event['method']))
            if params.get('turnId', turn_id) != turn_id:
                continue
            method = event.get('method')
            if method in ('item/started', 'item/completed'):
                item = params.get('item') or {}
                kind = item.get('type')
                if kind not in _CONVERSATION_ITEMS:
                    await self._rpc('turn/interrupt', {'threadId': thread, 'turnId': turn_id})
                    raise ModelCallError('model_attempted_action: ' + str(kind))
                if kind == 'agentMessage' and method == 'item/completed' and item.get('phase') != 'commentary':
                    final_text.append(item.get('text', ''))
            elif method == 'turn/completed' and params['turn']['id'] == turn_id:
                completed = params['turn']
                if completed['status'] != 'completed':
                    error = completed.get('error')
                    diagnostic = ({'cause_code': 'provider_output_incomplete'} if isinstance(error, Mapping)
                                  and error.get('message') == 'Incomplete response returned, reason: max_output_tokens'
                                  else None)
                    info = error.get('codexErrorInfo') if isinstance(error, Mapping) else None
                    name = info if isinstance(info, str) else next(iter(info), None) if isinstance(info, Mapping) else None
                    raise ModelCallError(f"model_turn_{completed['status']}: {error}", diagnostic=diagnostic,
                                         provider_side=(completed['status'] == 'failed' and diagnostic is None
                                                        and name in _PROVIDER_SIDE_ERROR_INFO))
                if not final_text:
                    raise ModelCallError('model_turn_returned_no_final_message')
                return '\n'.join(final_text)


class _ResponsesService:
    """One call of a service's Responses route, under the bearer token ``token_command`` prints."""

    def __init__(self, endpoint, token_command, directory, cwd):
        self._endpoint, self._token_command, self._directory = endpoint, token_command, directory

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exception):
        return None

    async def structured_turn(self, model, effort, instructions, context_text, answer_format, schema):
        """One response under ``schema``; the text of its message."""
        process = await asyncio.create_subprocess_exec(*self._token_command, stdout=asyncio.subprocess.PIPE,
                                                       stderr=asyncio.subprocess.PIPE)
        token, stderr = await process.communicate()
        if process.returncode != 0:
            raise ModelCallError('model_token_command_failed: ' + stderr.decode(errors='replace')[:2000])
        body = {'model': model, 'instructions': _BASE_INSTRUCTIONS + '\n\n' + instructions,
                'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': context_text},
                                                       {'type': 'input_text', 'text': answer_format}]}],
                'reasoning': {'effort': effort},
                'text': {'format': {'type': 'json_schema', 'name': 'response', 'schema': schema, 'strict': True}}}
        try:
            response = await asyncio.to_thread(requests.post, self._endpoint + '/responses', json=body,
                                               headers={'Authorization': 'Bearer ' + token.decode().strip()})
        except requests.RequestException as error:
            raise ModelCallError('model_service_unreachable: ' + type(error).__name__, provider_side=True) from None
        (self._directory / 'service-response.txt').write_text(response.text)
        if response.status_code != 200:
            raise ModelCallError(f'model_service_status_{response.status_code}: {response.text[:2000]}',
                                 provider_side=(response.status_code == 429 or response.status_code >= 500
                                                or 'internal_endpoint_error' in response.text))
        answer = response.json()
        if answer['model'] != model:
            raise ModelCallError(f"model_mismatch: requested {model}; server selected {answer['model']}")
        if answer['reasoning']['effort'] != effort:
            raise ModelCallError(f"reasoning_effort_mismatch: requested {effort}; "
                                 f"server selected {answer['reasoning']['effort']}")
        if answer['status'] != 'completed':
            details = answer['incomplete_details']
            raise ModelCallError(f"model_turn_{answer['status']}: {details}",
                                 diagnostic=({'cause_code': 'provider_output_incomplete'}
                                             if isinstance(details, Mapping)
                                             and details.get('reason') == 'max_output_tokens' else None))
        final_text = [block['text'] for item in answer['output'] if item['type'] == 'message'
                      for block in item['content'] if block['type'] == 'output_text']
        if not final_text:
            raise ModelCallError('model_turn_returned_no_final_message')
        return '\n'.join(final_text)


__all__ = ['ModelCallError', 'ModelProvider', 'ModelProviderConfigError', 'default_config_path', 'load_config']
