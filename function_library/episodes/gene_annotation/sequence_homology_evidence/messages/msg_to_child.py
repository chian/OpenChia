
"""The commission of each child, made here (the owner, 2026-11-27: "building the message is part of the message passing
design. You have to decide what message to pass"). The task names the child; this file fills the commission's form
(``commission_fields``: a subject of the scope, a program and a hosted database of fixed sets, a number in a range, a
bound API resource): a field the form leaves one value for is filled by code, the others by this episode's model
(``filled_form``: asked, checked, and asked again for a valid form while it does not fit). The child's assignment, in the
child's own form, is then built by code from the filled form and this episode's summary. A commission is controlled data
only: the objective is this episode's own fixed text for the slot and the message is the filled form. A commission that
already states every field (the system's resume of a parked job: the job's own commission again) is passed as it is. A

commission the child does not admit fails (no check here).
Every record the child's code reads is named in a ``record_refs`` field of the assignment: the query subject record and,
in ``input_refs``, every held record it names, and those name in turn (a subject and its sequence artifact: ``_custody``
over the summary's ``named_refs``). When this episode holds an outstanding search of the query that the commission
names (``summary['bvbrc_searches']``), the commission continues it and code passes back, in custody, the records the
child returned for it: its handoff, status and closure records (the rows and what they name, as held). The credit units
are this episode's ``child_credit_units``: ``handoff_unit`` for the handoff, ``information_unit`` for a status request
that shows something new and ``acquired_record_unit`` for the graded result.

Required return fields: of a BV-BRC child, every kind of record the child returns for its job (handoff, status, closure and
graded records), so that this episode holds the job's rows, reads its state from them and can pass them back on a later
visit; of ``all_vs_all``, which waits for and closes its own jobs inside its units, the graded records only (its labelled
products and the committed clustering), so none of its job rows, and none of the files they name, reach this episode."""
from episode_runtime import ChildMessage

from function_library.grading.candidate_measurements import ALIGNMENT_KIND, REPORT_KIND
from function_library.model_exchange.validity_fix import filled_form, missing
from function_library.records.sequence_homology_evidence_domain import obj
from function_library.tools import all_vs_all_run as all_vs_all
from function_library.tools import bvbrc_blast_search as bvbrc
from function_library.tools import bvbrc_msa_alignment as msa

ANALYSIS_KIND = 'database_search'

# The objective of each commission: this episode's own text, never the model's.
OBJECTIVES = {
    'bvbrc_blast': 'Search the query sequence against the precomputed BV-BRC database through the BV-BRC application '
                   'service, in this one commission: estimate the duration, launch the search, monitor it until the '
                   'service has ended it and extract the graded result, and return what it established.',
    'bvbrc_msa': 'Align the target with all the distinct sequences of the chosen candidates of the held graded BV-BRC search through '
                 'the BV-BRC application service: estimate the duration, launch the alignment, monitor it until the '
                 'service has ended it and extract the graded alignment, and return what it established.',
    'all_vs_all': 'Put the target and the sequences of the chosen candidates of the held graded BV-BRC search in one set, search it '
                  'against itself with BLAST+ on a local resource, tune and commit a clustering of the pairwise bit scores, and '
                  'return what it established: the labelled data products and the graded clustering.',
    'bvbrc_metacats': 'Test the held alignment with MetaCATS through the BV-BRC application service, with groups built by '
                      'code from its candidates and the target in none: estimate the duration, launch the job, monitor it '
                      'until the service has ended it and extract the graded result, and return what it established.',
}
# The return fields every commission of a slot selects.
REQUIRED_RETURN = {
    'bvbrc_blast': ('execution_handoff_refs', 'check_refs', 'closure_refs', 'graded_refs'),
    'bvbrc_msa': ('execution_handoff_refs', 'check_refs', 'closure_refs', 'graded_refs'),
    'bvbrc_metacats': ('execution_handoff_refs', 'check_refs', 'closure_refs', 'graded_refs'),
    'all_vs_all': ('graded_refs',),
}


# The programs the head commissions: those its credit can score. The A101 subscore (``route_native_grading``) scores the
# sheet of a ``blastp`` search; for any other program it raises (``a101_translated_or_nucleotide_map_not_bound``,
# ``a101_original_protein_mapping_required``), which would end the run (offline run O3). The child itself takes every
# program of the service.
COMMISSION_PROGRAMS = ('blastp',)
# The fields of each commission's form.
FIELDS = {'bvbrc_blast': ('query_ref', 'program', 'database', 'resource_id', 'until'),
          'bvbrc_msa': ('query_ref', 'search_ref', 'candidates', 'resource_id', 'until'),
          'bvbrc_metacats': ('query_ref', 'alignment_ref', 'resource_id', 'until'),
          'all_vs_all': ('query_ref', 'search_ref', 'candidates', 'per_candidate')}
