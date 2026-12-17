"""The task: one all-vs-all of the assigned target with the sequences of chosen candidates of a graded BV-BRC search, done in
one loop of three one-shot tools. The model is the router: it answers with one defined action as JSON (``output_schema``); each
tool runs as one unit by one library function:

* ``prepare_database`` (``resource_id``): fetch the set's sequences once (the target and the chosen candidates' hits), build the
  BLAST database on the local resource and keep both as labelled data products.
* ``all_vs_all_blast`` (``resource_id``, ``database_ref``): REQUIRES the database product; ``blastp`` of every sequence of the set
  against it; the matrix of bit scores is kept as a labelled data product.
* ``cluster`` (``resource_id``, ``matrix_ref``, ``inflation``, ``contrast``): a TRY. REQUIRES the matrix product; MCL at an inflation
  and on a graph contrast of the fixed sets (the model's tuning, chosen on the facts of the matrix's score ratios it is shown once the
  matrix is held); the clusters are kept as a working result and the model is shown controlled facts of them. Nothing is graded.
* ``commit_clustering`` (``clusters_ref``): REQUIRES a held clustering (``all_vs_all_run.committable``): it is graded into the cluster sheet, the graded
  source of the head's credit. Tries neither add to nor dilute that credit.
* ``hold`` (a reason): nothing is run; always a valid answer.

The decision shows the commission, the planned set, the held products, the facts of each held matrix's score ratios
(``matrix_facts``), the tries made (their controlled facts), the committed
clustering (each candidate's share of its sequences in the target's cluster), the credit units and each earlier unit. The task never ends the Episode; the yield
controller does. Settings (``ctx.settings``): ``blast_executable_directory``, ``mcl_executable_directory``, ``python_executable``,
``cost`` and ``parameters`` (``yield_estimator.py``)."""
from episode_runtime import ModelRequest, ToolCall

from function_library.model_exchange.validity_fix import valid_answer
from function_library.tools.annotation_settling import settle_annotations
from function_library.tools import all_vs_all_run as run

CHILD_SLOTS = {}
SERVICES = ('job_access',)

INSTRUCTIONS = (
    'You are the all-vs-all agent for one commission: the assigned target protein and the sequences of the assigned candidates of '
    'a graded BV-BRC database search. The set is the target and, for each candidate, the hits with the highest values in that '
    'search (one per distinct sequence, per_candidate of them): code chooses them, fetches each sequence once and gives each an id '
    '(target, r1, r2 ...). Credit counts what you establish, once each: the prepared database, the matrix of bit scores of '
    'every ordered pair, and the committed clustering (tries earn nothing).\n'
    '\n'
    'You do not write a command. You answer with one action as JSON; code runs the job.\n'
    '- prepare_database, with resource_id (a bound local resource, local_resources): fetches the set\'s sequences, builds the BLAST '
    'database and keeps both.\n'
    '- all_vs_all_blast, with resource_id and database_ref (a held blast_protein_database product, products): runs blastp of every '
    'sequence of the set against the database and keeps the matrix of bit scores (the best alignment of each ordered pair). It '
    'is offered only when a database is held.\n'
    '- cluster, with resource_id, matrix_ref (a held sequence_similarity_matrix product), inflation (lower is coarser clusters, higher '
    'finer) and contrast: a TRY of the clustering. It clusters the matrix with MCL on the bit-score ratio (a pair\'s bit score over the '
    'smaller of the two sequences\' scores against themselves, 0 to 1) as the contrast leaves it: none (as they are), rescale (each '
    'ratio rescaled to the set\'s own range: the lowest ratio becomes 0) or percentile_25, _50, _75, _90 (only the edges at or above '
    'that percentile of the set\'s ratios are kept). Nothing is graded. Once the matrix is held you are shown its facts '
    '(matrix_facts): the pairs and those with an alignment, the ratios of the aligned pairs (min, percentile_25, _50, _75, _90: the cut '
    'each percentile contrast keeps edges at or above, and max) and, for each candidate, the median ratio among its own sequences and '
    'the median ratio of its sequences to the target (a pair without an alignment counts 0): choose the first tuning on them. You are '
    'shown the facts of each try (tries): the clusters, the target\'s cluster and, for each candidate, how many of its sequences are in '
    'the target\'s cluster and how many clusters they span. The same tuning of the same matrix gives the same clustering again.\n'
    '- commit_clustering, with clusters_ref (a held sequence_clusters product): commits that clustering. It is graded: for each '
    'candidate the share of its sequences in the target\'s cluster, the test the parent reads. It is offered whenever a clustering '
    'is held. The first commit earns the clustering\'s credit whatever the number of tunings tried, and a later commit earns '
    'nothing more: commit the one that '
    'best shows where the target falls among the candidates.\n'
    '- hold, with a reason: do nothing now.\n'
    'A failure of a run is the environment\'s and is reported as failed. '
    'The yield table shows what each unit earned. You cannot end the episode; the yield controller does.')


