"""What the root takes from a head's return: controlled data only. The two heads that are no evidence axis are read by
their own functions: the organism identification head (``organism_report``: its credit and its records; the candidate
taxa are computed by the root from the records it holds) and the feature calling head (``feature_report``: its credit,
its feature calls, the claims that wait for one, the genetic code held and its records). An axis head's return:

- ``credit``: the credit the head returned (never bounded, clamped or rescaled). What it measures is the head's own
  (``CREDIT_RETURNED``): the axis credit as it stands over every record the head holds, or the rise since the sheet
  the head was given. ``messages/internal_summary.py`` makes the axis credit from it.
- ``sheet_state_refs``: the subscoring-sheet states the head returned (``SHEET_FIELDS``), which go back to it as the
  sheet it is given at its next commission.
- ``finding``: the numbers and flags of the head's finding, under the head's own field names. Text, lists and
  nested records of a finding stay with the head that wrote them and are not read, except the annotation rows below:
  nothing a model wrote reaches the root's summary or the root's model.
- ``annotation_rows``: the score channel of a head that scores annotations it finds (``ANNOTATION_ROWS``). One row per
  candidate annotation: which annotation (``vocabulary``, and the ``name`` and ``identifier`` its source gives it), the
  ``status`` of the evidence (``ROW_STATUS``) and its ``score``: the one number that head's scoring sheet gives the
  annotation, on that head's own scale, never bounded, clamped or rescaled here. With them, where the head returns
  them, the function-level identifiers of the proteins behind the candidate, and the organisms of the database hits
  behind it (``hit_organisms``: NCBI taxon ids with hit counts; ``hits_without_taxon``) and the feature types of
  those hits (``hit_feature_kinds``: types of the head's fixed list with hit counts;
  ``hits_with_unmapped_feature_type``; ``hits_without_feature_type``), which enter no score.
- ``grouped_rows`` and ``grouping_in_force``: for a head that applies the root's grouping of its candidates
  (``GROUPED_ROWS``), its candidates rescored under the grouping it was last given, and that grouping.
- ``claim_rows``: the score channel of a head that checks claims (``CLAIM_ROWS``). One row per claim its sheet scored:
  the claim (the hypothesis record the root commissioned the head on, made by the head that found the annotation), the
  ``status`` and
  the ``support`` and ``opposition`` of the head's sheet (absent when the status is unknown, never written as 0).
  ``messages/internal_summary.py`` puts each claim's row on the line of the annotation the claim was made from.
  The score never reads a credit, and the credit never reads a score.
- ``record_refs``: the records the head returned in the fields the root selected (``RECORD_FIELDS``), which the
  root now holds and passes back to that head at its next commission.
- ``outstanding_job_refs``: the job records the head returned (``JOB_FIELDS``).
- ``outstanding_jobs``: how many jobs the head left running when it ended its turn, by the head's own count
  (``OUTSTANDING_JOBS``). A head that left none ran fully: its own yield estimator ended it because nothing more was
  worth doing with what it held.

Each head's fields are named here against its own ``messages/final_to_parent.py``, read as data."""

# The record-reference fields of each head's return the root reads.
RECORD_FIELDS = {
    'sequence_homology_evidence': ('committed_record_refs', 'execution_handoff_refs'),
    'structural_homology_evidence': ('committed_record_refs',),
    'gene_context_evidence': ('committed_record_refs',),
    'evolutionary_history_evidence': ('committed_record_refs',),
    'experimental_activity_evidence': ('committed_record_refs',),
    'perturbation_evidence': ('committed_record_refs',),
    'partner_presence_evidence': ('committed_record_refs',),
    'sample_context_evidence': ('committed_record_refs',),
    'biochemical_feasibility_evidence': ('committed_record_refs',),
}
# What the credit of each head's return measures, read from its own ``credit.py``. ``standing``: the credit over every
# record the head holds, so with its earlier records passed back it continues from where it stood (A101: the differential
# credit of the held graded sources). ``rise``: the rise since the sheet the head was given, so each return adds to the
# axis credit (A105: the strongest evidence on its latest sheet minus that on the sheet it was given). The heads that
# are not linked yet (``task.CHILD_SLOTS``) stand as the root first assumed them and are to be read when they are linked.
CREDIT_RETURNED = {
    'sequence_homology_evidence': 'standing',
    'structural_homology_evidence': 'standing',
    'gene_context_evidence': 'standing',
    'evolutionary_history_evidence': 'standing',
    'experimental_activity_evidence': 'rise',
    'perturbation_evidence': 'standing',
    'partner_presence_evidence': 'standing',
    'sample_context_evidence': 'standing',
    'biochemical_feasibility_evidence': 'standing',
}
# The fields of a head's return that hold its subscoring-sheet states, for the heads that take them back as a field of
# their own (``sheet_state_refs`` of the A105 assignment).
SHEET_FIELDS = {
    'sequence_homology_evidence': (),
    'structural_homology_evidence': (),
    'gene_context_evidence': (),
    'evolutionary_history_evidence': (),
    'experimental_activity_evidence': ('sheet_state_refs',),
    'perturbation_evidence': (),
    'partner_presence_evidence': (),
    'sample_context_evidence': (),
    'biochemical_feasibility_evidence': (),
}
# Of the record fields, the ones that name the records of jobs a head left outstanding.
JOB_FIELDS = {
    'sequence_homology_evidence': ('execution_handoff_refs',),
    'structural_homology_evidence': (),
    'gene_context_evidence': (),
    'evolutionary_history_evidence': (),
    'experimental_activity_evidence': (),
    'perturbation_evidence': (),
    'partner_presence_evidence': (),
    'sample_context_evidence': (),
    'biochemical_feasibility_evidence': (),
}