# What this episode's model is told when it fills a commission's form.
FILLING = ('This episode has decided to commission its child. Fill the commission\'s form: what the child is asked to work '
           'on. settled holds the fields of the form that leave no choice; best_commission, when shown, is the commission '
           'this episode\'s credit max potential for the step is of; the other entries are what this episode holds '
           'that the choice reads. Controlled values only, each from what the form allows. ')
UNTIL_TEXT = ('until: launched (the child estimates the duration, launches the job and returns at once; the job keeps '
              'running at the service and is collected later) or extracted (the child follows the job to its graded '
              'result). Once the other fields are filled, you are asked for until only when they start a new job: a '
              'commission that continues a running job is always followed to its result, so its until is extracted.')
FORM_TEXT = {
    'bvbrc_blast': 'The child searches the query against one precomputed BV-BRC database. database: bacteria-archaea holds '
                   'the proteins of the reference and representative bacterial and archaeal genomes; viral-reference '
                   'holds those of the reference and representative viral genomes; neither holds the other\'s. '
                   'bvbrc_searches shows the searches already sent, each with its query and its database. One with '
                   'outstanding true is still running: choosing its database continues it and sends nothing new. One '
                   'with graded true has its result held: the same search again would return the same result and earns '
                   'nothing. What can still earn is a database with no graded search of the query. organism_candidates, '
                   'when not empty, says which organism the query\'s DNA is from: the database that holds that kind of '
                   'organism is searched first; once its search is graded, the other database is the one still to '
                   'search. ' + UNTIL_TEXT,
    'bvbrc_msa': 'The child aligns the target with all the distinct sequences of the candidates named, each in the group '
                 'of its own hit\'s function name; code takes them from the held graded search, no number is chosen. '
                 'search_ref: a held graded search of the query; candidates: two or more of the product names admitted '
                 'from it (msa_options), exactly as shown. An alignment earns by the score of the target against each '
                 'candidate group (a position-specific scoring matrix over the group\'s sequences, in the columns where the target and the group both have a residue, times a constant; it can be below 0): '
                 'held_alignments, jobs and commissioned show what was already aligned. '
                 'An alignment is one test and its search is its dataset: an alignment of the same search with a different '
                 'set of candidates earns only what it adds above the best of that search\'s alignments so far; the same '
                 'search with the same set of candidates again earns nothing. '
                 + UNTIL_TEXT,
    'bvbrc_metacats': 'The child tests one held alignment with MetaCATS, with groups built by code from its candidates. '
                      'alignment_ref: a row of metacats_options. A report earns by the target positions its confirmed stretches newly cover (divided by 70): '
                      'held_metacats, jobs and commissioned show what was already analysed. ' + UNTIL_TEXT,
    'all_vs_all': 'The child puts the target and sequences of the candidates named (code takes them from the held graded '
                  'search, per_candidate of each) in one set, searches the set against itself and clusters it. search_ref, '
                  'candidates and per_candidate as msa_options shows them; held_clusterings and commissioned show the sets '
                  'already clustered.',
}


def bvbrc_blast_fields(summary, resources):
    """The commission of ``bvbrc_blast``: the query among the scope's held sequences, the program, the precomputed BV-BRC
    database and the BV-BRC resource, each from a fixed set. Not offered while the scope holds no protein sequence (the
    program takes protein queries) or no BV-BRC resource is bound."""
    queries = [ref for ref in summary['targets'] if summary['held_sequences'].get(ref) == 'protein']
    services = [name for name, kind in resources.items() if kind == bvbrc.ROUTE_KIND]
    if not queries or not services:
        return None
    properties = {'query_ref': {'enum': queries}, 'program': {'enum': list(COMMISSION_PROGRAMS)},
                  'database': {'enum': list(bvbrc.DATABASES)}, 'resource_id': {'enum': services},
                  'until': {'enum': list(bvbrc.UNTIL)}}
    return properties, list(properties)


