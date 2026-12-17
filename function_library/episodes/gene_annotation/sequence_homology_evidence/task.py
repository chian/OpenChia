"""The task of the A101 head: one model-selected unit per decision. The model investigates the assigned subject with
the selected tools of its commission (``execute_selected_tool``), its own two tools and
commissions its children. It never ends the Episode: only the yield controller does.

Tools. ``execute_selected_tool`` dispatches a tool the commission
selected to the library's ``ToolRegistry``, called with ``ctx.store`` (a tool name here has lowercase letters, digits
and underscores, so the selected name travels as an argument). ``pairwise_blast`` is this episode's own defined tool:
the model fills out one request (the query, the reference sequence record, the program and a bound resource, each
from a fixed set). An answer that cannot be made into a command gets one validity fix (``action``); the request
runs as one unit (``pairwise_blast_comparison``: the search, the
fetch of its report and the grading). The graded comparison is counted by the credit as soon as its sheet is saved (the
reference sequence is a candidate; ``CREDIT_TEXT`` says how the credit counts).

Children. The head's child episodes in the A101 tree are ``bvbrc_blast``, ``bvbrc_msa``, ``bvbrc_metacats`` and ``all_vs_all``
(HMMER later). A child is declared in ``CHILD_SLOTS`` when its episode is built (the runner
refuses a declared slot with no episode behind it), together with its commission's form in ``messages/msg_to_child.py``. The model is the
router: for a child it answers with the slot. What the child is told is not a decision of the task: the commission's form
(``commission_fields``) is filled where the message is made, and ``msg_to_child`` builds the child's
assignment, in the child's own form, from the filled form and the summary. A slot is offered while its commission can
be stated from what this episode holds. A BV-BRC job a child launched and returned parked is always finished
(``resume_action``: the episode does not stop while one is parked, and once it is due, or when nothing else is worth its
cost, its resume is the unit; the rule is the system's, ``method_loop.episode_type``). The service ``job_access`` is read for the bound resources a commission or a
tool may name (``bound_resources``).

Settings: ``process_library_directory`` (the frozen process library), ``tool_library_directory`` (the frozen
scientific tool library), ``tool_registry`` (the keyword settings of the library's ``ToolRegistry``),
``blast_executable_directory`` (the directory that holds the BLAST programs) and ``yield_bindings``
(``yield_estimator.py``)."""
from jsonschema import ValidationError

from episode_runtime import ChildCall, CustodyError, ModelRequest, ToolCall

from function_library.gene_annotation_episode.domain import ContractError
from function_library.tools.annotation_settling import settle_annotations
from function_library.configuration.sequence_homology_evidence_process_options import (
    SequenceHomologyEvidenceLibrary,
    evidence_axis_instruction_view,
)
from function_library.instructions.instruction_spans import replace_span
from function_library.instructions.sequence_homology_evidence_evidence_axis_instructions import (
    VERSION as INSTRUCTION_VERSION,
    instruction_view,
)
from function_library.forms.sequence_homology_evidence_evidence_axis_contracts import VERSION as EVIDENCE_AXIS_VERSION
from function_library.literature.sequence_homology_evidence_literature_investigation_prompt import INSTRUCTIONS
from function_library.forms.sequence_homology_evidence_boundary_validation import ModelOutputError
from function_library.model_exchange.presentation import extend_context
from function_library.model_exchange.validity_fix import form_problems, valid_answer
from function_library.model_exchange.sequence_homology_evidence_action_transport import (
    decode_response,
    generation_schema,
)
from function_library.records.progress_views import time_accounting
from function_library.records.construction_records import selection_fields
from function_library.records.sequence_homology_evidence_domain import obj
from function_library.tools.sequence_homology_evidence_tools import ToolRegistry
from function_library.tools.bvbrc_job_child import seconds_between
from function_library.tools.pairwise_blast_comparison import PROGRAM_MOLECULES, pairwise_blast_comparison
from function_library.tools.hmmer_profile_scan import hmmer_profile_scan
from function_library.tools.tool_catalog import ScientificToolLibrary
from function_library.tools.unit_outcomes import failure_outcome

from .credit import best_arguments
from .goal import GOAL
from .messages.msg_to_child import commission_fields

HEAD = 'sequence_homology_evidence'
# The child episodes that are built, by slot. A child is added here with its entries in
# ``CHILD_DESCRIPTIONS`` and ``SELECTABLE`` and its form and builder in ``messages/msg_to_child.py``.
CHILD_SLOTS = {'bvbrc_blast': 'sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast',
               'bvbrc_msa': 'sequence_homology_evidence/bvbrc_msa',
               'bvbrc_metacats': 'sequence_homology_evidence/bvbrc_metacats',
               'all_vs_all': 'sequence_homology_evidence/all_vs_all'}
SERVICES = ('job_access',)

# The common tool names a selected tool may not reuse.
COMMON_TOOLS = ('process.search', 'process.entry', 'process.sources', 'process.tools', 'knowledge.search',
                'knowledge.entry', 'knowledge.read', 'episode.history', 'episode.credit',
                'episode.annotation_score', 'episode.monitoring_information', 'episode.estimate_wait',
                'shared.request_information', 'shared.publish_information', 'shared.resolve_information_need',
                'shared.read_information', 'shared.list_information')
