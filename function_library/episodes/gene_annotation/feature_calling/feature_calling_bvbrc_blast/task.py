"""The task: one BV-BRC database search of the assigned sequence, done in one loop.

The model is the router. It answers with one defined action as JSON; ``action`` makes the unit from the answer as given
and it runs, by one library function; a fault is the environment's, reported once as failed and not retried.

* ``estimate``: the expected duration of the coming search (seconds) and the basis it rests on, made before anything is
  launched and again to revise it; code records it on the estimate table as the expectation of the launch.
* ``launch``: submit the ``Homology`` search.
* ``fix``: offered after a failure: the failure code addressed and the request field that will change, which can only be
  the resource (``FIX_FIELDS``). The program and the database are the commission's: which database is searched with
  which program is the parent's choice, and this episode never searches another (in the first real run that reached a
  failure, 2026-11-25, a fix to another database left the parent holding searches it had not commissioned). After a fix
  a launch goes to another resource; with no other resource the failure stands and the episode is wound down.
* ``monitor``: one status request after a wait the model chooses (its lower end is what the service's spacing needs);
  the model gives with it the expected remaining seconds, recorded while the search is not finished; the first request
  that shows the search ended resolves the estimate with the measured duration.
* ``extract``: only when the latest monitor shows the search finished: fetch the result files, grade them and keep the
  claims the hits make about the features of the sequence, in the same unit; the head's credit counts them with no
  further call.

The decision shows, as controlled facts: the commission, the state, the held estimate and what the estimate table has
learned of each kind of search, the seconds since the launch and how far past the estimate (facts, never a deadline), the
minimum wait of a status request, and each earlier unit. The task never ends the Episode; the yield controller does.

Settings (``ctx.settings``): ``cost`` and ``parameters`` (``yield_estimator.py``)."""
from episode_runtime import ModelRequest, ToolCall

from function_library.model_exchange.validity_fix import missing, valid_answer
from function_library.tools.blast_claim_keeping import hits_by_bit_score, keep_blast_claims
from function_library.tools.blast_search import PROGRAM_UNITS
from function_library.tools.bvbrc_blast_search import (
    ESTIMATE_BASES,
    ESTIMATE_RANGE,
    FAILURE_CODES,
    MOLECULE_UNITS,
    NUCLEOTIDE_DATABASES,
    PRECOMPUTED_DATABASES,
    REQUEST_FIELDS,
    ROUTE_KIND,
    WAIT_RANGE_MAX,
    fetch_and_grade_search,
    launch_search,
    learned_statistics,
    minimum_wait,
    monitor_search,
    record_estimate,
    search_view,
    timing,
)

CHILD_SLOTS = {}
# What a fix may change after a failure: the resource only. The program and the database are the commission's.
FIX_FIELDS = ('resource_id',)
SERVICES = ('job_access', 'estimate_table')
# The databases this episode searches at the BV-BRC service, by the name a commission gives: the protein databases of
# its two genome sets (named by the set) and the nucleotide databases of the same sets (named ``<set>.ffn``:
# the genes as DNA). The set is this episode's own: the commission's
# form (``messages/read_from_parent.py``) and the actions' form take their choices from it, and every library function
# that looks a database up is given it.
DATABASES = {**PRECOMPUTED_DATABASES,
             **{name: entry for name, entry in NUCLEOTIDE_DATABASES.items() if entry['db_type'] == 'ffn'}}
# The programs that search with a nucleotide sequence: this episode makes no search with a protein.
PROGRAMS = tuple(sorted(program for program, units in PROGRAM_UNITS.items() if units[0] == 'nt'))