def local_resources(ctx):
    """The bound resources, ``{resource_id: kind}`` (read through the service's read handle, so the read is recorded)."""
    return {item['resource_id']: item['kind'] for item in ctx.services['job_access'].read('resources')}


def output_schema(summary, resources):
    """The answer: one defined action with its controlled fields; only the tools whose inputs are held are offered."""
    def one(name, **fields):
        return {'type': 'object', 'additionalProperties': False, 'required': ['name', *fields],
                'properties': {'name': {'type': 'string', 'enum': [name]}, **fields}}
    local = {'type': 'string', 'enum': sorted(name for name, kind in resources.items() if kind == 'local')}
    databases = [row['row_ref'] for row in summary['products'] if row['kind'] == run.DATABASE_KIND]
    matrices = [row['row_ref'] for row in summary['products'] if row['kind'] == run.MATRIX_KIND]
    options = [one('prepare_database', resource_id=local)]
    if databases:
        options.append(one('all_vs_all_blast', resource_id=local, database_ref={'type': 'string', 'enum': databases}))
    if matrices:
        options.append(one('cluster', resource_id=local, matrix_ref={'type': 'string', 'enum': matrices},
                           inflation={'type': 'number', 'enum': list(run.INFLATIONS)},
                           contrast={'type': 'string', 'enum': list(run.CONTRASTS)}))
    if summary['committable']:
        options.append(one('commit_clustering', clusters_ref={'type': 'string', 'enum': summary['committable']}))
    options.append(one('hold', reason={'type': 'string', 'enum': list(run.HOLD_REASONS)}))
    return {'type': 'object', 'additionalProperties': False, 'required': ['action'], 'properties': {'action': {'anyOf': options}}}


def decide(summary, ctx):
    resources = local_resources(ctx)
    context = {'commission': summary['commission'], 'planned_set': summary['planned'],
               'credit': {**summary['units'], 'target': summary['target'],
                          'now': None if summary['yield_table'] is None else summary['yield_table']['current_credit']},
               'state': summary['state'], 'local_resources': sorted(name for name, kind in resources.items() if kind == 'local'),
               'products': summary['products'], 'matrix_facts': summary['matrix_facts'], 'tries': summary['tries'],
               'clusterings': summary['clusterings'],
               'failed': summary['failed'],
               'unit_rows': summary['unit_rows'], 'yield_table': summary['yield_table']}
    return ModelRequest('REASONING', INSTRUCTIONS, {key: value for key, value in context.items() if value is not None},
                        output_schema(summary, resources))


def offered_actions(summary, ctx):
    """The action types offered at this decision: the names of the options of the schema ``decide`` asks the model with."""
    schema = output_schema(summary, local_resources(ctx))
    return [option['properties']['name']['enum'][0] for option in schema['properties']['action']['anyOf']]


def action(response, summary, records, ctx):
    """The model's JSON to a unit. An answer that cannot be made into a command gets a validity fix."""
    schema = output_schema(summary, local_resources(ctx))
    response = valid_answer('decide', response, schema, lambda answer: [])
    chosen, commission = response['action'], summary['commission']
    name = chosen['name']
    if name == 'hold':
        return ToolCall('hold', {'reason': chosen['reason']})
    arguments = {'call': {key: value for key, value in chosen.items() if key != 'name'}, 'commission': commission}
    if name == 'commit_clustering':
        arguments.update(scope=summary['scope'], organism=summary['organism'])
    return ToolCall(name, arguments)


async def prepare_database(arguments, ctx):
    return await run.prepare_database(ctx, arguments['call']['resource_id'], arguments['commission'],
                                      arguments['commission']['per_candidate'])


async def all_vs_all_blast(arguments, ctx):
    return await run.all_vs_all_blast(ctx, arguments['call']['resource_id'], arguments['call']['database_ref'],
                                      arguments['commission'], arguments['commission']['per_candidate'])


async def cluster(arguments, ctx):
    return await run.cluster(ctx, arguments['call']['resource_id'], arguments['call']['matrix_ref'],
                             arguments['call']['inflation'], arguments['call']['contrast'], arguments['commission'],
                             arguments['commission']['per_candidate'])


async def commit_clustering(arguments, ctx):
    """The commit of the clustering, then the settling of the annotations (``settle_annotations``), as one unit."""
    graded = run.commit_clustering(ctx, arguments['call']['clusters_ref'], arguments['commission'],
                                   arguments['commission']['per_candidate'])
    settled = await settle_annotations(ctx, scope=arguments['scope'], organism=arguments['organism'])
    return {**graded, 'graded_refs': [*graded['graded_refs'], *settled],
            'record_refs': [*graded['record_refs'], *settled]}


def hold(arguments, ctx):
    """Nothing is run: the unit's outcome is the reason."""
    return {'status': 'held', 'reason': arguments['reason'], 'failure_code': None, 'retryable': False, 'record_refs': [],
            'graded_refs': []}


TOOLS = {'prepare_database': prepare_database, 'all_vs_all_blast': all_vs_all_blast, 'cluster': cluster,
         'commit_clustering': commit_clustering, 'hold': hold}
