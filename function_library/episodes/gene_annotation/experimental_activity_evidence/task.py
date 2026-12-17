"""The task: investigate by the selected evidence axis, thought pattern and tools, commit reasoning on what the
evidence says (the interpretation and its subscoring sheets in one unit), look up the frozen evidence-axis and
thought-pattern library, prepare a revised selection for a new child, and commission a narrower A105 head or a
published-evidence assessment.

Carried from the old ``task.py`` (``ScientificTask.next/apply_response/execute``), ``task_decision.py``,
``task_instructions.py``, ``scientific_operations.py`` (``catalog``, ``execute``, ``_proposed_selection``),
``library_services.py`` / ``library_operations.py`` (``execute_scientific_library``: ``process.search``,
``process.entry``, ``process.sources``), ``goal.py`` (the two instruction texts) and ``decision_inputs.py`` /
``internal_summary.py`` (``decision_context``). One unit is one model-selected tool call or one commission of a
child. The task always offers a unit and never ends the Episode: only the yield controller does.

Children. The old ``child_roles`` were this head itself (``experimental_activity_evidence``) and ``literature``
(its folder is ``literature``); the slots below are those two, under the name of their folders.
``messages/msg_to_child.py`` builds each commission.

Tools offered. The registry tools are the A105 tool library's catalog (``A105ToolRegistry.catalog``); this episode
offers, of those the commissioner selected in ``selection['child_tool_info']``, only the ones its role needs
(``ROLE_REGISTRY_NAMES``: ``state.query``, the reading of records it holds), and always the library lookups
(``process_search``, ``process_entry``, ``process_sources``), ``process_revise`` and ``reason``. It runs no provider
search and obtains or reads no paper (the literature child does that, below the strategy and web search), whatever
the selection holds. A selected tool the library does not have raises (a wrong commission fails).

A105 evidence processing (AGENTS.md, "Required literature evidence processing"): the ``reason`` tool is the
required-grading action (the old head committed with a plain reasoning commit; the rule couples the grading with
it). The decision selects it and takes no arguments; the model fills its form (the typed commit and
``evidence_processing``: graded gradings, or a source-grounded ``no_applicable_evidence``) in the episode's credit code
(``credit.grade_reasoning``), which commits the interpretation and saves its subscoring sheets together before the unit
ends (the library's ``literature_required_grading.execute`` through ``literature_reasoning.reason``), and every assessment
carries its typed ``investigation_finding`` (a record of this episode). What returns to the parent is the controlled
features code reads from the saved sheets (own and returned by the children), never prose."""

from jsonschema import ValidationError

from episode_runtime import ChildCall, CustodyError, ModelRequest, ToolCall

from function_library.gene_annotation_episode.domain import ContractError
from function_library.acquisition.experimental_activity_evidence_experimental_database_acquisition import (
    OPERATIONS as EXPERIMENT_DATABASE_TOOLS,
    catalog as experimental_database_catalog,
)
from function_library.configuration.experimental_activity_evidence_process_options import (
    ExperimentalActivityEvidenceLibrary,
    catalog as process_catalog,
    evidence_axis_instruction_view,
)
from function_library.forms.experimental_activity_evidence_evidence_axis_contracts import (
    VERSION as EVIDENCE_AXIS_VERSION,
)
from function_library.instructions.experimental_activity_evidence_evidence_axis_instructions import (
    VERSION as INSTRUCTION_VERSION,
    instruction_view,
)
from function_library.instructions.instruction_spans import replace_span
from function_library.literature.literature_reasoning import REASON_DESCRIPTION
from function_library.literature.experimental_activity_evidence_literature_investigation_prompt import INSTRUCTIONS
from function_library.literature.experimental_activity_evidence_literature_sequence_discovery import (
    identity_schema,
    references_schema,
)
from function_library.model_exchange.strict_output import decode_strict_output, strict_output_schema
from function_library.forms.forms_boundary_validation import ModelOutputError
from function_library.model_exchange.presentation import extend_context
from function_library.model_exchange.validity_fix import valid_answer
from function_library.records.experimental_activity_evidence_domain import (
    identity,
    obj,
    source_location_inputs,
    validate_schema,
)
from function_library.records.experimental_activity_evidence_experimental_database_records import (
    reader_schema as experimental_records_schema,
)
from function_library.records.option_records import scientific_digest
from function_library.records.progress_views import time_accounting
from function_library.tools import experimental_activity_evidence_tools as access_library
from function_library.tools.tool_knowledge import INSTRUCTIONS as KNOWLEDGE_INSTRUCTIONS, ToolKnowledge
from function_library.tools.unit_outcomes import failure_outcome