INSTRUCTIONS = (
    'You are the database search agent for one assigned sequence. This episode exists to search that sequence '
    'against one precomputed BV-BRC database through the BV-BRC application service (the program, database and '
    'resource are the commission\'s, in commission), to follow the search to its end and to return what it established '
    'to the parent: the estimate, the handoff, what the status requests showed and the graded result.\n'
    '\n'
    'The commission\'s until says where this commission ends. launched: estimate and launch, and the episode ends the '
    'moment the launch completes (the search keeps running at the service and the parent is told how long to expect; a '
    'later commission resumes it). extracted: follow the search to its graded result; when resumed is true the search was '
    'launched by an earlier commission (state launched or finished): do not estimate or launch, monitor it and extract. '
    'The episode ends by itself when its credit reaches the target of the commission; you cannot end it.\n'
    '\n'
    'You do not write a request. You answer with one action as JSON; code runs the job from it as you give it.\n'
    '- estimate: before anything is launched, the program and database you will search, and the seconds the search is '
    'expected to take (expected_seconds) and their basis, both exactly as learned_durations gives them for that '
    'program:database: the estimate comes from what the estimate table has learned. With measured searches of that kind '
    '(measured is how many, typical_seconds their median, latest_seconds the newest first, duration_curve, when present, '
    'the curve of seconds against the length of the searched sequence they make, with its seconds for this sequence) the '
    'basis is duration_curve_of_earlier_jobs and the seconds are duration_curve.seconds when the curve is present, else '
    'learned_from_earlier_searches and typical_seconds; with none the basis is no_earlier_measurement and the seconds are '
    'the fixed first figure.\n'
    '- launch: the search, with program, database and resource_id as the commission gives them. Launch after an '
    'estimate is held (state estimated), one launch per estimate.\n'
    '- monitor: one status request of the launched search (handoff_ref: the handoff record in search). wait_seconds is '
    'how long the unit waits before it asks: at least minimum_wait_seconds (the service allows a status request only a '
    'set time after the last contact) and at most the maximum shown. expected_remaining_seconds is your revised '
    'expectation of the time left, recorded while the search is not finished. The first request that shows the search '
    'ended records the measured duration, which the next estimate learns from. There is no deadline and no cancel.\n'
    '- extract: only when the latest monitor shows the search finished (state finished). Code fetches the result files '
    'and grades them in the same unit; nothing more is needed for the result to count.\n'
    '- fix: only after a failure (state failed): the failure code you address (last_failure_code) and the request field '
    'you will change, which can only be resource_id: the program and the database are the commission\'s and are never '
    'changed here. After a fix, launch on another resource, after a new estimate. With no other '
    'resource the failure stands: it is returned to the parent as it is.\n'
    '\n'
    'What you are shown. state: no_estimate, estimated, launched, finished, extracted or failed. unit_rows: each earlier '
    'action with its status, failure_code (a fixed vocabulary) and retryable. timing: the seconds since the launch, the '
    'seconds you estimated and how far past it the search is (negative: before it): facts, not a deadline. A search far '
    'past its estimate may still finish.\n'
    '\n'
    'Credit is the measure of this episode, bounded, and only for what is new in this commission: four things, each '
    'worth its unit once: an estimate held (credit.information_unit), the search launched (credit.handoff_unit), the '
    'search known ended (credit.information_unit: the first status that shows finished or failed; queued or running earns '
    'nothing) and the graded result (credit.graded_unit). The target is what is still obtainable under until. When the '
    'target cannot be reached (the search failed, or it keeps running) a few actions that earn nothing follow and the '
    'yield controller ends the episode. You cannot end it.')