# The old ``scientific_operations``: these two tools were given the records this episode received.
RECEIVED_RECORD_READERS = ('result.blast.hsp', 'source.locate')
TEXT = {'type': 'string', 'minLength': 1}
OPEN = {'anyOf': [{'type': 'object'}]}   # an object the host validates; the provider carries it as JSON text
THOUGHT_FIELDS = ('id', 'name', 'description', 'use_when', 'live_alternatives', 'decision_guidance',
                  'outcome_contingencies', 'boundary')
# The optional return fields a commission may select from what the child declares (read from the child's own
# ``RETURN_FORM``); credit and finding are always returned. A child's entry is added with its commission.
SELECTABLE = {'bvbrc_blast': [], 'bvbrc_msa': [], 'bvbrc_metacats': [], 'all_vs_all': []}
# The lists of record references of a unit's outcome and of a child's report (``counted``).
REF_LISTS = ('record_refs', 'graded_refs', 'check_refs', 'closure_refs', 'handoff_refs')

# The two bodies the old ``ScientificGoal.instructions`` appended after the goal text, by the entry version of the
# selected evidence axis (instruction text, unchanged).
INSTRUCTION_ENTRY_BODY = "Determine what the supplied target does within the parent's assigned question, scope and constraints. Start with the supplied sequence, selected file contents or snippets, preserving their boundaries, completeness and known context. No initial candidate annotation or publicly searchable name is required. Possible functions can emerge from the evidence and be compared or revised. Apply the complete selected investigation instructions and thought-pattern guidance on every decision. Use actual outcomes and received child results to choose and revise your approach. Selected instructions describe how to investigate; they are not evidence about this target. Preserve the measured subject, conditions, controls, native measurements, uncertainty and limits of inference when interpreting evidence. Missing information remains unknown.\n\nChoose an available tool action or commission one of the offered children (child_options) by choosing the controlled fields of its commission; code builds the child's assignment from your choices. Use only the selected actual tools and their supplied resource instructions; choose callable operands through the declared response contract. Preserve the parent's exact requested result meanings and allowed values. Recorded facts come from actual records. Keep inherited information distinct from new findings and completed work distinct from attempts. Return valid partial findings and specific failures through the requested form.\n\nKeep the assigned evidence axis, thought pattern and selected tools for this episode. Children own their iterative choices. The configured controller owns continuation. Waiting and unchanged observations do not manufacture progress."
EVIDENCE_AXIS_BODY = "Investigate the parent's assigned scientific problem iteratively in the shared Episode loop. The selected scientific support proposition and operands define the support problem; the thought pattern supplies alternatives and outcome-sensitive guidance; the selected real tools supply their exact callable contracts. Choose your own actions using actual outcomes and received child forms. The selection is no prescribed sequence or automatic compatibility verdict. Library sources are instruction provenance, not scientific evidence about this target. Inspect actual source subjects, conditions and target applicability before interpreting evidence. annotation_support_routes describes the actual separately bound annotation policy's kind dispatch. An unmapped kind has no base-axis mapping in that known policy. Unavailable metadata means this reader cannot declare the bound policy; it is no verdict on evidence or the actual score. Metadata itself earns no credit and never replaces or filters the actual projectors, annotation formula or continuation rule. Keep the parent's objective, scope, constraints and exact typed form; support metadata never adds form fields or scoring axes. Keep the originally assigned scientific support, thought pattern and selected tool set throughout this episode. Only retrieved actual tools are available; their descriptions do not grant execution. The configured controller owns continuation."

HISTORY_START = 'On a fresh provider conversation,'
HISTORY_END = 'Do not execute native provider tools.'
HISTORY_GUIDANCE = ('Your own earlier outcomes are shown to you as own_outcomes, one row per completed unit, with '
                    'the number of records each produced; a failed or invalid outcome is shown with its feedback. Your '
                    'children\'s reports are in child_reports. Reading them creates no completed action or '
                    'observation and does not execute or credit the historical work again.\n')
# What the credit is, in plain words, as every description of an action that earns it states it (``candidates`` of
# the context is its data).
CREDIT_TEXT = ('Your credit counts possible annotations (candidates). A candidate found with positive evidence is '
               'admitted to the list and earns its score; a possible annotation with no positive evidence is not on '
               'the list. A test also earns the difference of the moves of the scores of the top two candidates '
               'already on the list that it measures (those two, no other pair). A repeat earns nothing.')