from .goal import GOAL

CHILD_SLOTS = {
    'experimental_activity_evidence': 'experimental_activity_evidence',
    'literature': 'experimental_activity_evidence/literature',
}
SERVICES = ()
# How the action schema travels to the model: the model endpoint takes no open object, so a record whose fields the
# schema leaves open travels as JSON text and is decoded
# in ``action``.
TRANSPORT = {'open_records_as_text': True, 'argument_transport_error': 'a105_tool_argument_transport_unsupported'}

REVISION_ORIGIN_VERSION = 'experimental_activity_evidence_revision_origin'
CHILD_SELECTION_VERSION = 'experimental_activity_evidence_child_selection'

# The tools of the A105 tool library (``A105ToolRegistry.catalog``) a commissioner can select for this head.
REGISTRY_NAMES = ('state.query', 'source.read', 'source.locate', 'source.sequence.references',
                  'source.experimental.records', 'source.archive.members', 'source.archive.extract',
                  'source.pdf.info', 'source.pdf.text', 'source.pdf.page',
                  'public.literature.search', 'public.literature.read', 'public.literature.sequence_identity',
                  'public.ncbi.search', 'public.ncbi.sequence', 'public.taxonomy',
                  'public.pmc.versions', 'public.pmc.files', 'public.pmc.asset', *EXPERIMENT_DATABASE_TOOLS)
# What this episode offers its model of those tools: it reads records it holds. Every tool that runs a provider search
# or obtains or reads a paper (the public, source and database tools above) is not offered to it.
ROLE_REGISTRY_NAMES = ('state.query',)
# The old ``_RECEIVED_SOURCE_READERS``: the source locator reads only records this episode received.
HELD_SOURCE_TOOLS = ('source.locate',)
LIBRARY_LOOKUPS = ('process.search', 'process.entry', 'process.sources')
TOOL_NAMES = {name: name.replace('.', '_') for name in (*REGISTRY_NAMES, *LIBRARY_LOOKUPS, 'process.revise')}


def definitions():
    """The description and input schema of every registry tool: the registry's own ``_DEFINITIONS``, its readers,
    the sequence-identity and experimental-database catalogs (the old ``A105ToolRegistry.catalog``)."""
    result = {name: access_library._DEFINITIONS[name] for name in REGISTRY_NAMES
              if name in access_library._DEFINITIONS}
    result['source.sequence.references'] = (access_library._SEQUENCE_REFERENCES_DESCRIPTION, references_schema())
    result['source.experimental.records'] = (access_library._EXPERIMENT_RECORDS_DESCRIPTION,
                                             experimental_records_schema())
    result['public.literature.sequence_identity'] = (access_library._SEQUENCE_IDENTITY_DESCRIPTION,
                                                      identity_schema())
    for name, entry in experimental_database_catalog().items():
        result[name] = (entry['description'], entry['input_schema'])
    return {name: result[name] for name in REGISTRY_NAMES}


REGISTRY_DEFINITIONS = definitions()
LOOKUP_DEFINITIONS = {entry['name']: (entry['description'], entry['input_schema']) for entry in process_catalog()}

TEXT = {'type': 'string', 'minLength': 1}
SHA256 = {'type': 'string', 'pattern': '^[a-f0-9]{64}$'}