def bvbrc_msa_fields(summary, resources):
    """The commission of ``bvbrc_msa``: the target and the held graded BV-BRC search (each from the held ones that admit
    at least two product candidates for it), the candidates (two or more of the admitted names) and the BV-BRC resource,
    each from a fixed set. Not offered while no held graded BV-BRC search admits two
    product candidates or no BV-BRC resource is bound."""
    options = [item for item in summary['msa_options'] if len(item['candidates']) >= msa.MINIMUM_CANDIDATES
               and summary['held_sequences'].get(item['query_ref']) == 'protein']
    services = [name for name, kind in resources.items() if kind == bvbrc.ROUTE_KIND]
    if not options or not services:
        return None
    names = list(dict.fromkeys(name for item in options for name in item['candidates']))
    properties = {'query_ref': {'enum': list(dict.fromkeys(item['query_ref'] for item in options))},
                  'search_ref': {'enum': [item['search_ref'] for item in options]},
                  'candidates': {'type': 'array', 'uniqueItems': True, 'minItems': msa.MINIMUM_CANDIDATES,
                                 'items': {'enum': names}},
                  'resource_id': {'enum': services}, 'until': {'enum': list(bvbrc.UNTIL)}}
    return properties, list(properties)


def all_vs_all_fields(summary, resources):
    """The commission of ``all_vs_all``: the target and the held graded BV-BRC search (each from the held ones that admit at least
    two product candidates for it), the candidates (two or more of the admitted names) and the number of sequences per candidate. Not
    offered while no held graded BV-BRC search admits two product candidates. (The child runs on a local resource and its model
    chooses the clustering tuning: neither is a field of the commission.)"""
    options = [item for item in summary['msa_options'] if len(item['candidates']) >= all_vs_all.MINIMUM_CANDIDATES
               and summary['held_sequences'].get(item['query_ref']) == 'protein']
    if not options:
        return None
    names = list(dict.fromkeys(name for item in options for name in item['candidates']))
    properties = {'query_ref': {'enum': list(dict.fromkeys(item['query_ref'] for item in options))},
                  'search_ref': {'enum': [item['search_ref'] for item in options]},
                  'candidates': {'type': 'array', 'uniqueItems': True, 'minItems': all_vs_all.MINIMUM_CANDIDATES,
                                 'items': {'enum': names}},
                  'per_candidate': {'type': 'integer', 'minimum': all_vs_all.PER_CANDIDATE_RANGE[0],
                                    'maximum': all_vs_all.PER_CANDIDATE_RANGE[1]}}
    return properties, list(properties)


def bvbrc_metacats_fields(summary, resources):
    """The commission of ``bvbrc_metacats``: the alignment (a held data-product row of kind ``multiple_sequence_alignment``
    with at least two candidate groups of at least two sequences: ``metacats_options``), its target and the
    BV-BRC resource (the p-value is fixed, not a field), each from a fixed set. Not offered while no such alignment is held or no BV-BRC resource is bound."""
    options = summary['metacats_options']
    services = [name for name, kind in resources.items() if kind == bvbrc.ROUTE_KIND]
    if not options or not services:
        return None
    properties = {'query_ref': {'enum': list(dict.fromkeys(item['query_ref'] for item in options))},
                  'alignment_ref': {'enum': [item['alignment_ref'] for item in options]},
                  'resource_id': {'enum': services},
                  'until': {'enum': list(bvbrc.UNTIL)}}
    return properties, list(properties)


# The form of each commission: a function of (summary, resources) that returns ``(properties, required)`` of controlled
# values, or ``None`` while the commission cannot be stated.
COMMISSIONS = {'bvbrc_blast': bvbrc_blast_fields, 'bvbrc_msa': bvbrc_msa_fields, 'bvbrc_metacats': bvbrc_metacats_fields,
               'all_vs_all': all_vs_all_fields}


def commission_fields(slot, summary, resources):
    """The form of the commission of ``slot``, as ``(properties, required)``: controlled values only. ``None`` while
    this episode holds nothing the commission could be stated from: the task then does not offer the slot."""
    return COMMISSIONS[slot](summary, resources)