PAIRWISE_TOOL = 'pairwise_blast'
PROFILE_TOOL = 'hmmer_profile_scan'
DESCRIPTIONS = {
    PROFILE_TOOL: ('Scan one protein sequence of your scope against a database of protein family profiles (HMMER '
                   'hmmscan) on a local resource. No reference sequence is needed: the database holds one trained '
                   'profile per family, each with its own trained reporting threshold. Fill out the three fields of '
                   'its request: query_ref (a protein sequence of your scope), database (a profile database of the '
                   'schema) and resource_id (a local resource of bound_resources). A request runs as one unit, with no second call: code runs the '
                   'scan, fetches its report and tables and grades them. The completed outcome lists each family '
                   'that passed its own threshold: its reference record, its accession and name in the profile '
                   'database, and for each matched domain the interval of your sequence, the bit score, the '
                   'independent E-value, the fraction of the profile that is paired and the match strength. A scan '
                   'that matched no family is completed with no family. A scan you already hold would return the same result, so its forecast is zero. '
                   'The grading is automatic: each matched family is a candidate (vocabulary profile_family; its '
                   'accession and name are the profile database\'s) and is counted as soon as the unit completes. ' + CREDIT_TEXT + ' A failed outcome is a fault of the environment.'),
    PAIRWISE_TOOL: ('Compare one query sequence with one reference sequence by a pairwise BLAST on a local resource. Fill '
                    'out the four fields of its request: query_ref (a sequence of your scope), reference_ref (another '
                    'sequence record you hold; held_sequences gives each record with its molecule), program (blastp '
                    'compares a protein query with a protein reference, blastn nucleotide with nucleotide, blastx a '
                    'nucleotide query with a protein reference, tblastn a protein query with a nucleotide '
                    'reference, tblastx two nucleotide sequences in translation) and resource_id (a local resource '
                    'of bound_resources). A request runs '
                    'as one unit, with no second call: code runs the search, fetches its report and grades it. The '
                    'completed outcome shows the controlled features of the saved pairwise sheet (counts and '
                    'fractions of paired and identical residues, the two lengths, the native E-value with the '
                    'search-space context the report gives) and observation_refs: one alignment observation per '
                    'reported alignment, which you now hold. A comparison you already hold would return the same result, so its forecast is zero. The '
                    'grading is automatic: the reference sequence is a candidate (vocabulary reference_sequence) and is '
                    'counted as soon as the unit completes. ' + CREDIT_TEXT + ' A failed outcome is a fault of '
                    'the environment, not of your request.'),
}
# What every BV-BRC child's description says of a parked job (the system's rule, ``resume_action``).
PARKED_TEXT = ('A parked job is always finished: this episode does not end while one is parked; once its expected '
               'remaining seconds have passed, or when none of your other actions is worth its cost, code commissions '
               'its continuation (until extracted) as the next unit without asking you; before then you may do other '
               'work worth its cost.')