# The old ``scientific_contracts`` option references, tool selectors and assignment, as the model writes them.
OPTION_REF = obj({'version': {'const': 'experimental_activity_evidence_option_ref'}, 'library_id': SHA256,
                  'slot': {'enum': ['evidence_axis', 'thought_pattern']}, 'option_id': TEXT, 'entry_sha256': SHA256})
TOOL_SELECTOR = obj({'name': TEXT, 'resources': {'enum': ['api', 'local', 'hpc']}})
REVISION_ARGUMENTS = obj({'thought_pattern': OPTION_REF,
                          'child_tool_info': {'type': 'array', 'items': TOOL_SELECTOR, 'uniqueItems': True}})

CHILD_DESCRIPTIONS = {
    'experimental_activity_evidence': (
        'Commission a narrower A105 experimental-activity investigation over a sub-scope of this scope with its own '
        'selection (the evidence axis, a thought pattern and tools); it returns its credit '
        'and the typed findings it retained.'),
    'literature': (
        'Commission an A105 published-evidence assessment of one proposed annotation: it proposes searches, has them '
        'run, opens the papers they find, grades each experiment those report with its purpose-specific subscoring '
        'sheet and returns its credit, its typed findings and the typed answer its task requires. '
        "The one task is literature_task.kind 'verified_source_leads': the child searches, "
        'opens pages and grades what it finds, and returns the sheet states and its credit. It needs no paper, '
        'search or experiment record from you.'),
}

HISTORY_START = 'On a fresh provider conversation,'
HISTORY_END = 'Do not execute native provider tools.'
HISTORY_GUIDANCE = ('Your own earlier outcomes are shown to you as own_outcomes; that page creates no new action '
                    'and does not execute or credit the historical work again.\n')
# The old ``goal.py`` ``ScientificGoal.instructions``: the text of the published-instruction axis entry and the text
# of the evidence-axis entry. The wait and redelivery sentences describe actions that no longer exist.
INSTRUCTION_ENTRY_GOAL = (
    "Determine what the supplied target does within the parent's assigned question, scope and constraints. Start "
    "with the supplied sequence, selected file contents or snippets, preserving their boundaries, completeness and "
    "known context. No initial candidate annotation or publicly searchable name is required. Possible functions can "
    "emerge from the evidence and be compared or revised. Apply the complete selected investigation instructions and "
    "thought-pattern guidance on every decision. Use actual outcomes and received child results to choose and "
    "revise your approach. Selected instructions describe how to investigate; they are not evidence about this "
    "target. Preserve the measured subject, conditions, controls, native measurements, uncertainty and limits of "
    "inference when interpreting evidence. Missing information remains unknown.\n\n"
    "Choose an available tool action, commit a scientific interpretation through the reasoning action, or "
    "commission a scoped child. Use only the selected actual tools and their "
    "supplied resource instructions; choose callable operands through the declared response contract. Preserve the "
    "parent's exact requested result meanings and allowed values. Recorded facts come from actual records. Keep "
    "inherited information distinct from new findings and completed work distinct from attempts. Return valid "
    "partial findings and specific failures through the requested form.\n\n"
    "Keep the assigned evidence axis, thought pattern and selected tools for this episode. process_revise prepares "
    "a different thought pattern and/or tool selection for a new child; it does not change this episode or start "
    "that child. To commission that alternative, copy its selection and revision_origin into a separately selected "
    "child assignment with the child's scope and constraints. Children own their iterative choices. "
    "The configured controller owns continuation. Unchanged observations do not manufacture progress.")
