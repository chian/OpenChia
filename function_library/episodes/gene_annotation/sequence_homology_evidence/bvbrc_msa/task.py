"""The task: one BV-BRC multiple sequence alignment of the assigned target with chosen candidates' sequences, done in one
loop. The model is the router: it answers with one defined action as JSON (``bvbrc_job_child.output_schema``); each action
runs as one unit by one library function:

* ``estimate``: the expected seconds with the basis; code records it as the expectation of the launch.
* ``launch``: submit the ``MSA`` job (code fetches the sequences it chose, keeps them, labels them as a data product).
* ``fix`` (after a failure), ``monitor`` and ``extract`` as in ``bvbrc_job_child``.

The decision shows the commission, the state, the held estimate, the planned size of the job and what the ledger has
learned of this kind of job, the seconds since the launch, the minimum wait and each earlier unit. The task never ends the
Episode; the yield controller does. Settings (``ctx.settings``): ``cost`` and ``parameters`` (``yield_estimator.py``)."""
from episode_runtime import ModelRequest, ToolCall

from function_library.model_exchange.validity_fix import missing, valid_answer
from function_library.tools.annotation_settling import settle_annotations
from function_library.tools.bvbrc_job_child import (
    ESTIMATE_RANGE,
    FAILURE_CODES,
    ROUTE_KIND,
    common_instructions,
    job_view,
    launch_job,
    learned,
    minimum_wait,
    monitor_job,
    output_schema,
    record_estimate,
    timing,
)
from function_library.tools.bvbrc_msa_alignment import APPLICATION

CHILD_SLOTS = {}
SERVICES = ('job_access', 'estimate_table')

INSTRUCTIONS = common_instructions(
    'align the assigned target protein with sequences of candidates of a graded BV-BRC database search (the search, the '
    'candidates are the commission\'s, in commission). Code, not you, chooses '
    'the sequences: all the distinct sequences of those candidates in the search, each in the group of its own hit\'s '
    'function name (no number is chosen); the target is always in the alignment. The job is the MSA application with the '
    'Muscle aligner on protein sequences. planned shows the size of the job it gives (sequences, residues, longest).',
    'the alignment is read, each sequence is checked against what was given, and for each reference sequence the columns '
    'where it and the target both have a residue and how many of those are identical are saved; for each function group the '
    'target\'s score against the group (a position-specific scoring matrix over the group\'s sequences, over the columns where '
    'the target and the group both have a residue, in bits) is saved; the '
    'head\'s credit counts the score times a constant (it can be below 0) as one more test of the candidates, one test per search, so '
    'an alignment of a search that already has one, with another set of candidates, earns only what it adds above the best '
    'of that search\'s alignments, and the same search with the same set of candidates again earns nothing; nothing more is needed for the result to count.')


def _resource(summary):
    request = summary['state_facts']['request']
    return summary['fields']['resource_id'] if request is None else request['resource_id']


def _trend(summary, ctx):
    return learned(ctx.services['estimate_table'], APPLICATION, summary['fields'], summary['planned'], ctx.clock.now)


def _schema(summary):
    """The answer schema; until a failure was fixed, the request fields of an estimate and of a launch are the commission's."""
    schema = output_schema(APPLICATION, summary['state'])
    if summary['state_facts']['failed_request'] is None:
        for option in schema['properties']['action']['anyOf']:
            for name in APPLICATION.request_fields:
                if name in option['properties']:
                    option['properties'][name] = {**option['properties'][name], 'enum': [summary['fields'][name]]}
    return schema


def decide(summary, ctx):
    fields, job, facts = summary['fields'], summary['job'], summary['state_facts']
    description = ctx.services['job_access'].read('describe', _resource(summary))
    context = {
        'commission': {**fields, **summary['commission'], 'until': summary['until'], 'resumed': summary['resumed'],
                       'known_ended': summary['known_ended']},
        'planned': summary['planned'],
        'credit': {**summary['units'],
                   'now': None if summary['yield_table'] is None else summary['yield_table']['current_credit']},
        'state': summary['state'], 'held_estimate': facts['estimate'], 'last_failure_code': summary['last_failure_code'],
        'failed_request': facts['failed_request'], 'fixed_field': facts['fixed_field'],
        'learned_durations': _trend(summary, ctx), 'unit_rows': summary['unit_rows'],
        'service': {'request_spacing_seconds': description['request_spacing_seconds'],
                    'poll_spacing_seconds': description['poll_spacing_seconds']},
        'estimate_seconds_range': list(ESTIMATE_RANGE),
        'failure_codes': list(FAILURE_CODES), 'yield_table': summary['yield_table']}
    if job is not None:
        context['job'] = job
        context['timing'] = timing(job, ctx.clock.now)
        context['minimum_wait_seconds'] = minimum_wait(description, job, ctx.clock.now)
    return ModelRequest('REASONING', INSTRUCTIONS, {key: value for key, value in context.items() if value is not None},
                        _schema(summary))