# What the model is told of each child it may commission: what the child does, the controlled fields of its
# commission (filled where the message is made; code builds the child's assignment) and what comes back. A child's entry is
# added with its commission.
CHILD_DESCRIPTIONS = {
    'bvbrc_blast': (
        'Search one query sequence of your scope against a precomputed BV-BRC database through the BV-BRC application '
        'service (the Homology application, run on the owner\'s account): the identification of the query from the best '
        'hits of the database (when the search is extracted, each distinct product the hits carry is a candidate of vocabulary '
        'product, with the score of its hits\' alignments over your scope, and is counted as soon as the search is extracted; '
        'product is BV-BRC\'s name of a feature; a hit with no product names no candidate). ' + CREDIT_TEXT + ' Its commission has five fields, filled when the message to the child is made, not in your answer: query_ref (a sequence of '
        'your scope; held_sequences gives the molecule of each), program (only blastp is offered: a protein query against '
        'a protein database), database (bacteria-archaea holds the proteins of the '
        'reference and representative bacterial and archaeal genomes; viral-reference holds the proteins of the '
        'reference and representative viral genomes; neither holds the other\'s proteins. organism_candidates, when it '
        'is not empty, says which organism the query\'s DNA is from: the leading candidate taxon, the vaguer candidates on '
        'its lineage and its leading rival, each with its score; search the database that holds that kind of organism '
        'first. When it is empty nothing says which kind of organism the query is from), resource_id (a bvbrc resource of bound_resources) '
        'and until. While a child runs, you do nothing else: your next '
        'decision comes after it returns. What until means: with until launched the child estimates the duration, launches '
        'the search and returns at once; the search then keeps running at the service, you can use your other actions '
        'while it runs, and the child is said to be parked. ' + PARKED_TEXT + ' With until extracted the child follows the search '
        'to its end, waiting between status requests for as long as the search takes and extracts the result into the graded sheet; it is also how a '
        'parked search is continued: while bvbrc_searches shows a search of the query as outstanding, commissioning the '
        'child again with the same query, program, database and resource and until extracted continues that search and '
        'submits nothing (code passes back the records the child returned). What comes back: the state of the search '
        '(no_estimate, estimated, launched, finished, extracted or failed), the hit count, the controlled identification '
        'features of the graded sheet, the seconds estimated and observed, the last failure code and the credit. When the '
        'search is parked (parked true) the report is a wait notice: seconds_since_launch, estimated_seconds and '
        'expected_remaining_seconds (the estimate minus the seconds since the launch, not below zero, or the later '
        'revised figure of a status request), and bvbrc_searches keeps showing the search with the seconds since its launch '
        'and the seconds still expected as of each decision. bvbrc_searches shows each search with graded: a graded '
        'search made again would return the same result and earns nothing. The max potential and the forecast shown '
        'for bvbrc_blast are of the searches still to make: a query of your scope against a database with no graded '
        'search of it. They are zero when every such search is made.'),
    'bvbrc_msa': (
        'Align the target (a protein sequence of your scope) with sequences of several candidates of a graded BV-BRC '
        'database search you hold, through the BV-BRC application service (the MSA application, Muscle, protein, run on the '
        'owner\'s account). Code, not you, chooses the sequences: all the distinct sequences of the candidates you name, '
        'each in the group of its own hit\'s function name; you choose the candidates, not which sequences nor how many; '
        'the target is always in the alignment. When the alignment is extracted, code scores the target against each candidate group (the '
        'reference sequences of one function name; the target is in no group) with a position-specific scoring matrix: '
        'the group\'s sequences are weighted by position (Henikoff and Henikoff 1994), and for each alignment column where '
        'the target has a residue the score is the log2 of the group\'s weighted residue frequency, mixed with the '
        'background frequencies (BLOSUM62, pseudocount weight 80), over the background frequency, summed over the columns where '
        'the target and the group both have a residue (the group\'s own aligned region). '
        'For each candidate, the measurement in one more test, msa, is that score times a constant (it can be below 0). An alignment is one test and its search is its '
        'dataset: the alignments of one search earn together the largest test credit among them, so a later alignment of the '
        'same search with a different set of candidates earns only what it adds above the best of that search\'s alignments '
        'so far, and the same search with the same set of candidates again (a replicate) earns nothing; you cannot '
        'earn the alignment credit or the score twice. The most an alignment of a search can earn is bounded by the score a '
        'group of that many sequences could reach over the target\'s length, less the lowest it could reach for the pair that '
        'is differentiated, which is what its forecast max potential states. '
        'The top two candidates already on your list that undergo this test earn the difference of their moves. ' + CREDIT_TEXT + ' Its commission has five fields, filled when the message to the child is made, not in your answer: query_ref (a protein sequence of your scope), '
        'search_ref (a held graded BV-BRC search of that query; msa_options shows each with the product candidates you '
        'admitted from it), candidates (two or more of those product names, exactly as shown), resource_id (a bvbrc resource of bound_resources) and until. While a child runs, you do nothing else: your next decision comes after it returns. What until '
        'means: with until launched the child estimates the duration, launches the job and returns at once; the job then '
        'keeps running at the service, you can use your other actions while it runs, and the child is said to be parked. '
        + PARKED_TEXT + ' With until extracted the child follows the job to its end and extracts the alignment into the graded sheet; it is '
        'also how a parked job is continued: while bvbrc_msa_jobs shows a job as outstanding, commissioning the child again '
        'with the same fields and until extracted continues that job and submits nothing. What comes back: the state of the '
        'job (no_estimate, estimated, launched, finished, extracted or failed), the sequences, columns and candidates of the '
        'alignment, the seconds estimated and observed, the last failure code and the credit; when parked (parked true) a '
        'wait notice: seconds_since_launch, estimated_seconds and expected_remaining_seconds. The alignment is also kept as '
        'a labelled data product that a later '
        'child that needs an alignment is passed. An alignment of the same search with the same set of candidates already '
        'held would return the same result, so its forecast is zero.'),
    'all_vs_all': (
        'Put the target (a protein sequence of your scope) and the sequences of several candidates of a graded BV-BRC database search '
        'you hold in one set, search the set against itself with BLAST+ on a local resource (every sequence against all) and cluster '
        'it with MCL on the pairwise bit scores, to see where the target falls among each candidate\'s sequences. Code, not you, '
        'chooses the sequences: for each candidate you name, the hits of that search with the highest values (one per distinct '
        'sequence), the number per candidate you choose; the target is always in the set. The child\'s own model prepares the '
        'database, runs the all-against-all and tunes the clustering (the inflation and how the pairwise scores are contrasted), '
        'trying clusterings and committing one. The committed clustering is graded: for each candidate with sequences in the set, '
        'the measurement in one more test, cluster, is the share of that candidate\'s sequences that fall in the target\'s cluster '
        '(0 to 1; about 1 when they cluster with the target, 0 when none does). The top two candidates already on your list that undergo '
        'this test earn the difference of their moves. ' + CREDIT_TEXT + ' Its commission has four fields, filled when the message to the child is made, not in your answer: query_ref (a protein '
        'sequence of your scope), search_ref (a held graded BV-BRC search of that query; msa_options shows each with the product '
        'candidates you admitted from it), candidates (two or more of those product names, exactly as shown) and per_candidate (2 '
        'to 20 sequences of each). The child works to its end in this one commission '
        '(minutes on a local resource). What comes back: the state of the work (nothing_done, database_ready, matrix_ready, tried or '
        'clustered), the sequences and letters of the set, the pairs of the matrix, the number of tries, the committed clustering '
        '(inflation, contrast, cluster count, size of the target\'s cluster), the last failure code and the credit. The set, '
        'database, matrix and clusters are kept as labelled data products. A clustering is one test and its search is its '
        'dataset: the clusterings of one search earn together the largest test credit among them, so a later clustering of '
        'the same search earns only what it adds above the best of that search\'s clusterings so far; its forecast max potential '
        'is the most the test can earn (each candidate\'s entry weighted by its sequences, and the one pair of the top two) '
        'less that best, never below 0; while a grouping of your candidates is held, the most the test can earn is raised by '
        'one differential. A set already commissioned earns '
        'nothing again.'),
    'bvbrc_metacats': (
        'Test the alignment you hold with MetaCATS through the BV-BRC application service (the MetaCATS application, protein, '
        'run on the owner\'s account). The alignment must be a labelled data product of kind multiple_sequence_alignment that '
        'you hold (metacats_options shows each one MetaCATS can take, with its candidate groups). '
        'MetaCATS looks for the alignment positions where the sequences of different groups differ significantly (a '
        'chi-square test per position at the p-value 0.05, which is fixed and not your choice). Code, not you, builds the '
        'groups: one group per product candidate of the alignment, its members that candidate\'s reference sequences; the '
        'target is in no group, because it is what is being placed. When the result is extracted, for each significant '
        'position the residue counts per group and the target\'s residue are saved. It confirms the candidates\' conserved '
        'sites by comparing the families: code reads from the alignment the conserved sites of each candidate group (the alignment '
        'columns where the group\'s residues carry at least 2.5 bits of information, corrected for the small number of sequences, '
        'Schneider 1986; a conserved site whose residue differs from the residue another group conserves at the same column is a '
        'distinguishing site, identified by the target\'s residue position, the group\'s residue and the candidate); a site where a '
        'candidate\'s group keeps the target\'s own residue is confirmed when MetaCATS finds its position significant, and each candidate is '
        'measured by the target positions covered by its stretches (runs of its confirmed sites, consecutive sites at most 5 '
        'positions apart, from the first to the last site position inclusive) that no earlier analysis covered for it, '
        'divided by 70: an analysis of another alignment whose confirmed stretches cover only positions already covered adds nothing. '
        'A second analysis of the same '
        'alignment earns nothing. ' + CREDIT_TEXT +' Its commission has four fields, filled when the message to the child is made, not in your answer: query_ref (the alignment\'s target), '
        'alignment_ref (a row_ref of metacats_options), resource_id (a bvbrc resource of '
        'bound_resources) and until. While a child runs, you do nothing '
        'else: your next decision comes after it returns. What until means: with until launched the child estimates the '
        'duration, launches the job and returns at once; the job then keeps running at the service, you can use your other '
        'actions while it runs, and the child is said to be parked. ' + PARKED_TEXT + ' With until extracted the child follows the job to its '
        'end and extracts the result into the graded sheet; it is also how a parked job is continued: while '
        'bvbrc_metacats_jobs shows a job as outstanding, commissioning the child again with the same fields and until '
        'extracted continues that job and submits nothing. What comes back: the state of the job (no_estimate, estimated, '
        'launched, finished, extracted or failed), the groups, sequences, columns and significant positions, the seconds '
        'estimated and observed, the last failure code and the credit; when parked (parked true) a wait notice: '
        'seconds_since_launch, estimated_seconds and expected_remaining_seconds. The result is also kept as a labelled data '
        'product (an alignment position report). A report of the same groups already held would return the same '
        'result, so its forecast is zero.'),
}