EVIDENCE_AXIS_ENTRY_GOAL = (
    "Investigate the parent's assigned scientific problem iteratively in the shared Episode loop. The selected "
    "scientific support proposition and operands define the support problem; the thought pattern supplies "
    "alternatives and outcome-sensitive guidance; the selected real tools supply their exact callable contracts. "
    "Choose your own actions using actual outcomes and received child forms. The selection is no prescribed "
    "sequence or automatic compatibility verdict. Library sources are instruction provenance, not scientific "
    "evidence about this target. Inspect actual source subjects, conditions and target applicability before "
    "interpreting evidence. annotation_support_routes describes the actual separately bound annotation policy's "
    "kind dispatch. An unmapped kind has no base-axis mapping in that known policy. Unavailable metadata means this "
    "reader cannot declare the bound policy; it is no verdict on evidence or the actual score. Metadata itself "
    "earns no credit and never replaces or filters the actual projectors, annotation formula or continuation rule. "
    "Keep the parent's objective, scope, constraints and exact typed form; support metadata never adds form fields "
    "or scoring axes. Use common reasoning to commit scientific interpretations. Keep the originally assigned "
    "scientific support, thought pattern and selected tool set throughout this episode. Explicit process_revise "
    "prepares a selection for a new child; a separately selected child commission commissions that child with its "
    "own scope and constraints. Preparation changes no current process and starts no child. Copy "
    "both result.selection and revision_origin into that child's assignment to identify it as an alternative "
    "approach. Only retrieved actual tools "
    "are available; their descriptions do not grant execution. The configured controller owns continuation.")
CHILD_GUIDANCE = ('\nSelect a child when a narrower question warrants '
                  'iteration; what it returns is shown to you as child_returns. A child earns credit in this '
                  'episode only through the records it returns.\n'
                  'What earns credit here: only the credit a child returns (the rise of the strongest graded evidence '
                  'on the sheet). Your own units (reason, state_query, process_search, process_entry, '
                  'process_sources, process_revise) earn no credit; they can only prepare a commission or record '
                  'your interpretation. You run no provider search and read no paper '
                  'yourself: the literature child does. For a claim with no graded evidence yet, commission the '
                  'literature child; it does the searching, page reading and grading.')
REVISE_DESCRIPTION = ('Prepare a different thought pattern and/or selected actual tools for a new child investigating '
                      'the same evidence axis. Return its selection for a separately selected child commission with '
                      "the child's scope and constraints. Copy result.selection and revision_origin "
                      'into that assignment. Changes no current process, starts no child and records no '
                      'biological observation. Select the actual tools from those offered for the desired '
                      'investigation.')


def open_library(settings):
    """The frozen experimental-activity library (the old ``self.library``), at the settings' directory."""
    return ExperimentalActivityEvidenceLibrary(settings['library_directory'])


def axis_entry(library, selection):
    """The selected evidence-axis entry in its own view and the goal text of its version (the old
    ``ScientificGoal.instructions`` branch and ``decision_context``)."""
    entry = library.resolve(selection['evidence_axis'])
    version = entry.get('entry_version')
    if version == INSTRUCTION_VERSION:
        return instruction_view(entry), INSTRUCTION_ENTRY_GOAL
    if version == EVIDENCE_AXIS_VERSION:
        return evidence_axis_instruction_view(entry), EVIDENCE_AXIS_ENTRY_GOAL
    raise ValueError('scientific_support_entry_invalid')


def offered(summary):
    """The tools offered now (library names): of the registry tools the commissioner selected, those of this role
    (``ROLE_REGISTRY_NAMES``), the library lookups, the revision preparation and the reasoning commit. A selected tool
    the library does not have raises."""
    selected = [item['name'] for item in summary['selection']['child_tool_info']]
    unknown = sorted(set(selected) - set(REGISTRY_NAMES))
    if unknown:
        raise ValueError('a105_selected_tools_not_in_the_tool_library:' + ','.join(unknown))
    return [*[name for name in ROLE_REGISTRY_NAMES if name in selected], *LIBRARY_LOOKUPS, 'process.revise', 'reason']


def offered_actions(summary, ctx):
    """The action types this episode offers at this decision, from the same ``offered(summary)`` and ``CHILD_SLOTS``
    that ``decide`` and ``action`` use: the tool names (the keys of ``TOOLS``), the two child slots, and ``reason``
    (the reasoning commit is the tool ``reason``)."""
    return [*[TOOL_NAMES.get(name, name) for name in offered(summary)], *CHILD_SLOTS]