def _shown(slot, summary, settled, arguments):
    """What the filling of the commission's form reads: the settled fields, the candidate organisms, the commission the
    step's credit max potential is of (when the task's action gave one) and what this episode holds of that kind of
    work."""
    shown = {'settled': settled, 'organism_candidates': summary['organism_candidates']}
    if 'best' in arguments:
        shown['best_commission'] = arguments['best']
    made = [row['arguments'] for row in summary['units'] if row['kind'] == 'child' and row['slot'] == slot]
    if slot == 'bvbrc_blast':
        shown.update(held_sequences=summary['held_sequences'],
                     bvbrc_searches=[{name: row[name] for name in ('query_ref', 'program', 'database', 'latest_state',
                                                                   'outstanding', 'graded')}
                                     for row in summary['bvbrc_searches']])
    elif slot == 'bvbrc_metacats':
        shown.update(metacats_options=summary['metacats_options'], held_metacats=summary['held_metacats'],
                     jobs=[{name: job[name] for name in ('identity', 'latest_state', 'outstanding')}
                           for job in summary['bvbrc_metacats_jobs']], commissioned=made)
    else:
        shown.update(msa_options=summary['msa_options'], candidates=summary['candidates'], commissioned=made)
        if slot == 'bvbrc_msa':
            shown.update(held_alignments=summary['held_alignments'],
                         jobs=[{name: job[name] for name in ('identity', 'latest_state', 'outstanding')}
                               for job in summary['bvbrc_msa_jobs']])
        else:
            shown['held_clusterings'] = summary['held_clusterings']
    return shown


def _cannot_be(slot, form, summary):
    """The rows for what a form that fits its schema names that cannot be commissioned at all: a query the program does
    not take, a search that is not a held graded search of the query, a candidate not admitted from that search, a target
    that is not the alignment's. Never whether a commission that can run is worth making."""
    rows = []
    if slot in ('bvbrc_msa', 'all_vs_all'):
        options = [item for item in summary['msa_options'] if item['query_ref'] == form['query_ref']]
        search = [item for item in options if item['search_ref'] == form['search_ref']]
        if not search:
            rows.append(missing(['search_ref'], form['search_ref'], [item['search_ref'] for item in options]))
        rows.extend(missing(['candidates', index], name, search[0]['candidates'])
                    for index, name in enumerate(form['candidates']) if search and name not in search[0]['candidates'])
    if slot == 'bvbrc_metacats':
        (alignment,) = [item for item in summary['metacats_options'] if item['alignment_ref'] == form['alignment_ref']]
        if alignment['query_ref'] != form['query_ref']:
            rows.append(missing(['query_ref'], form['query_ref'], [alignment['query_ref']]))
    return rows


def _continues(slot, form, summary):
    """Whether the commission ``form`` (every field but ``until``) continues a job of this episode that is running: its
    ``until`` is then ``extracted``, the only step a running job can take (the job is already launched)."""
    if slot == 'bvbrc_blast':
        return any(search['query_ref'] == form['query_ref'] and search['outstanding']
                   for search in summary['bvbrc_searches'])
    if slot == 'bvbrc_msa':
        return any(job['outstanding'] and job['identity'] == {
            'query_ref': form['query_ref'], 'search_ref': form['search_ref'],
            'candidates': sorted(form['candidates'])} for job in summary['bvbrc_msa_jobs'])
    (alignment,) = [item for item in summary['metacats_options'] if item['alignment_ref'] == form['alignment_ref']]
    return any(job['outstanding'] and job['resource_id'] == form['resource_id']
               and job['identity']['groups_ref'] == alignment['groups_ref'] for job in summary['bvbrc_metacats_jobs'])


def _filled(slot, arguments, summary):
    """The commission's form, filled: as the arguments state it when they state every field (the system's resume of a
    parked job); else the fields with one possible value by code and the others by this episode's model."""
    if all(name in arguments for name in FIELDS[slot]):
        return {name: arguments[name] for name in FIELDS[slot]}
    properties, _ = commission_fields(slot, summary, arguments['resources'])
    settled = {name: field['enum'][0] for name, field in properties.items() if len(field.get('enum', ())) == 1}
    chosen = {name: field for name, field in properties.items() if name not in settled}
    asked = {name: field for name, field in chosen.items() if name != 'until'}
    if asked:
        settled.update(filled_form('message_to_child', FILLING + FORM_TEXT[slot], _shown(slot, summary, settled, arguments),
                                   obj(asked), lambda form: _cannot_be(slot, {**settled, **form}, summary)))
    if 'until' in chosen:
        if _continues(slot, settled, summary):
            settled['until'] = 'extracted'
        else:
            settled.update(filled_form('message_to_child', FILLING + FORM_TEXT[slot],
                                       _shown(slot, summary, settled, arguments), obj({'until': chosen['until']}),
                                       lambda form: []))
    return {name: settled[name] for name in FIELDS[slot]}