# The status of the evidence of a row, as the heads' scoring sheets name it.
ROW_STATUS = ('measured', 'measured_zero', 'unknown')
# The vocabularies of a candidate annotation, as the sequence-homology head names its candidates: a database search's
# function, a family of a profile database, a sequence record it was compared with.
VOCABULARIES = ('product', 'profile_family', 'reference_sequence')
# The sources of function-level identifiers a head may return with a candidate (read from the proteins behind it): the
# global protein family of a BV-BRC feature (the sequence-homology head), and the identifiers of a UniProt entry (the
# structural-homology head, when it is linked).
FUNCTION_SOURCES = ('bvbrc_global_family', 'hamap', 'ncbifam', 'panther_subfamily', 'orthodb', 'eggnog', 'pirsf')
# The sources that decide whether two annotations are one function. The orthologous-group sources (OrthoDB, eggNOG,
# PIRSF) are recorded and decide nothing until they have been measured: on the one case checked (the cold shock
# proteins CspA and CspC, 2026-11-23) they join what the BV-BRC family and NCBIfam keep apart.
DECIDING_SOURCES = ('bvbrc_global_family', 'hamap', 'ncbifam', 'panther_subfamily')


def feature_of(records, row):
    """The feature record a row of the sequence-homology head's return belongs to: its target (``target_ref``: exactly
    one record) is the protein a feature record names, and that feature record is the protein's parent."""
    (target,) = row['target_ref']
    return records.get(target)['parent_refs'][0]


def sequence_homology_rows(result, records):
    """A101. The finding holds one entry per target: a protein a feature record names (``feature_of``). Each
    of its candidates (the possible annotations found, each with its annotation score: the sum of its values on the
    head's subscoring sheets, never negative) is a row with that score and the feature record its target belongs to
    (``feature_ref``). This head's sheets hold no evidence against a
    candidate, so its rows have no support and opposition apart from the score. A candidate a database search named
    carries the function-level identifiers of the proteins behind it (``function_identifiers``: source, identifier and
    the number of its hits that carry it; ``identifier_sources``: per source, the number of its hits that carry any
    identifier of it) and ``hits_without_identifier``; the root decides with them which names are
    one function (``internal_summary.same_function``). Such a candidate also carries the organisms of the database hits
    behind it, from the field the root selects (``candidate_hit_organisms``, one entry per target as the finding):
    ``hit_organisms`` (one entry per NCBI taxon id with the number of its hits of that taxon, the taxon of most hits
    first) and ``hits_without_taxon``; and, from the field ``candidate_hit_feature_kinds`` (arranged the same), the
    feature types of those hits: ``hit_feature_kinds`` (one entry per type of the head's fixed list with the number of
    its hits of that type), ``hits_with_unmapped_feature_type`` (its hits whose database feature type is matched to no
    type yet) and ``hits_without_feature_type``. They are kept on the row and enter no score."""
    rows = []
    for target, organisms, feature_kinds in zip(result['finding']['targets'], result['candidate_hit_organisms'],
                                                result['candidate_hit_feature_kinds'], strict=True):
        behind = {(row['vocabulary'], row['name']): {'hit_organisms': row['organisms'],
                                                     'hits_without_taxon': row['hits_without_taxon']}
                  for row in organisms['candidates']}
        kinds = {(row['vocabulary'], row['name']): {
            'hit_feature_kinds': row['feature_kinds'],
            'hits_with_unmapped_feature_type': row['hits_with_unmapped_feature_type'],
            'hits_without_feature_type': row['hits_without_feature_type']} for row in feature_kinds['candidates']}
        feature_ref = feature_of(records, target)
        rows.extend({'feature_ref': feature_ref, 'vocabulary': candidate['vocabulary'], 'name': candidate['name'],
                     **{name: candidate[name] for name in ('identifier', 'function_identifiers', 'identifier_sources',
                                                            'hits_without_identifier') if name in candidate},
                     **behind.get((candidate['vocabulary'], candidate['name']), {}),
                     **kinds.get((candidate['vocabulary'], candidate['name']), {}),
                     'status': 'measured' if candidate['score'] else 'measured_zero', 'score': candidate['score']}
                    for candidate in target['candidates'])
    return rows