def catalog(names):
    """The tools the model is shown: python tool name, description and input schema (the old catalog; every input
    schema is projected through ``source_location_inputs``)."""
    entries = []
    for name in names:
        if name == 'reason':
            entries.append({'name': 'reason', 'description': REASON_DESCRIPTION,
                            'input_schema': obj({})})
        elif name == 'process.revise':
            entries.append({'name': 'process_revise', 'description': REVISE_DESCRIPTION,
                            'input_schema': REVISION_ARGUMENTS})
        else:
            description, schema = {**REGISTRY_DEFINITIONS, **LOOKUP_DEFINITIONS}[name]
            entries.append({'name': TOOL_NAMES[name], 'description': description,
                            'input_schema': source_location_inputs(schema)})
    return entries


def selection_schema(names):
    """What the model answers with: one tool and its arguments, or one child slot and its arguments (the old action
    schema: kinds ``tool`` and ``child``)."""
    tools = [obj({'kind': {'const': 'tool'}, 'tool': {'const': entry['name']}, 'arguments': entry['input_schema']})
             for entry in catalog(names)]
    children = [obj({'kind': {'const': 'child'}, 'slot': {'const': slot}}) for slot in CHILD_SLOTS]
    return obj({'selection': {'anyOf': [*tools, *children]}})


def invalid(name, arguments, ctx, error):
    """The old ``execute`` outcome for a contract error: an ``invalid`` outcome with feedback."""
    detail = {'detail': error.detail} if getattr(error, 'detail', None) else {}
    return {'status': 'invalid',
            'operation_ref': identity('operation', {'key': ctx.operation_key, 'name': name, 'arguments': arguments}),
            'record_refs': [], 'changed_record_refs': [], 'result': None,
            'feedback': {'category': 'arguments_or_reference', 'code': str(error), **detail}}


async def run_registry_tool(name, envelope, ctx):
    """Execute one registry tool. A contract error is returned as an ``invalid`` outcome with
    ``arguments_or_reference`` feedback, as the old ``execute`` did; the outcome is the unit's outcome like any
    other."""
    arguments, scope = envelope['arguments'], envelope['scope']
    try:
        validate_schema(arguments, source_location_inputs(REGISTRY_DEFINITIONS[name][1]))
    except (ContractError, ValidationError) as error:
        return invalid(name, arguments, ctx, error)
    registry = access_library.A105ToolRegistry(ctx.store, **ctx.settings['tool_registry'])
    permitted = tuple(ctx.store.refs()) if name in HELD_SOURCE_TOOLS else None
    try:
        return await registry.execute_async(name, arguments, scope=scope, operation_key=ctx.operation_key,
                                            permitted_record_refs=permitted)
    except CustodyError:
        raise
    except Exception as error:   # the old record_execution_failure: a failed selected operation is an outcome
        return failure_outcome(ctx.store, error, category='episode_execution', cause_code='selected_operation_failed')


def run_lookup(name, envelope, ctx):
    """One lookup of the frozen library (the old ``execute_scientific_library``): ``process.search``,
    ``process.entry`` or ``process.sources``. The library reports its own failure in its outcome."""
    arguments = envelope['arguments']
    try:
        validate_schema(arguments, LOOKUP_DEFINITIONS[name][1])
    except (ContractError, ValidationError) as error:
        return invalid(name, arguments, ctx, error)
    return open_library(ctx.settings).execute(name, arguments)