def offered_actions(summary, ctx):
    """The action types offered at this decision: the names of the options of the schema ``decide`` asks the model with."""
    schema = _schema(summary)
    return [option['properties']['name']['enum'][0] for option in schema['properties']['action']['anyOf']]


def action(response, summary, records, ctx):
    """The model's JSON to a unit; an answer that cannot be made into a command gets a validity fix."""
    schema = _schema(summary)

    def problems(answer):
        invalid = []
        chosen = answer['action']
        if chosen['name'] == 'launch':
            resources = [item['resource_id'] for item in ctx.services['job_access'].read('resources')
                         if item['kind'] == ROUTE_KIND]
            if chosen['resource_id'] not in resources:
                invalid.append(missing(['action', 'resource_id'], chosen['resource_id'], resources))
        elif chosen['name'] in ('monitor', 'extract'):
            job = job_view(records, APPLICATION)
            held = [] if job is None else [job['handoff']['id']]
            if chosen['handoff_ref'] not in held:
                invalid.append(missing(['action', 'handoff_ref'], chosen['handoff_ref'], held))
        return invalid

    response = valid_answer('decide', response, schema, problems)
    chosen = response['action']
    name, facts = chosen['name'], summary['state_facts']
    commission = {'query_ref': summary['commission']['query_ref'], 'search_ref': summary['commission']['search_ref'],
                  'candidates': summary['commission']['candidates']}
    if name == 'estimate':
        return ToolCall('estimate', {'estimate': {key: chosen[key] for key in ('expected_seconds',
                                                                               'basis')}})
    if name == 'launch':
        return ToolCall('launch', {'request': {key: chosen[key] for key in APPLICATION.request_fields},
                                   'estimate': facts['estimate'], 'commission': commission})
    if name == 'fix':
        return ToolCall('fix', {'fix': {'failure_code': chosen['failure_code'], 'field': chosen['field']}})
    if name == 'monitor':
        description = ctx.services['job_access'].read('describe', _resource(summary))
        return ToolCall('monitor', {'handoff_ref': chosen['handoff_ref'],
                                    'wait_seconds': minimum_wait(description, summary['job'], ctx.clock.now),
                                    'expected_remaining_seconds': chosen['expected_remaining_seconds']})
    return ToolCall('extract', {'handoff_ref': chosen['handoff_ref'], 'request': facts['request'],
                                'commission': commission, 'scope': summary['scope'], 'organism': summary['organism']})


def estimate(arguments, ctx):
    return record_estimate(ctx, estimate=arguments['estimate'])


def launch(arguments, ctx):
    return launch_job(ctx, APPLICATION, request=arguments['request'], estimate=arguments['estimate'],
                      commission=arguments['commission'])


def fix(arguments, ctx):
    """The reasoning about a failure, as the controlled values the model chose: nothing is run."""
    return {'status': 'completed', 'failure_code': None, 'retryable': False, 'record_refs': [], 'fix': arguments['fix']}


async def monitor(arguments, ctx):
    return await monitor_job(ctx, APPLICATION, handoff_ref=arguments['handoff_ref'],
                             wait_seconds=arguments['wait_seconds'],
                             expected_remaining_seconds=arguments['expected_remaining_seconds'])


async def extract(arguments, ctx):
    """The fetch of the alignment and its grading into the sheet, then the settling of the annotations
    (``settle_annotations``), as one unit."""
    graded = APPLICATION.extract(ctx, arguments['handoff_ref'], arguments['request'], arguments['commission'])
    if graded['status'] != 'completed':
        return graded
    settled = await settle_annotations(ctx, scope=arguments['scope'], organism=arguments['organism'])
    return {**graded, 'graded_refs': [*graded['graded_refs'], *settled],
            'record_refs': [*graded['record_refs'], *settled]}


TOOLS = {'estimate': estimate, 'launch': launch, 'fix': fix, 'monitor': monitor, 'extract': extract}