def _selection(slot, arguments):
    return tuple(dict.fromkeys([*REQUIRED_RETURN[slot], *arguments.get('selection', [])]))


def _custody(references, summary):
    """The held records ``references`` with every held record they name, and those name in turn (the summary's
    ``named_refs``): a pass carries only the records named, and the child's code follows the names (a subject to its
    sequence)."""
    found, pending = [], list(references)
    while pending:
        reference = pending.pop(0)
        if reference not in found:
            found.append(reference)
            pending.extend(summary['named_refs'].get(reference, []))
    return found


def _continued(assignment, job, summary):
    """The assignment of a commission that continues the held job ``job``: its handoff, status and closure rows, passed
    back, and in ``input_refs`` every held record the rows name (and those name in turn): the child returned them with
    the rows, so the head holds them and passes them back."""
    rows = [job['handoff_ref'], *job['check_refs'], *job['closure_refs']]
    assignment.update(handoff_refs=[job['handoff_ref']], check_refs=job['check_refs'], closure_refs=job['closure_refs'],
                      known_ended=job['known_ended'],
                      input_refs=list(dict.fromkeys([*assignment['input_refs'],
                                                     *(ref for ref in _custody(rows, summary) if ref not in rows)])))


def _bvbrc_blast(arguments, summary):
    """The assignment of one BV-BRC database search: the query and its sequence in custody, the program, the database,
    the resource, ``until`` and the three credit units. When the commission continues an outstanding search of the query
    (``summary['bvbrc_searches']``) code passes back, in custody, the records the child returned for it: its handoff and
    status records and the closure record, with whether a status already shows it ended: nothing is submitted again."""
    query = arguments['query_ref']
    units = summary['child_credit_units']
    # the child settles the annotations after it grades its search, from every graded source held: it is passed the
    # scope's records and every source and feature record this episode holds, with the records they name, and the
    # data-product rows the candidate table reads beside a held MetaCATS source (the alignments and the reports)
    settled = [*summary['scope_refs'],
               *(ref for ref in summary['held_record_refs'] if ref.split('_')[0] in ('source', 'feature'))]
    rows = [row['row_ref'] for row in summary['data_products'] if row['kind'] in (ALIGNMENT_KIND, REPORT_KIND)]
    assignment = {'query_refs': [query],
                  'input_refs': [*(ref for ref in _custody([query, *settled], summary)
                                   if ref != query and not ref.startswith('row_')), *rows],
            'program': arguments['program'], 'database': arguments['database'], 'resource_id': arguments['resource_id'],
            'until': arguments['until'], 'handoff_unit': units['handoff_unit'],
            'information_unit': units['information_unit'], 'graded_unit': units['acquired_record_unit'],
            'scope': summary['scope']}
    organisms = [row for row in summary['organism_candidates'] if row['role'] == 'leader']
    if organisms:
        assignment['organism'] = organisms[0]
    held = [search for search in summary['bvbrc_searches'] if search['query_ref'] == query and search['outstanding']]
    if held:
        (search,) = held
        _continued(assignment, search, summary)
    return assignment


def _bvbrc_msa(arguments, summary):
    """The assignment of one BV-BRC alignment: the target and the held search in custody (with every held record they
    name), the candidates (each ``{name}``), the resource, ``until``, the three credit units, the held
    alignment data-product rows (what the child's launch check looks for a reusable alignment in) and, when the commission
    continues an outstanding job of the same fields, the records of that job passed back."""
    query, search = arguments['query_ref'], arguments['search_ref']
    units = summary['child_credit_units']
    # the child settles the annotations after it grades its alignment: passed as to ``bvbrc_blast``
    settled = [*summary['scope_refs'],
               *(ref for ref in summary['held_record_refs'] if ref.split('_')[0] in ('source', 'feature'))]
    rows = [row['row_ref'] for row in summary['data_products'] if row['kind'] in (ALIGNMENT_KIND, REPORT_KIND)]
    named = [ref for ref in _custody([query, search, *settled], summary)
             if ref not in (query, search) and not ref.startswith('row_')]
    assignment = {'query_refs': [query], 'search_refs': [search],
                  'input_refs': list(dict.fromkeys([*named, *summary['alignment_product_refs'], *rows])),
                  'candidates': [{'name': name} for name in arguments['candidates']],
                  'resource_id': arguments['resource_id'],
                  'until': arguments['until'], 'handoff_unit': units['handoff_unit'],
                  'information_unit': units['information_unit'], 'graded_unit': units['acquired_record_unit'],
                  'scope': summary['scope']}
    organisms = [row for row in summary['organism_candidates'] if row['role'] == 'leader']
    if organisms:
        assignment['organism'] = organisms[0]
    held = [job for job in summary['bvbrc_msa_jobs'] if job['outstanding'] and job['identity'] == {
        'query_ref': query, 'search_ref': search, 'candidates': sorted(arguments['candidates'])}]
    if held:
        (job,) = held
        _continued(assignment, job, summary)
    return assignment