def process_revise(arguments, ctx):
    """The old ``process.revise``: prepare a pinned thought pattern and selected tools for a new child. It returns
    the child selection and the revision origin for a separately selected child commission; it changes no current
    process, starts no child and is no observation (it earns nothing).

    The thought pattern is resolved against the frozen library (a reference that does not resolve is an
    ``invalid`` outcome); the old retrieval of the tool info against the tool library is the offered tool names
    here. ``parent_invocation_ref`` is this Episode's id (the old ``scientific_invocation_ref`` has no module in
    the library)."""
    envelope = arguments
    arguments, selection = envelope['arguments'], envelope['selection']
    try:
        validate_schema(arguments, REVISION_ARGUMENTS)
        open_library(ctx.settings).resolve(arguments['thought_pattern'])
        unknown = sorted({item['name'] for item in arguments['child_tool_info']} - set(REGISTRY_NAMES))
        if unknown:
            raise ValueError('scientific_tool_selection_unavailable:' + ','.join(unknown))
    except (ContractError, ValidationError, ValueError) as error:
        return invalid('process.revise', arguments, ctx, error)
    proposed = {'version': selection['version'], 'evidence_axis': selection['evidence_axis'],
                'thought_pattern': arguments['thought_pattern'], 'child_tool_info': arguments['child_tool_info']}
    operation_ref = identity('operation', {'key': ctx.operation_key, 'name': 'process.revise',
                                           'arguments': arguments})
    return {'status': 'completed', 'operation_ref': operation_ref, 'record_refs': [], 'changed_record_refs': [],
            'result': {'version': CHILD_SELECTION_VERSION, 'parent_selection_sha256': scientific_digest(selection),
                       'selection': proposed},
            'revision_origin': {'version': REVISION_ORIGIN_VERSION, 'parent_invocation_ref': ctx.episode_id,
                                'preparation_operation_ref': operation_ref},
            'feedback': None}


def reason(arguments, ctx):
    """One reasoning unit: the interpretation and the grading sheets of its experiments committed together by the credit
    code of this episode (``credit.grade_reasoning``, the required-grading action of AGENTS.md, "Required literature
    evidence processing")."""
    from .credit import grade_reasoning
    return grade_reasoning(ctx.store, ctx.operation_key, arguments)


async def state_query(arguments, ctx):
    return await run_registry_tool('state.query', arguments, ctx)


async def source_read(arguments, ctx):
    return await run_registry_tool('source.read', arguments, ctx)


async def source_locate(arguments, ctx):
    return await run_registry_tool('source.locate', arguments, ctx)


async def source_sequence_references(arguments, ctx):
    return await run_registry_tool('source.sequence.references', arguments, ctx)


async def source_experimental_records(arguments, ctx):
    return await run_registry_tool('source.experimental.records', arguments, ctx)


async def source_archive_members(arguments, ctx):
    return await run_registry_tool('source.archive.members', arguments, ctx)


async def source_archive_extract(arguments, ctx):
    return await run_registry_tool('source.archive.extract', arguments, ctx)


async def source_pdf_info(arguments, ctx):
    return await run_registry_tool('source.pdf.info', arguments, ctx)


async def source_pdf_text(arguments, ctx):
    return await run_registry_tool('source.pdf.text', arguments, ctx)


async def source_pdf_page(arguments, ctx):
    return await run_registry_tool('source.pdf.page', arguments, ctx)


async def public_literature_search(arguments, ctx):
    return await run_registry_tool('public.literature.search', arguments, ctx)


async def public_literature_read(arguments, ctx):
    return await run_registry_tool('public.literature.read', arguments, ctx)


async def public_literature_sequence_identity(arguments, ctx):
    return await run_registry_tool('public.literature.sequence_identity', arguments, ctx)


async def public_ncbi_search(arguments, ctx):
    return await run_registry_tool('public.ncbi.search', arguments, ctx)


async def public_ncbi_sequence(arguments, ctx):
    return await run_registry_tool('public.ncbi.sequence', arguments, ctx)


async def public_taxonomy(arguments, ctx):
    return await run_registry_tool('public.taxonomy', arguments, ctx)


async def public_pmc_versions(arguments, ctx):
    return await run_registry_tool('public.pmc.versions', arguments, ctx)


async def public_pmc_files(arguments, ctx):
    return await run_registry_tool('public.pmc.files', arguments, ctx)


async def public_pmc_asset(arguments, ctx):
    return await run_registry_tool('public.pmc.asset', arguments, ctx)


async def public_sabiork_search(arguments, ctx):
    return await run_registry_tool('public.sabiork.search', arguments, ctx)