def no_groups(finding, records):
    return {'grouped_rows': [], 'grouping_in_force': []}


def sequence_homology_groups(finding, records):
    """A101. With a grouping in force each target carries ``grouped_candidates`` (every candidate rescored under it:
    members and score, here with the feature record the target belongs to) and ``grouping_in_force``; without one,
    neither."""
    grouping = []
    for target in finding['targets']:
        grouping.extend(group for group in target.get('grouping_in_force', ()) if group not in grouping)
    return {'grouped_rows': [{'feature_ref': feature_of(records, target), 'members': group['members'],
                              'score': group['score']}
                             for target in finding['targets'] for group in target.get('grouped_candidates', ())],
            'grouping_in_force': grouping}


# How the candidates of a head that applies the root's grouping are read once a grouping is in force (the design
# ``docs/plan/designs/a102_regrouping.md``, agreed between the sessions on 2026-11-23): ``grouped_rows``, one per group
# of the head's table under that grouping (``members``, each named exactly as the head returned it, and the group's
# ``score``, rescored by the head from its own records), and ``grouping_in_force``, the grouping it applied. A head is
# listed with its own reader when it takes a grouping (``task.TAKES_GROUPING``); until then it has none in force.
GROUPED_ROWS = {
    'sequence_homology_evidence': sequence_homology_groups,
    'experimental_activity_evidence': no_groups,
}


def experimental_activity_rows(finding):
    """A105. The finding holds one score per candidate of the head's main scoring sheet: the hypothesis record it is
    about (``assertion_ref``: the claim the head was commissioned on), the status, and the summed support and opposition
    (omitted by the head when the status is unknown)."""
    return [{'claim_ref': score['assertion_ref'], 'status': score['status'],
             **{name: score[name] for name in ('support', 'opposition') if name in score}}
            for score in finding['scores']]


def no_rows(finding):
    return []


def no_annotation_rows(result, records):
    return []


# How the rows of each linked head's return are read, written against that head's own ``messages/final_to_parent.py``.
# A head is listed here when it is linked (``task.CHILD_SLOTS``): a head that scores the annotations it finds gives
# annotation rows (read from its return: its finding and the fields the root selected), a head that checks claims
# gives claim rows (read from its finding).
ANNOTATION_ROWS = {
    'sequence_homology_evidence': sequence_homology_rows,
    'experimental_activity_evidence': no_annotation_rows,
}
CLAIM_ROWS = {
    'sequence_homology_evidence': no_rows,
    'experimental_activity_evidence': experimental_activity_rows,
}


def sequence_homology_claims(result, records):
    """A101. The claims it made from its leading candidate annotations, from the field the root selects (``claims``):
    each with the annotation it was made from, its predicate, the looked-up name of its molecule and its records, here
    with the feature record its target belongs to (``feature_ref``)."""
    return [{**claim, 'feature_ref': feature_of(records, claim)} for claim in result['claims']]


def no_claims(result, records):
    return []


# The claims each linked head made itself and returns (the owner, 2026-11-26: "claims are supposed to be made in their
# respective arms and passed up to root"). The root makes none.
CLAIMS = {
    'sequence_homology_evidence': sequence_homology_claims,
    'experimental_activity_evidence': no_claims,
}


def sequence_homology_outstanding(finding):
    """A101. The job handoffs it holds whose closure it does not hold, as its finding counts them."""
    return finding['outstanding_handoff_count']


def none_outstanding(finding):
    return 0


# How many jobs each linked head left running at its return, read from its own finding.
OUTSTANDING_JOBS = {
    'sequence_homology_evidence': sequence_homology_outstanding,
    'experimental_activity_evidence': none_outstanding,
}


def references(result, fields):
    """The references of the named fields of a return, in order, each once."""
    return list(dict.fromkeys(ref for field in fields for ref in result[field]))


ORGANISM_FINDER = 'organism_identification'
FEATURE_FINDER = 'feature_calling'