def _bvbrc_metacats(arguments, summary):
    """The assignment of one MetaCATS analysis: the target, the alignment's data-product row and the alignment's source (the
    held record whose alignment artifact the row labels), each in custody with every held record it names (the sheet and the
    alignment artifact), the resource, ``until``, the three credit units and, when the commission continues an
    outstanding job of the same fields, the records of that job passed back."""
    query, alignment = arguments['query_ref'], arguments['alignment_ref']
    units = summary['child_credit_units']
    (option,) = [item for item in summary['metacats_options'] if item['alignment_ref'] == alignment]
    # the child settles the annotations after it grades its report: passed as to ``bvbrc_blast``
    settled = [*summary['scope_refs'],
               *(ref for ref in summary['held_record_refs'] if ref.split('_')[0] in ('source', 'feature'))]
    rows = [row['row_ref'] for row in summary['data_products'] if row['kind'] in (ALIGNMENT_KIND, REPORT_KIND)]
    named = [ref for ref in _custody([query, option['source_ref'], *settled], summary)
             if ref != query and not ref.startswith('row_')]
    assignment = {'query_refs': [query], 'alignment_refs': [alignment],
                  'input_refs': [*named, *(ref for ref in rows if ref != alignment)],
                  'resource_id': arguments['resource_id'], 'until': arguments['until'],
                  'handoff_unit': units['handoff_unit'], 'information_unit': units['information_unit'],
                  'graded_unit': units['acquired_record_unit'], 'scope': summary['scope']}
    organisms = [row for row in summary['organism_candidates'] if row['role'] == 'leader']
    if organisms:
        assignment['organism'] = organisms[0]
    held = [job for job in summary['bvbrc_metacats_jobs'] if job['outstanding'] and job['resource_id'] == arguments[
        'resource_id'] and job['identity']['groups_ref'] == option['groups_ref']]
    if held:
        (job,) = held
        _continued(assignment, job, summary)
    return assignment


def _all_vs_all(arguments, summary):
    """The assignment of one all-vs-all: the target and the held search in custody (with every held record they name), the
    candidates (each ``{name}``), ``per_candidate`` and the three credit units. The child runs on a local resource and chooses the
    clustering tuning itself."""
    query, search = arguments['query_ref'], arguments['search_ref']
    units = summary['child_credit_units']
    # the child settles the annotations after it commits a clustering: passed as to ``bvbrc_blast``
    settled = [*summary['scope_refs'],
               *(ref for ref in summary['held_record_refs'] if ref.split('_')[0] in ('source', 'feature'))]
    rows = [row['row_ref'] for row in summary['data_products'] if row['kind'] in (ALIGNMENT_KIND, REPORT_KIND)]
    named = [ref for ref in _custody([query, search, *settled], summary)
             if ref not in (query, search) and not ref.startswith('row_')]
    assignment = {'query_refs': [query], 'search_refs': [search], 'input_refs': [*named, *rows],
                  'candidates': [{'name': name} for name in arguments['candidates']],
                  'per_candidate': arguments['per_candidate'],
                  'handoff_unit': units['handoff_unit'], 'information_unit': units['information_unit'],
                  'graded_unit': units['acquired_record_unit'], 'scope': summary['scope']}
    organisms = [row for row in summary['organism_candidates'] if row['role'] == 'leader']
    if organisms:
        assignment['organism'] = organisms[0]
    return assignment


ASSIGNMENTS = {'bvbrc_blast': _bvbrc_blast, 'bvbrc_msa': _bvbrc_msa, 'bvbrc_metacats': _bvbrc_metacats,
               'all_vs_all': _all_vs_all}


def msg_to_child(slot, arguments, summary):
    form = _filled(slot, arguments, summary)
    return ChildMessage(objective=OBJECTIVES[slot], message=form, assignment=ASSIGNMENTS[slot](form, summary),
                        selection=_selection(slot, arguments))