async def public_sabiork_read(arguments, ctx):
    return await run_registry_tool('public.sabiork.read', arguments, ctx)


async def public_brenda_search(arguments, ctx):
    return await run_registry_tool('public.brenda.search', arguments, ctx)


async def public_brenda_read(arguments, ctx):
    return await run_registry_tool('public.brenda.read', arguments, ctx)


async def public_bioassay_search(arguments, ctx):
    return await run_registry_tool('public.bioassay.search', arguments, ctx)


async def public_bioassay_read(arguments, ctx):
    return await run_registry_tool('public.bioassay.read', arguments, ctx)


async def public_chembl_search(arguments, ctx):
    return await run_registry_tool('public.chembl.search', arguments, ctx)


async def public_chembl_read(arguments, ctx):
    return await run_registry_tool('public.chembl.read', arguments, ctx)


async def public_mavedb_search(arguments, ctx):
    return await run_registry_tool('public.mavedb.search', arguments, ctx)


async def public_mavedb_read(arguments, ctx):
    return await run_registry_tool('public.mavedb.read', arguments, ctx)


async def public_brenda_graph_search(arguments, ctx):
    return await run_registry_tool('public.brenda.graph_search', arguments, ctx)


def process_search(arguments, ctx):
    return run_lookup('process.search', arguments, ctx)


def process_entry(arguments, ctx):
    return run_lookup('process.entry', arguments, ctx)


def process_sources(arguments, ctx):
    return run_lookup('process.sources', arguments, ctx)


TOOLS = {
    'state_query': state_query,
    'source_read': source_read,
    'source_locate': source_locate,
    'source_sequence_references': source_sequence_references,
    'source_experimental_records': source_experimental_records,
    'source_archive_members': source_archive_members,
    'source_archive_extract': source_archive_extract,
    'source_pdf_info': source_pdf_info,
    'source_pdf_text': source_pdf_text,
    'source_pdf_page': source_pdf_page,
    'public_literature_search': public_literature_search,
    'public_literature_read': public_literature_read,
    'public_literature_sequence_identity': public_literature_sequence_identity,
    'public_ncbi_search': public_ncbi_search,
    'public_ncbi_sequence': public_ncbi_sequence,
    'public_taxonomy': public_taxonomy,
    'public_pmc_versions': public_pmc_versions,
    'public_pmc_files': public_pmc_files,
    'public_pmc_asset': public_pmc_asset,
    'public_sabiork_search': public_sabiork_search,
    'public_sabiork_read': public_sabiork_read,
    'public_brenda_search': public_brenda_search,
    'public_brenda_read': public_brenda_read,
    'public_bioassay_search': public_bioassay_search,
    'public_bioassay_read': public_bioassay_read,
    'public_chembl_search': public_chembl_search,
    'public_chembl_read': public_chembl_read,
    'public_mavedb_search': public_mavedb_search,
    'public_mavedb_read': public_mavedb_read,
    'public_brenda_graph_search': public_brenda_graph_search,
    'process_search': process_search,
    'process_entry': process_entry,
    'process_sources': process_sources,
    'process_revise': process_revise, 'reason': reason}


THOUGHT_FIELDS = ('id', 'name', 'description', 'use_when', 'live_alternatives', 'decision_guidance',
                  'outcome_contingencies', 'boundary')


def child_options():
    """The children the model may select: slot and description (the old ``child_option_information``, over this
    episode's own slots)."""
    return [{'slot': slot, 'description': CHILD_DESCRIPTIONS[slot]} for slot in CHILD_SLOTS]


def instructions(goal_text, *, knowledge):
    """The old task_instructions.instructions: the investigation text, the selected axis entry's goal text, the
    reasoning-commit requirement, the tool-knowledge text when it is offered, the child text. The decision-exchange
    paragraph, the pending-delivery paragraph, the wait paragraphs and the redeliver_report text are not carried:
    no such action exists."""
    text = replace_span(INSTRUCTIONS, HISTORY_START, HISTORY_END, HISTORY_GUIDANCE)
    text += '\n' + goal_text
    if knowledge is not None:
        text += KNOWLEDGE_INSTRUCTIONS
    return text + CHILD_GUIDANCE