def organism_report(result):
    """The return of the organism identification head, which is not an evidence axis: its credit and the records it
    committed (its classifications' sources, their gradings and what they name), which the root now holds. The candidate
    taxa are not read from its finding: the root computes the scoring sheet of candidate taxa itself over the records it
    holds (``internal_summary.organism_table``), these and the taxon claims feature calling's searches kept. The head
    also returns ``remaining_max_potential``: the largest ``max_potential`` of the runs the head has still to make. It
    leaves no job running."""
    return {'credit': result['credit'], 'record_refs': list(result['record_refs']),
            'remaining_max_potential': result['remaining_max_potential'], 'outstanding_jobs': 0}


SEGMENT_FIELDS = ('start', 'end')
FEATURE_FIELDS = ('kind', 'strand', 'start', 'end', 'score', 'claim_count')
RIVAL_FIELDS = ('rank', 'shared_letters', 'same_type', 'same_strand', 'same_frame')
WAITING_FIELDS = ('kind', 'strand', 'start', 'end', 'claims_start', 'claims_end', 'support')


def _segments(segments):
    return [{name: segment[name] for name in SEGMENT_FIELDS} for segment in segments]


def _feature_call(row):
    """One feature call as feature calling returned it: type, strand, positions (its segments and outer start and end,
    zero-based, the end not included), every version called (positions and support), score, the number of claims that
    sit in it, its rivals (place and the facts of the letters shared), the feature records that state it and, when a
    database hit lies behind it, the value of the strongest (``strongest_hit``)."""
    return {**{name: row[name] for name in FEATURE_FIELDS}, 'segments': _segments(row['segments']),
            **({'strongest_hit': row['strongest_hit']} if 'strongest_hit' in row else {}),
            'versions': [{'segments': _segments(version['segments']), 'start': version['start'], 'end': version['end'],
                          'support': version['support']} for version in row['versions']],
            'rivals': [{name: rival[name] for name in RIVAL_FIELDS} for rival in row['rivals']],
            'feature_refs': list(row['feature_refs'])}


def _waiting_feature_claim(row):
    """One claim that waits for a feature call: type, strand, positions, which end it claims and its support."""
    return {**{name: row[name] for name in WAITING_FIELDS}, 'segments': _segments(row['segments'])}


def feature_report(result):
    """The return of the feature calling head, which is not an evidence axis: its credit (the feature credit over every
    record it holds, so with its earlier records passed back it continues from where it stood: a ``standing`` credit),
    per sequence of the scope its feature calls (``_feature_call``, the highest score first), the place of the leading
    rival of the first, the number of graded tests and the claims that wait for a call (``_waiting_feature_claim``); the
    readings of the whole sequence held (its genetic code: the code held and the support of every code tested); and the
    records it committed (each test's source, its grading and the feature records, the taxon claims of its searches
    among them). The head also returns ``remaining_max_potential``: the largest ``max_potential`` of the searches and
    runs the head has still to make. Its return declares no job field, and it does not end while a search of its own is
    running (its ``resume_action``): it leaves no job running."""
    return {'credit': result['credit'],
            'targets': [{'target_ref': list(target['target_ref']),
                         'features': [_feature_call(row) for row in target['features']],
                         'waiting_claims': [_waiting_feature_claim(row) for row in target['waiting_claims']],
                         'test_count': target['test_count'],
                         **({'rival_rank': target['rival_rank']} if 'rival_rank' in target else {})}
                        for target in result['finding']['targets']],
            'held_readings': [{'target_ref': list(row['target_ref']), 'dimension': row['dimension'], 'held': row['held'],
                               'values': [{'value': value['value'], 'support': value['support']}
                                          for value in row['values']]}
                              for row in result['held_readings']],
            'record_refs': list(result['record_refs']),
            'remaining_max_potential': result['remaining_max_potential'], 'outstanding_jobs': 0}


def read_from_child(slot, result, summary, records):
    if slot == ORGANISM_FINDER:
        return organism_report(result)
    if slot == FEATURE_FINDER:
        return feature_report(result)
    return {'credit': result['credit'],
            'finding': {name: value for name, value in result['finding'].items()
                        if type(value) in (bool, int, float)},
            'annotation_rows': ANNOTATION_ROWS[slot](result, records),
            'claim_rows': CLAIM_ROWS[slot](result['finding']),
            'claims': CLAIMS[slot](result, records),
            **GROUPED_ROWS[slot](result['finding'], records),
            'record_refs': references(result, (*RECORD_FIELDS[slot], *SHEET_FIELDS[slot])),
            'sheet_state_refs': references(result, SHEET_FIELDS[slot]),
            'outstanding_job_refs': references(result, JOB_FIELDS[slot]),
            'outstanding_jobs': OUTSTANDING_JOBS[slot](result['finding'])}