def axis_entry(library, selection):
    """The old ``configuration._evidence_axis_view`` reading: the entry of the selected axis and its view."""
    entry = library.resolve(selection[selection_fields(selection)[0]])
    if entry.get('entry_version') == INSTRUCTION_VERSION:
        return entry, instruction_view(entry)
    if entry.get('entry_version') == EVIDENCE_AXIS_VERSION:
        return entry, evidence_axis_instruction_view(entry)
    raise ContractError('a101_evidence_axis_entry_invalid')


def replaces_default_instructions(library):
    """The old ``ScientificConfiguration.replaces_default_instructions``: every evidence axis of the library is a
    published instruction entry."""
    axes = [header['option_ref'] for header in library.headers() if header['option_ref']['slot'] == 'evidence_axis']
    return bool(axes) and all(library.resolve(ref).get('entry_version') == INSTRUCTION_VERSION for ref in axes)


def instructions(library, selection):
    """The investigation text (replaced by the goal text when every axis is a published instruction entry). The text
    lives in this episode's own files: no knowledge or launch instruction library is assembled into it."""
    entry, _ = axis_entry(library, selection)
    body = INSTRUCTION_ENTRY_BODY if entry.get('entry_version') == INSTRUCTION_VERSION else EVIDENCE_AXIS_BODY
    specialized = GOAL + '\n\n' + body
    if replaces_default_instructions(library):
        return specialized
    return replace_span(INSTRUCTIONS, HISTORY_START, HISTORY_END, HISTORY_GUIDANCE) + '\n' + specialized


def selected_tools(settings, selection):
    """The old ``tool_selection.catalog``: the direct-route tools of the selection, resolved from the tool library
    (a selected tool may not reuse a common tool name), without ``instructions`` and ``invocation_route``."""
    tools = ScientificToolLibrary(settings['tool_library_directory'])
    resolved = tools.resolve_invocations(selection['child_tool_info'])
    if any(row['name'] in COMMON_TOOLS for row in resolved):
        raise ContractError('scientific_primitive_uses_common_tool_name')
    direct = [row for row in resolved if row.get('invocation_route', {'kind': 'direct'})['kind'] == 'direct']
    return [{key: value for key, value in row.items() if key not in ('instructions', 'invocation_route')}
            for row in direct]


def bound_resources(ctx):
    """The resources bound to the job service, each with its kind, which a commission or a tool may name (read
    through the service's read handle, so the read is recorded with the decision)."""
    access = ctx.services['job_access']
    return {resource['resource_id']: resource['kind'] for resource in access.read('resources')}


def pairwise_options(summary, resources):
    """The request of the ``pairwise_blast`` tool, as the model fills it out: one option per program that can compare two
    held sequence records (the query of a molecule it takes, the reference of one it searches against) on a local
    resource, each field from a fixed set. Not offered while fewer than two sequence records are held or no local
    resource is bound."""
    held, local = summary['held_sequences'], [name for name, kind in resources.items() if kind == 'local']
    if len(held) < 2 or not local:
        return []
    return [obj({'kind': {'const': 'tool'}, 'tool': {'const': PAIRWISE_TOOL},
                 'arguments': obj({'query_ref': {'enum': [ref for ref, molecule in held.items() if molecule in queries]},
                                   'reference_ref': {'enum': [ref for ref, molecule in held.items() if molecule in references]},
                                   'program': {'const': program}, 'resource_id': {'enum': local}})})
            for program, (queries, references) in PROGRAM_MOLECULES.items()
            if any(molecule in queries for molecule in held.values()) and any(molecule in references for molecule in held.values())]