def decide(summary, ctx):
    """Ask the model for the next tool or child, shown the commission, the evidence-axis and thought-pattern
    guidance, the working state, the records it holds, the finding progress and its credit definition, its own
    outcomes, the children's returns, the tools, the measured time and the yield table (the old decision inputs
    and the head's ``decision_context``, over this episode's summary).

    Not carried: ``pending_work``, ``report_deliveries``, the visual evidence of ``image.view``,
    ``job_episode_options``, the resource and execution contexts and the native-event contexts (their sources are
    old-runner or job machinery with no module in the library)."""
    library = open_library(ctx.settings)
    axis_view, goal_text = axis_entry(library, summary['selection'])
    thought = library.resolve(summary['selection']['thought_pattern'])
    names = offered(summary)
    progress = summary['progress']
    knowledge_directory = ctx.settings['knowledge_library_directory']
    context = {'goal': GOAL, 'scope': summary['scope'], 'proposed_annotation_ref': summary['proposed_annotation_ref'],
               'evidence_task': summary['evidence_task'], 'constraints': summary['constraints'],
               'revision_origin': summary['revision_origin'],
               'experimental_activity_evidence': {
                   'selection': summary['selection'], 'evidence_axis': axis_view,
                   'thought_pattern': {name: thought[name] for name in THOUGHT_FIELDS if name in thought},
                   'tools': [item['name'] for item in summary['selection']['child_tool_info']],
                   'permitted_children': list(CHILD_SLOTS)},
               'working_state': summary['working_state'], 'visible_record_refs': summary['held_record_refs'],
               'current_credit': progress['credit'],
               'investigation_progress': {key: progress[key] for key in
                                          ('retained_finding_count', 'inactive_dependencies', 'detail_pages')},
               'credit_binding': summary['credit_binding'], 'own_outcomes': summary['own_outcomes'],
               'last_local_outcome': summary['last_local_outcome'], 'child_returns': summary['child_returns'],
               'child_options': child_options(), 'tools': catalog(names),
               'time_accounting': time_accounting(ctx.clock.progress_time)}
    context = extend_context(context, {
        'action_yields': summary['action_yields'],
        'tool_knowledge': None if knowledge_directory is None else ToolKnowledge(knowledge_directory).context()},
        conflict='initial_binding_context_field_conflict')
    return ModelRequest('REASONING', instructions(goal_text, knowledge=context.get('tool_knowledge')), context,
                        strict_output_schema(selection_schema(names), **TRANSPORT))


def action(response, summary, records, ctx):
    """Turn the model's answer into one tool call or one child commission, as given. An answer that cannot be made
    into a command (it does not fit its schema) gets a validity fix: one model call for the same command in a valid
    form. The commission of a child is made and checked in ``msg_to_child``."""
    names = offered(summary)
    schema = selection_schema(names)
    try:
        answer = decode_strict_output(response, schema, **TRANSPORT)
    except ModelOutputError:
        answer = None
    answer = valid_answer('decide', answer, schema, lambda answer: [])
    selection = answer['selection']
    if selection['kind'] == 'child':
        return ChildCall(selection['slot'], {})
    reasoning = {} if selection['tool'] != 'reason' else {
        'reasoning_schema': summary['reasoning_schema'],
        'reasoning_context': {'scope': summary['scope'], 'proposed_annotation_ref': summary['proposed_annotation_ref'],
                              'evidence_task': summary['evidence_task'], 'working_state': summary['working_state'],
                              'visible_record_refs': summary['held_record_refs']}}
    return ToolCall(selection['tool'], {'arguments': selection['arguments'], 'scope': summary['scope'],
                                        'selection': summary['selection'],
                                        'proposed_annotation_ref': summary['proposed_annotation_ref'], **reasoning})