def output_schema(state):
    """The answer: one defined action with its controlled fields. Only the actions the state of the search can take are offered."""
    def one(name, **fields):
        return {'type': 'object', 'additionalProperties': False, 'required': ['name', *fields],
                'properties': {'name': {'type': 'string', 'enum': [name]}, **fields}}
    handoff = {'type': 'string', 'minLength': 1}
    seconds = {'type': 'number', 'minimum': 0, 'maximum': ESTIMATE_RANGE[1]}
    options = [
        one('estimate', program={'type': 'string', 'enum': list(PROGRAMS)},
            database={'type': 'string', 'enum': list(DATABASES)},
            expected_seconds={'type': 'number', 'minimum': ESTIMATE_RANGE[0], 'maximum': ESTIMATE_RANGE[1]},
            basis={'type': 'string', 'enum': list(ESTIMATE_BASES)}),
        one('launch', program={'type': 'string', 'enum': list(PROGRAMS)},
            database={'type': 'string', 'enum': list(DATABASES)}, resource_id={'type': 'string', 'minLength': 1}),
        one('monitor', handoff_ref=handoff, wait_seconds={'type': 'number', 'minimum': 0, 'maximum': WAIT_RANGE_MAX},
            expected_remaining_seconds=seconds),
        one('extract', handoff_ref=handoff)]
    options.append(one('fix', failure_code={'type': 'string', 'enum': list(FAILURE_CODES)},
                       field={'type': 'string', 'enum': list(FIX_FIELDS)}))
    steps = {'no_estimate': ('estimate',), 'estimated': ('estimate', 'launch'), 'launched': ('monitor',),
             'finished': ('extract',), 'failed': ('fix',), 'extracted': ()}[state]
    return {'type': 'object', 'additionalProperties': False, 'required': ['action'],
            'properties': {'action': {'anyOf': [option for option in options
                                                if option['properties']['name']['enum'][0] in steps]}}}


def offered_actions(summary, ctx):
    """The action types offered at this decision: the names of the options of ``output_schema`` (as ``decide`` offers them;
    only the actions the state can take). The names are the tool names."""
    return [option['properties']['name']['enum'][0] for option in output_schema(summary['state'])['properties']['action']['anyOf']]


def _resource(summary):
    request = summary['state_facts']['request']
    return summary['fields']['resource_id'] if request is None else request['resource_id']


def decide(summary, ctx):
    fields, search, facts = summary['fields'], summary['search'], summary['state_facts']
    description = ctx.services['job_access'].read('describe', _resource(summary))
    context = {
        'commission': {**fields, 'until': summary['until'], 'resumed': summary['resumed'],
                       'known_ended': summary['known_ended'], 'searched_sequence': {'record': summary['searched']['subject_ref'],
                                           'molecule': summary['searched']['molecule'],
                                           'length': summary['searched']['length']}},
        'credit': {**summary['units'],
                   'now': None if summary['yield_table'] is None else summary['yield_table']['current_credit']},
        'state': summary['state'], 'held_estimate': facts['estimate'], 'last_failure_code': summary['last_failure_code'],
        'failed_request': facts['failed_request'], 'fixed_field': facts['fixed_field'],
        'learned_durations': learned_statistics(ctx.services['estimate_table'], summary['searched']['length'],
                                                ctx.clock.now, databases=DATABASES),
        'unit_rows': summary['unit_rows'],
        'service': {'request_spacing_seconds': description['request_spacing_seconds'],
                    'poll_spacing_seconds': description['poll_spacing_seconds']},
        'wait_seconds_range': {'maximum': WAIT_RANGE_MAX}, 'estimate_seconds_range': list(ESTIMATE_RANGE),
        'failure_codes': list(FAILURE_CODES), 'yield_table': summary['yield_table']}
    if search is not None:
        context['search'] = search
        context['timing'] = timing(search, ctx.clock.now)
        context['minimum_wait_seconds'] = minimum_wait(description, search, ctx.clock.now)
    return ModelRequest('REASONING', INSTRUCTIONS, {key: value for key, value in context.items() if value is not None},
                        output_schema(summary['state']))