def profile_scan_options(summary, resources, databases):
    """The request of the ``hmmer_profile_scan`` tool, as the model fills it out: each field from a fixed set (the
    held protein sequence records, the configured profile databases, the local resources). Not offered while no profile
    database is configured, no protein sequence record is held or no local resource is bound."""
    proteins = [ref for ref, molecule in summary['held_sequences'].items() if molecule == 'protein']
    local = [name for name, kind in resources.items() if kind == 'local']
    if not databases or not proteins or not local:
        return []
    return [obj({'kind': {'const': 'tool'}, 'tool': {'const': PROFILE_TOOL},
                 'arguments': obj({'query_ref': {'enum': proteins}, 'database': {'enum': list(databases)},
                                   'resource_id': {'enum': local}})})]


def bvbrc_searches_view(searches, now, msa=False):
    """The BV-BRC searches this episode holds as the model sees them at ``now`` (the decision's recorded time): each with its
    state, whether it is outstanding, and for an outstanding one the seconds since its launch and the seconds still
    expected: the estimate recorded with its launch minus those seconds, not below zero. Facts, never a deadline."""
    shown = []
    for search in searches:
        keys = (('handoff_ref', 'resource_id', 'latest_state', 'outstanding', 'closed', 'estimated_seconds') if msa else
                ('handoff_ref', 'query_ref', 'program', 'database', 'resource_id', 'latest_state', 'outstanding',
                 'graded', 'estimated_seconds'))
        row = {key: search[key] for key in keys}
        if msa:
            row['identity'] = search['identity']
        if search['outstanding']:
            elapsed = seconds_between(search['launched_at'], now)
            row.update(seconds_since_launch=elapsed, expected_remaining_seconds=max(search['estimated_seconds'] - elapsed, 0.0))
        shown.append(row)
    return shown


def offered_children(summary, resources):
    """The children this decision offers: those whose commission this episode can state now."""
    return [slot for slot in CHILD_SLOTS if commission_fields(slot, summary, resources) is not None]


def child_option(slot):
    """One child the model may commission: the slot (what the child is told is made in ``messages/msg_to_child.py``)
    and ``selection``, the optional return fields the commission may select from what the
    child declares; a child that declares none has no ``selection`` (an array schema needs its ``items``, and an
    ``enum`` of no names admits nothing)."""
    properties = {'kind': {'const': 'episode_child'}, 'slot': {'const': slot}}
    if SELECTABLE[slot]:
        properties['selection'] = {'type': 'array', 'uniqueItems': True, 'items': {'enum': SELECTABLE[slot]}}
    return obj(properties, required=['kind', 'slot'])


def selection_schema(summary, tools, resources, databases):
    """What the model answers with: one selected tool, one pairwise comparison, one profile scan, or one child."""
    options = [obj({'kind': {'const': 'tool'}, 'tool': {'const': row['name']},
                    'arguments': row.get('input_schema', OPEN)}) for row in tools]
    options.extend(pairwise_options(summary, resources))
    options.extend(profile_scan_options(summary, resources, databases))
    options.extend(child_option(slot) for slot in offered_children(summary, resources))
    return obj({'selection': {'anyOf': options}})


def offered_actions(summary, ctx):
    """The action types this decision offers, by the names a unit is recorded under (``ToolCall.name``, ``ChildCall.slot``):
    ``execute_selected_tool`` while the commission selects tools (every selected tool is run by this one
    tool); ``pairwise_blast`` and ``hmmer_profile_scan`` while their options are offered; and each child slot offered.
    Built from the functions ``decide`` offers the model with (``selected_tools``, ``pairwise_options``,
    ``profile_scan_options``, ``offered_children``)."""
    tools = selected_tools(ctx.settings, summary['selection'])
    resources = bound_resources(ctx)
    names = []
    if tools:
        names.append('execute_selected_tool')
    if pairwise_options(summary, resources):
        names.append(PAIRWISE_TOOL)
    if profile_scan_options(summary, resources, ctx.settings.get('profile_databases', {})):
        names.append(PROFILE_TOOL)
    return names + offered_children(summary, resources)


def parked_jobs(summary):
    """The BV-BRC jobs of this episode's children that are parked (outstanding: launched, no closure held, not shown
    failed or lost), each as ``(slot, job row)``, from the summary's views of the job ledger rows (``bvbrc_searches``,
    ``bvbrc_msa_jobs``, ``bvbrc_metacats_jobs``)."""
    return [(slot, job) for slot, view in (('bvbrc_blast', 'bvbrc_searches'), ('bvbrc_msa', 'bvbrc_msa_jobs'),
                                           ('bvbrc_metacats', 'bvbrc_metacats_jobs'))
            for job in summary[view] if job['outstanding']]