def action(response, summary, records, ctx):
    """The model's JSON to a unit, as given. An answer that cannot be made into a command gets a validity fix."""
    def problems(answer):
        invalid = []
        chosen, searched = answer['action'], summary['searched']
        if chosen['name'] in ('estimate', 'launch'):
            units = PROGRAM_UNITS[chosen['program']]
            if units[0] != MOLECULE_UNITS[searched['molecule']]:
                invalid.append({'at': ['action', 'program'], 'rule': 'program_does_not_take_the_query_molecule',
                                'choose_from': [name for name, (unit, *_) in PROGRAM_UNITS.items()
                                                if unit == MOLECULE_UNITS[searched['molecule']]]})
            if DATABASES[chosen['database']]['unit'] != units[1]:
                invalid.append({'at': ['action', 'database'], 'rule': 'database_does_not_hold_what_the_program_searches',
                                'choose_from': [name for name, entry in DATABASES.items() if entry['unit'] == units[1]]})
        if chosen['name'] == 'launch':
            bound = [item['resource_id'] for item in ctx.services['job_access'].read('resources')
                     if item['kind'] == ROUTE_KIND]
            if chosen['resource_id'] not in bound:
                invalid.append(missing(['action', 'resource_id'], chosen['resource_id'], bound))
        if chosen['name'] in ('monitor', 'extract'):
            held = search_view(records)
            held = [] if held is None else [held['handoff']['id']]
            if chosen['handoff_ref'] not in held:
                invalid.append(missing(['action', 'handoff_ref'], chosen['handoff_ref'], held))
        return invalid

    response = valid_answer('decide', response, output_schema(summary['state']), problems)
    chosen = response['action']
    name, searched, facts = chosen['name'], summary['searched'], summary['state_facts']
    if name == 'estimate':
        return ToolCall('estimate', {'estimate': {key: chosen[key] for key in ('program', 'database', 'expected_seconds',
                                                                               'basis')}})
    if name == 'launch':
        return ToolCall('launch', {'request': {key: chosen[key] for key in ('program', 'database', 'resource_id')},
                                   'estimate': facts['estimate'], 'sequence_ref': searched['sequence_ref']})
    if name == 'fix':
        return ToolCall('fix', {'fix': {'failure_code': chosen['failure_code'], 'field': chosen['field']}})
    if name == 'monitor':
        return ToolCall('monitor', {'handoff_ref': chosen['handoff_ref'], 'wait_seconds': chosen['wait_seconds'],
                                    'expected_remaining_seconds': chosen['expected_remaining_seconds']})
    return ToolCall('extract', {'handoff_ref': chosen['handoff_ref'], 'request': facts['request'],
                                'searched_ref': searched['subject_ref']})


def estimate(arguments, ctx):
    """The estimate recorded on the estimate table before the launch, by the library's one function."""
    return record_estimate(ctx, estimate=arguments['estimate'])


def launch(arguments, ctx):
    """The one submission of the estimated search, by the library's one function, as a job of this episode's
    databases."""
    return launch_search(ctx, request=arguments['request'], estimate=arguments['estimate'],
                         sequence_ref=arguments['sequence_ref'], databases=DATABASES)


def fix(arguments, ctx):
    """The reasoning about a failure, as the controlled values the model chose: nothing is run."""
    return {'status': 'completed', 'failure_code': None, 'retryable': False, 'record_refs': [], 'fix': arguments['fix']}


async def monitor(arguments, ctx):
    """One status request after the wait, updating the estimate, by the library's one function."""
    return await monitor_search(ctx, handoff_ref=arguments['handoff_ref'], wait_seconds=arguments['wait_seconds'],
                                expected_remaining_seconds=arguments['expected_remaining_seconds'])


async def extract(arguments, ctx):
    """The fetch of the report, its grading into the database sheet and the keeping of the claims its hits make about
    the features of the sequence, as one unit. Nobody chooses the grading or the claims: they follow the fetch."""
    graded = await fetch_and_grade_search(ctx, handoff_ref=arguments['handoff_ref'], fields=arguments['request'],
                                          query_ref=arguments['searched_ref'], databases=DATABASES,
                                          order=hits_by_bit_score)
    if graded['status'] != 'completed':
        return graded
    kept = await keep_blast_claims(ctx, search_source_ref=graded['graded_refs'][0],
                                   searched_ref=arguments['searched_ref'])
    return {**graded, 'graded_refs': [*graded['graded_refs'], *kept['refs']],
            'record_refs': [*graded['record_refs'], *kept['refs']], 'claim_count': kept['claim_count']}


TOOLS = {'estimate': estimate, 'launch': launch, 'fix': fix, 'monitor': monitor, 'extract': extract}