def resume_commission(slot, job, summary):
    """The commission that resumes the parked ``job`` of ``slot``: the job's own commission again with ``until``
    ``extracted`` (it submits nothing): for
    ``bvbrc_blast`` the search's query, program, database and resource; for ``bvbrc_msa`` the job's identity (target,
    search, candidates) and resource; for ``bvbrc_metacats`` the held
    alignment the job was launched from (its identity's ``alignment_ref``), its target and the resource."""
    if slot == 'bvbrc_blast':
        return {'query_ref': job['query_ref'], 'program': job['program'], 'database': job['database'],
                'resource_id': job['resource_id'], 'until': 'extracted'}
    if slot == 'bvbrc_msa':
        identity = job['identity']
        return {'query_ref': identity['query_ref'], 'search_ref': identity['search_ref'],
                'candidates': list(identity['candidates']),
                'resource_id': job['resource_id'], 'until': 'extracted'}
    (option,) = [item for item in summary['metacats_options'] if item['alignment_ref'] == job['identity']['alignment_ref']]
    return {'query_ref': option['query_ref'], 'alignment_ref': option['alignment_ref'], 'resource_id': job['resource_id'],
            'until': 'extracted'}


def resume_action(summary, records, ctx):
    """The resume this episode owes (``method_loop.episode_type``, step 3; the owner, 2026-11-21: "the head must finish
    parked jobs"): ``None`` while no child's BV-BRC job is parked, else the resume of one parked job as
    ``{'action_type': its slot, 'arguments': resume_commission(...), 'due': ...}``. ``due`` is True once the job's expected
    remaining seconds have passed: the estimate recorded with its launch minus the seconds from the launch to this
    decision's recorded time (the wait notice ``bvbrc_searches_view`` shows), at or below zero. The job chosen: the
    earliest launched among the due ones, else the earliest launched. While a job is parked the episode does not stop;
    once it is due its resume is the only action offered; before that the model may choose other work worth its cost,
    and when none is worth it the resume is taken in place of a stop (the system's rule)."""
    parked = parked_jobs(summary)
    if not parked:
        return None
    remaining = lambda job: job['estimated_seconds'] - seconds_between(job['launched_at'], ctx.clock.now)
    due = [(slot, job) for slot, job in parked if remaining(job) <= 0]
    slot, job = min(due or parked, key=lambda item: item[1]['launched_at'])
    arguments = resume_commission(slot, job, summary)
    return {'action_type': slot, 'arguments': arguments, 'due': bool(due)}


def counted(row):
    """``row`` (a unit's outcome or a child's report) as the model is shown it: the count of each list of record
    references in place of the list."""
    return {(name.removesuffix('s') + '_count' if name in REF_LISTS else name):
            (len(value) if name in REF_LISTS else value) for name, value in row.items()}


def reported(row):
    """A child's report as the model is shown it: ``counted``, and of a database search's identification the number of
    its functions in place of their list (``candidates`` has them with their scores)."""
    row = counted(row)
    found = row['finding'].get('identification')
    if found is None:
        return row
    return {**row, 'finding': {**row['finding'], 'identification': {
        **{name: value for name, value in found.items() if name != 'functions'},
        'function_count': len(found['functions'])}}}


def decide(summary, ctx):
    """Ask the model for the next unit, shown what the choice of it reads: the goal, the selected process library
    entries, the candidates, its own outcomes and its children's reports (``counted``, ``reported``), what it holds
    that an action names or that is already done, the tools and children it may use, the measured time and the yield
    table."""
    settings = ctx.settings
    library = SequenceHomologyEvidenceLibrary(settings['process_library_directory'])
    selection = summary['selection']
    _, axis_view = axis_entry(library, selection)
    thought = library.resolve(selection[selection_fields(selection)[1]])
    tools = selected_tools(settings, selection)
    resources = bound_resources(ctx)
    offered = offered_children(summary, resources)
    databases = settings.get('profile_databases', {})
    own = ([{'name': PAIRWISE_TOOL, 'description': DESCRIPTIONS[PAIRWISE_TOOL]}]
           if pairwise_options(summary, resources) else [])
    own += ([{'name': PROFILE_TOOL, 'description': DESCRIPTIONS[PROFILE_TOOL]}]
            if profile_scan_options(summary, resources, databases) else [])
    context = {
        'goal': GOAL, 'scope': summary['scope'],
        'sequence_homology_evidence': {
            'evidence_axis': axis_view,
            'thought_pattern': {name: thought[name] for name in THOUGHT_FIELDS if name in thought},
            'assignment': {'constraints': summary['constraints']}},
        'candidates': summary['candidates'],
        'own_outcomes': [counted(row) for row in summary['units']],
        'child_reports': [reported(row) for row in summary['child_reports']],
        'bound_resources': resources,
        'organism_candidates': summary['organism_candidates'],
        'held_sequences': summary['held_sequences'], 'held_comparisons': summary['held_comparisons'],
        'held_profile_scans': summary['held_profile_scans'],
        'bvbrc_searches': bvbrc_searches_view(summary['bvbrc_searches'], ctx.clock.now),
        'msa_options': summary['msa_options'],
        'bvbrc_msa_jobs': bvbrc_searches_view(summary['bvbrc_msa_jobs'], ctx.clock.now, msa=True),
        'held_alignments': summary['held_alignments'],
        'metacats_options': summary['metacats_options'],
        'bvbrc_metacats_jobs': bvbrc_searches_view(summary['bvbrc_metacats_jobs'], ctx.clock.now, msa=True),
        'held_clusterings': summary['held_clusterings'],
        'held_metacats': summary['held_metacats'],
        'tools': [*own, *tools],
        'child_options': [{'slot': slot, 'description': CHILD_DESCRIPTIONS[slot],
                           'selectable_return_fields': SELECTABLE[slot]} for slot in offered],
        'time_accounting': time_accounting(ctx.clock.progress_time)}
    context = extend_context(context, {
        'action_yields': summary['action_yields'],
        'service_outages': summary['service_outages'],
        'revision_origin': summary.get('revision_origin')}, conflict='initial_binding_context_field_conflict')
    return ModelRequest('REASONING', instructions(library, selection), context,
                        generation_schema(selection_schema(summary, tools, resources, databases)))


def action(response, summary, records, ctx):
    """Turn the model's answer into one tool call or one commission. An answer that cannot be made into a command (it
    does not fit the schema, names what this episode does not hold, or asks for what cannot be run) gets a validity
    fix by the model: the same command asked for again in a valid form until it is valid."""
    tools = selected_tools(ctx.settings, summary['selection'])
    resources = bound_resources(ctx)
    schema = selection_schema(summary, tools, resources, ctx.settings.get('profile_databases', {}))

    def problems(raw):
        try:
            decoded = decode_response(raw, schema)
        except ModelOutputError:
            return [{'at': [], 'rule': 'answer_does_not_parse'}]
        return form_problems(decoded, schema)

    response = valid_answer('decide', response, generation_schema(schema), problems)
    answer = decode_response(response, schema)
    selection = answer['selection']
    if selection['kind'] == 'episode_child':
        slot = selection['slot']
        arguments = {'resources': resources,
                     **{key: value for key, value in selection.items() if key not in ('kind', 'slot')}}
        best = best_arguments(summary, records, slot, ctx)
        if best is not None:
            arguments['best'] = best
        return ChildCall(slot, arguments)
    scope = summary['scope']
    if selection['tool'] in (PAIRWISE_TOOL, PROFILE_TOOL):
        return ToolCall(selection['tool'], {**selection['arguments'], 'scope': scope, 'organism': next(
            (row for row in summary['organism_candidates'] if row['role'] == 'leader'), None)})
    return ToolCall('execute_selected_tool', {'tool': selection['tool'], 'arguments': selection['arguments'],
                                              'scope': scope,
                                              'permitted_record_refs': (summary['held_record_refs']
                                                                        if selection['tool'] in RECEIVED_RECORD_READERS
                                                                        else None)})


async def execute_selected_tool(arguments, ctx):
    """The old ``scientific_operations.execute`` dispatch of a selected tool to the services' tool executor, over
    the library's ``ToolRegistry`` handed ``ctx.store``. An argument or reference error is an ``invalid`` outcome
    and a failed operation a ``failed`` one; both are outcomes that enter the iterator, as before. The old
    ``authenticate_source_byte_operands`` of the material and source tools was a callback of the old runner and is
    not in this episode's files."""
    registry = ToolRegistry(ctx.store, **ctx.settings['tool_registry'])
    permitted = arguments['permitted_record_refs']
    try:
        return await registry.execute_async(arguments['tool'], arguments['arguments'], scope=arguments['scope'],
                                            operation_key=ctx.operation_key,
                                            permitted_record_refs=None if permitted is None else tuple(permitted))
    except CustodyError:
        raise
    except (ContractError, ValueError, ValidationError) as error:
        return {'status': 'invalid', 'record_refs': [], 'changed_record_refs': [], 'result': None,
                'feedback': {'category': 'arguments_or_reference', 'code': str(error),
                             **({'detail': error.detail} if getattr(error, 'detail', None) else {})}}
    except Exception as error:   # the old record_execution_failure: a failed selected operation is an outcome
        return failure_outcome(ctx.store, error, category='episode_execution', cause_code='selected_operation_failed')


async def pairwise_blast(arguments, ctx):
    """One pairwise comparison as one unit: run, fetch and grade, by the library's one function, then the settling of
    the annotations (``settle_annotations``). The arguments are the model's four controlled choices."""
    compared = await pairwise_blast_comparison(
        ctx, program=arguments['program'], query_ref=arguments['query_ref'], reference_ref=arguments['reference_ref'],
        resource_id=arguments['resource_id'], executable_directory=ctx.settings['blast_executable_directory'])
    if compared['status'] != 'completed':
        return compared
    settled = await settle_annotations(ctx, scope=arguments['scope'], organism=arguments['organism'])
    return {**compared, 'record_refs': [*compared['record_refs'], *settled],
            'changed_record_refs': [*compared['changed_record_refs'], *settled]}


async def profile_scan(arguments, ctx):
    """One profile scan as one unit: run, fetch and grade, by the library's one function, then the settling of the
    annotations (``settle_annotations``). The arguments are the model's three controlled choices; the database's
    manifest and the programs' directory are settings."""
    scanned = await hmmer_profile_scan(
        ctx, query_ref=arguments['query_ref'], database=arguments['database'], resource_id=arguments['resource_id'],
        executable_directory=ctx.settings['hmmer_executable_directory'],
        manifest_path=ctx.settings['profile_databases'][arguments['database']])
    if scanned['status'] != 'completed':
        return scanned
    settled = await settle_annotations(ctx, scope=arguments['scope'], organism=arguments['organism'])
    return {**scanned, 'record_refs': [*scanned['record_refs'], *settled],
            'changed_record_refs': [*scanned['changed_record_refs'], *settled]}


TOOLS = {'execute_selected_tool': execute_selected_tool, PAIRWISE_TOOL: pairwise_blast, PROFILE_TOOL: profile_scan}
