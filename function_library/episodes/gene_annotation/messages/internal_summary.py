"""Where the annotation stands, from the loop's view: what the commissioner gave, what feature calling found, the
organism, the claims made and, for each of the nine axes, what its head's returns add up to. Only the reports
``messages/read_from_child.py`` made, the outcomes of the root's own tool and the records the root holds in custody are
read (numbers, flags, looked-up names and record references); a head's own result is not.

Feature calling (``features``): ``credit`` (the credit its head returned at its latest return: a standing credit, see
``read_from_child.feature_report``; 0 before its first return), ``credit_after_each_return``, ``targets`` (per sequence
of the scope, as its latest return gave them: the feature calls, the highest score first, each with its type, strand,
positions, versions, score, claim count, rivals and feature records; the place of the leading rival of the first; the
number of graded tests; the claims that wait for a feature call), ``held_readings`` (per sequence, the genetic code held
and the support of every code tested), ``record_refs`` (every record its head returned so far, which goes back to it at
its next commission) and ``outstanding_jobs`` (0: it leaves no job running).

The organism (``organism``): ``commissions`` and ``credit`` of the organism identification head, the records it
returned, and the scoring sheet of candidate taxa, computed here by code (``organism_table``) over the records the root
holds: the classifications the organism head returned and the taxon claims feature calling's searches kept
(``taxon_candidates.taxon_table``; the owner, 2026-11-25: the whole-genome hit's path to the organism score "should be
like claim being added to a feature call"; "feature calling does not need to know, it just needs to autoscore if it
fills out that field in the subscoring sheet"). So a taxon claim kept by a search of feature calling adds to the
candidates it lies inside with no commission of the organism head. ``candidates`` (the leading one first: taxon id, the
taxonomy's name, rank code, the ids of its lineage, score), ``placement`` (the leading candidate, its leading rival and
the deepest taxon the two share), ``test_count`` and ``waiting_claims`` (the taxon claims no candidate is or lies
inside, as the organism head's return shapes them). With no claim source held the table is the organism head's own: the
same graded classification sources, in the order it made them, read by the same function, give the same candidates,
scores and placement it reported (``taxon_candidates``: "With no claim test held, the table is the one it was before
claims").

For each axis: ``credit`` (the axis credit; 0 before its head's first return), ``credit_after_each_return`` (the axis
credit after each return, in order), ``finding`` (the numbers and flags of its latest finding), ``annotation_rows``
(the rows of a head that scores the annotations it finds: for each feature record it was commissioned on, those of its
latest return on it that carried any; a row keeps,
where its head returned them, the organisms of the database hits behind the candidate, ``hit_organisms`` (NCBI taxon
ids with hit counts) and ``hits_without_taxon``, and the feature types of those hits, ``hit_feature_kinds`` (types of
the fixed list with hit counts), ``hits_with_unmapped_feature_type`` and ``hits_without_feature_type``, which no score
reads and no line of the sheet carries), ``claim_rows``
(the rows of a head that checks claims, by claim: the latest row its sheet gave each claim), ``claim_sheets`` (by
claim, the sheet states of the head's latest return on that claim, which go back to it when it is commissioned on that
claim again), ``claim_commissions`` (by claim, how often the head was commissioned on it), ``record_refs`` (every record
its head returned so far), ``outstanding_job_refs`` and ``outstanding_jobs`` (the job records and the number of jobs its
head left running, over its latest return on each feature record), ``in_flight`` (the feature records its head is at
work on now: put in flight, its return not yet collected) and ``on_feature``: by the feature record a commission
was on ('' for a commission that names none), what the head's returns on it add up to (``commissions``, ``credit``, the
rows, groups and claims of its latest return on it, the records it returned on it, which go back to it when it is
commissioned on that feature record again, and the jobs it left). ``commissions`` lists the axes commissioned, in order.

The axis credit is made from what the head's returned credit measures (``read_from_child.CREDIT_RETURNED``), per feature
record: a ``standing`` return is the credit on that feature record itself; a ``rise`` return is added to it. The axis
credit is the sum over the feature records, so a head that moves to another feature record adds to it.

``features['custody']``: for the feature record of each feature call, the records an annotation head is passed with it
(``custody``): the feature record, the protein it names and every held record that names in turn.

Claims. ``claims`` lists the claims the heads made and returned (the root makes none; the owner, 2026-11-26: "claims
are supposed to be made in their respective arms and passed up to root"), each with the annotation it was made from,
what it says (predicate and the looked-up name of its molecule) and its records. A claim is on the line of the sheet
that holds the annotation it was made from (``on_line``): attaching is done here, by code, where everything is together.
``units`` says of every unit, in order, whether its outcome is pending (``credit.outcome_pending``).

The root's scoring sheet has two levels (the owner, 2026-11-25: "features need to be scored and those features get
annotations"; an annotation cannot be better than the feature it sits on).

The level above (``feature_calls``): the feature calls feature calling returned, per sequence of the scope, each a line
of the sheet with its score; a feature call with no annotation is still a line, and its score is the feature call's own
(``feature_lines``). With each sequence's lines: the claims that wait for a feature call and the genetic code held.

The level below (``annotations``): the annotation lines, computed as below. Each sits on one feature call
(``feature_call``), and its score is multiplied by that feature call's score.

The annotation lines: one line per function, with one row per axis that scored it.

Among the candidates of one head, that head says which names are one function (its own joining, returned as
``grouping_in_force``; the owner, 2026-11-26: "join this automatically and not use the root to decide"), and a line
follows it (``one_line``). Between two heads:

Which names are one function is decided here, where all the evidence is (the owner, 2026-11-23: an annotation is a
function; "leave a101 names alone until root"). Two heads, and one head, name one function in several ways: scoring it
on several lines wastes work, and joining two different functions corrupts the score. The rule (``same_function``;
its starting point is the note on deduplicating candidate annotations of 2026-11-23, not settled knowledge):

1. A name or an alias never joins two annotations.
2. Two annotations are one function only when a deciding source of function-level identifiers
   (``read_from_child.DECIDING_SOURCES``) gives both the same identifier and no deciding source that gives both an
   identifier separates them. The identifiers are read by the head from the proteins behind its candidate, never from
   a search by a name.
3. What a source gives an annotation is the set of its identifiers that EVERY protein behind the annotation that has
   the source carries (the hit count of the identifier equals the source's protein count). One protein may carry
   several identifiers of one source (found on CspA: two NCBIfam identifiers), and then the set is that pair; proteins
   that split over identifiers (half carry one, half another) share none, the set is empty, and the annotation is
   unsettled in that source: it is joined to nothing and separated from nothing by it. Two annotations agree in a
   source when their sets overlap and are separated by it when both sets are non-empty and do not overlap.
4. A line holds annotations that are one function pair by pair (the relation does not chain: A with B and B with C does
   not join A with C when a source separates them).
Two annotations of the same vocabulary and the same identifier of their own (a family accession, a record reference)
are the same annotation. Everything else stands on its own line.

A line is shown under its leading member (the one with the highest score): its vocabulary, name and identifiers, and
``members``: every annotation on the line with the axis that named it and the score that axis gave it. The row an axis
gives a line. An axis that scores annotations and has applied the root's grouping (the owner, 2026-11-23: "the purpose
is to make the arms annotation scores honest"; the head rescores its own records under the grouping, the mean over the
hits of all the members, which the root cannot compute from the per-name scores): the score of the head's group
whose members are exactly the line's members from that axis. Where no such group exists (the head has not been given
this grouping yet, or takes none): the highest score it gave a member, a stand-in that never adds the members' scores
(that would count the same tests twice). ``groups`` holds, per axis that takes a grouping, the grouping the root would
send it now (``groups_of``): one group per line with two or more of that axis's own candidates. An axis that checks claims gives the
line one row made from its rows of the line's claims (``claim_axis_row``): the support of the claims of known status
summed, their opposition summed, and the score ``tanh((support - opposition) / CLAIM_SCALAR_DIVISOR)``, which for one
claim is exactly the scalar that head's own sheet gives it (A105's rule for its sheet, applied over the claims of one
annotation: each claim is a separate thing the annotation says, checked on its own). A claim is on the line of the
annotation it was made from.

The merger of the axes is the root's hypervolume (``credit.hypervolume``, the owner's rule for the root): what the
axes give an annotation is ``prod_i (1 + K * s_i) ** w_i - 1`` over the nine axes, where ``s_i`` is the score axis
``i`` gives that annotation (the annotation's score is this times the organism's factor, below). The concept: the axes
are independent kinds of evidence, and an annotation stands on how many of them agree. So the axes multiply: an
annotation scored on one axis alone has from the axes exactly that axis's score (times ``K``), and the same evidence
spread over several axes scores more than it would on one. An axis that has not scored the
annotation, or whose row for it is of unknown status, takes ``s_i = 0``: its factor is 1, so it neither adds nor erases
what the other axes established (the offset ``credit.EPSILON`` of the hypervolume), and the row keeps its status, so
unknown is never read as a measured zero. An axis whose score is negative (its evidence says the annotation does not
hold) has a factor below 1 and discounts what the other axes built; it cannot reach 0 or below (``credit.axis_gain``
fails there). The same arithmetic over the axis credits is the axes' factor of the root's credit; the score reads no
credit and the credit reads no score.

The organism multiplies an annotation's score (the owner, 2026-11-25: "the organism taxa score (which hopefully
relates to the certainty of that call) should play a role in the annotation score b/c it is part of the annotation
ultimately"). An annotation is reported with the organism of the sequence: the leading candidate taxon of the root's
scoring sheet of candidate taxa (``leading_taxon``). Its score ``s_o`` gives the factor ``((1 + K * s_o) ** w_o - 1)``, with its
own weight ``w_o`` (``ORGANISM_WEIGHT``), and the score of an annotation is (``annotation_score``)

    (prod_i (1 + K * s_i) ** w_i  -  1)  *  ((1 + K * s_o) ** w_o - 1)

The factor is a pure multiple of what the axes give, not one more offset factor inside their product (the owner,
2026-11-25: "make it depend on a pure multiple and not a discounted multiple", for the organism only): the axes merge
among themselves with the offset product as before, and the organism scales their result. So an annotation the axes
give exactly zero stays at zero: the organism alone earns an annotation nothing. With no candidate taxon held (the
head was not commissioned, or found none) ``s_o = 0`` and the score is zero. A line with
a score shows what entered it: ``organism_taxon_id`` and ``organism_score``, absent when no candidate taxon is held.
The organism head is no evidence axis: its weight is not among ``credit.AXIS_WEIGHTS`` and its factor is in the score
only, never in the root's credit.

An annotation with no row of known status has status unknown and no score. The sheet is ordered: the annotations of
known status by score, highest first, then the unknown ones; the first, when its status is known, is the best
annotation."""
import math

from function_library.grading.hit_list_claim import TAXA_FLOOR, family
from function_library.grading.taxon_candidates import taxon_table
from function_library.tools.blast_claim_keeping import TAXON_PROVIDER
from function_library.jobs.job_records import named_records

from ..credit import AXIS_WEIGHTS, ORGANISM_WEIGHT, axis_gain, feature_records, hypervolume
from .read_from_child import CREDIT_RETURNED, DECIDING_SOURCES, FEATURE_FINDER, ORGANISM_FINDER

ROW_FIELDS = ('status', 'score', 'support', 'opposition')
# net -> the score of an axis that checks claims: tanh(net / CLAIM_SCALAR_DIVISOR), the divisor that head's sheet uses.
CLAIM_SCALAR_DIVISOR = 2.0


IDENTITY_FIELDS = ('vocabulary', 'name', 'identifier', 'function_identifiers', 'identifier_sources',
                   'hits_without_identifier')


def settled_identifiers(annotation):
    """``{source: the identifiers of that source every protein behind the annotation that has the source carries}``,
    for the deciding sources in which that set is not empty (rule 3 of the module text)."""
    proteins = {row['source']: row['protein_count'] for row in annotation.get('identifier_sources', ())}
    settled = {}
    for row in annotation.get('function_identifiers', ()):
        if row['source'] in DECIDING_SOURCES and row['hit_count'] == proteins[row['source']]:
            settled.setdefault(row['source'], set()).add(row['identifier'])
    return settled


def same_function(first, second):
    """Whether two annotations are one function (rules 1 to 3 of the module text), or the same annotation by their
    own vocabulary and identifier."""
    one, other = settled_identifiers(first), settled_identifiers(second)
    shared = [source for source in one if source in other]
    if shared:
        return all(one[source] & other[source] for source in shared)
    return ('identifier' in first and 'identifier' in second and first['vocabulary'] == second['vocabulary']
            and first['identifier'] == second['identifier'])


def annotation_key(annotation):
    """The identity of a candidate annotation as one text: its settled function-level identifiers when it has any, else
    its vocabulary and its own identifier, or its name when it has none."""
    settled = settled_identifiers(annotation)
    if settled:
        return 'function:' + ';'.join(source + '=' + '+'.join(sorted(settled[source])) for source in sorted(settled))
    return annotation['vocabulary'] + ':' + (annotation['identifier'] if 'identifier' in annotation
                                             else annotation['name'])


def identity_of(annotation):
    """The identity fields of an annotation as the sheet carries them."""
    return {name: annotation[name] for name in IDENTITY_FIELDS if name in annotation}


def claim_axis_row(rows):
    """The row an axis that checks claims gives one annotation, from its rows of that annotation's claims."""
    known = [row for row in rows if row['status'] != 'unknown']
    if not known:
        return {'status': 'unknown'}
    support = math.fsum(row['support'] for row in known)
    opposition = math.fsum(row['opposition'] for row in known)
    return {'status': 'measured_zero' if all(row['status'] == 'measured_zero' for row in known) else 'measured',
            'score': math.tanh((support - opposition) / CLAIM_SCALAR_DIVISOR),
            'support': support, 'opposition': opposition}


def on_line(claim, line):
    """Whether the annotation ``claim`` was made from (named as its head returned it) is a member of ``line``, on the
    claim's own feature call."""
    return any(claim['feature_ref'] == member['feature_ref']
               and member_identity(claim['annotation']) == member_identity(member) for _, member in line)


def member_identity(row):
    """A candidate named exactly as its head returned it: its vocabulary, name and own identifier."""
    return {name: row[name] for name in ('vocabulary', 'name', 'identifier') if name in row}


def groups_of(slot, lines):
    """The grouping of the candidates of ``slot`` the lines give, in the form a head's commission takes it
    (``[{'members': [...]}]``): one group per line that holds two or more of that axis's own candidates, each member
    named exactly as the head returned it, in a fixed order."""
    groups = [sorted((member_identity(row) for member_slot, row in line if member_slot == slot),
                     key=lambda member: (member['vocabulary'], member['name'])) for line in lines]
    return [{'members': group} for group in sorted((group for group in groups if len(group) > 1),
                                                   key=lambda group: (group[0]['vocabulary'], group[0]['name']))]


def one_line(slot, row, member_slot, member, axes):
    """Whether two annotations belong on one line. Two of one head: that head joined them (its joining in force) or they
    are the same annotation; the root decides nothing among one head's own candidates (the owner, 2026-11-26: "join
    this automatically and not use the root to decide"). Two of different heads: ``same_function``."""
    if row['feature_ref'] != member['feature_ref']:
        return False
    if slot != member_slot:
        return same_function(row, member)
    pair = (member_identity(row), member_identity(member))
    return pair[0] == pair[1] or any(all(identity in group['members'] for identity in pair)
                                     for group in axes[slot]['grouping_in_force'])


def function_lines(axes):
    """The annotations the axes named, grouped into lines (rule 4 of the module text): each line a list of
    ``(slot, row)``, the annotation with the highest score first. An annotation joins the first line with every member
    of which it belongs on one line (``one_line``)."""
    named = [(slot, row) for slot, axis in axes.items() for row in axis['annotation_rows']]
    lines = []
    for slot, row in sorted(named, key=lambda item: -item[1]['score']):
        line = next((line for line in lines
                     if all(one_line(slot, row, member_slot, member, axes) for member_slot, member in line)), None)
        if line is None:
            lines.append([(slot, row)])
        else:
            line.append((slot, row))
    return lines


def _taxon_waiting(row):
    """A waiting taxon claim of the scoring sheet as controlled data, shaped as the organism identification head's return
    shapes it: the taxon, its lineage on the prepared taxonomy (empty when the taxonomy does not hold it), its bit and
    weighted support, the listed candidate it is consistent with, why it waits, what it earned while waiting and the
    source of its claim sheet."""
    claim = {'taxon_id': row['taxon_id'], 'lineage': [{'taxon_id': taxon} for taxon in row['lineage_taxon_ids']],
             'bit': row['bit'], 'support': row['support'], 'reason': row['reason'], 'credit': row['credit'],
             'source_ref': [row['test'].split('@', 1)[1]]}
    if row['consistent_taxon_id'] is not None:
        claim['consistent_taxon_id'] = row['consistent_taxon_id']
    return claim


def taxon_sources(records, organism_refs, feature_refs):
    """The sources the root's scoring sheet of candidate taxa reads, in the order the root received them: those the
    organism identification head returned (its graded classifications), then the taxon claim sources the heads that
    searched (feature calling, the sequence-homology head)
    returned (provider ``blast_claim_keeping.TAXON_PROVIDER``: the taxa the hits of one of its searches name)."""
    return ([ref for ref in organism_refs if ref.startswith('source_')]
            + [ref for ref in feature_refs if ref.startswith('source_') and records.get(ref)['provider'] == TAXON_PROVIDER])


def organism_table(records, scope, sources):
    """The scoring sheet of candidate taxa of the root's one subject, computed by ``taxon_candidates.taxon_table`` over
    ``sources`` (``taxon_sources``) of the records the root holds: ``candidates`` (the leading one first: taxon id, the
    taxonomy's name, rank code, the ids of its lineage, score), ``placement`` (``leader_taxon_id``, ``rival_taxon_id``,
    ``agreed_taxon_id``, each present when the sheet has it), ``test_count`` (the graded classifications and claim sheets
    held for the subject), ``waiting_claims`` (``_taxon_waiting``) and ``credit``: the sheet's credit over all of them, which
    is the organism's credit at the root (a claim another arm's search kept earns here)."""
    (subject,) = scope['subject_refs']
    table = taxon_table(records, scope, sources)['targets'][subject]
    return {'candidates': [{'taxon_id': row['taxon_id'], 'name': row['name'], 'rank_code': row['rank_code'],
                            'lineage_taxon_ids': list(row['lineage_taxon_ids']), 'score': row['score']}
                           for row in table['rows']],
            'placement': {name: value for name, value in (('leader_taxon_id', table['leader']),
                                                          ('rival_taxon_id', table['rival']),
                                                          ('agreed_taxon_id', table['agreed_taxon_id']))
                          if value is not None},
            'test_count': len(table['tests']), 'credit': table['credit'],
            'waiting_claims': [_taxon_waiting(row) for row in table['waiting']]}


def feature_lines(features):
    """The level above the annotation lines (see the module text): per sequence of the scope, its feature calls as lines
    of the sheet, the highest score first, each line's score the feature call's own; with them the place of the leading
    rival of the first, the number of graded tests, the claims that wait for a feature call and the genetic code held
    (``held_readings`` of that sequence)."""
    return [{**target, 'held_readings': [row for row in features['held_readings']
                                         if row['target_ref'] == target['target_ref']]}
            for target in features['targets']]


def leading_taxon(organism):
    """The leading candidate taxon of the root's scoring sheet of candidate taxa (its row of ``organism['candidates']``),
    or ``None`` when the sheet has none: no classification is held, or none called a taxon."""
    placement = organism['placement']
    if 'leader_taxon_id' not in placement:
        return None
    return next(row for row in organism['candidates'] if row['taxon_id'] == placement['leader_taxon_id'])


def organism_entry(organism):
    """What the organism enters into the score of every line of the sheet, as the line carries it: the leading
    candidate taxon (``organism_taxon_id``) and its score (``organism_score``); empty when the root holds none."""
    leader = leading_taxon(organism)
    return {} if leader is None else {'organism_taxon_id': leader['taxon_id'], 'organism_score': leader['score']}


def annotation_score(axis_scores, organism_score, feature_score):
    """``(prod_i (1 + K * s_i) ** w_i - 1) * ((1 + K * s_o) ** w_o - 1) * s_f``: the score of one candidate annotation, from the
    scores ``{slot: s_i}`` the nine axes give it (their own merge, ``credit.hypervolume``), the score ``s_o`` of
    the leading candidate taxon of the sequence, with the weight ``ORGANISM_WEIGHT``, and the score ``s_f`` of the
    feature call the annotation sits on. The organism's factor and the feature call's score are pure
    multiples of the axes' score: zero from the axes stays zero, with no organism (``s_o = 0``) the score is zero, and
    an annotation on a feature call of score zero scores zero."""
    over_axes = hypervolume(axis_scores)
    gain = axis_gain(organism_score, ORGANISM_WEIGHT)
    return over_axes * gain * feature_score


def feature_call_of(records, features, feature_ref):
    """The feature call of feature calling's return that the feature record ``feature_ref`` states, as a line carries
    it: the record, the type, strand, positions and score of the feature call. A record that feature calling joined
    into another (``joined_ref``) is followed to the record it became. ``None`` when feature calling's latest return
    calls neither: the record was dropped, it is not part of the genome annotation (what was claimed on it stays
    recorded)."""
    while 'joined_ref' in records.get(feature_ref):
        feature_ref = records.get(feature_ref)['joined_ref']
    for target in features['targets']:
        for row in target['features']:
            if feature_ref in row['feature_refs']:
                return {'feature_ref': feature_ref, **{name: row[name] for name in ('kind', 'strand', 'start', 'end', 'score')}}
    return None


def scoring_sheet(records, axes, claims, organism, features):
    """The root's scoring sheet from the rows of the axes, the claims, what the root holds of the organism and the
    feature calls (see the module text). A line belongs to one feature call."""
    sheet = []
    lines = function_lines(axes)
    entry = organism_entry(organism)
    placed = set()
    for line in lines:
        leader = line[0][1]
        call = feature_call_of(records, features, leader['feature_ref'])
        if call is None:
            continue
        by_axis = {}
        for slot, row in line:
            if slot not in by_axis or row['score'] > by_axis[slot]['score']:
                by_axis[slot] = {name: row[name] for name in ROW_FIELDS if name in row}
        for slot in list(by_axis):
            members = sorted((member_identity(row) for member_slot, row in line if member_slot == slot),
                             key=lambda member: (member['vocabulary'], member['name']))
            for group in axes[slot]['grouped_rows']:
                if (group['feature_ref'] == leader['feature_ref'] and
                        sorted(group['members'], key=lambda member: (member['vocabulary'], member['name'])) == members):
                    by_axis[slot] = {'status': 'measured' if group['score'] else 'measured_zero', 'score': group['score']}
        for slot, axis in axes.items():
            rows = [axis['claim_rows'][claim['claim_ref']] for claim in claims
                    if claim['claim_ref'] in axis['claim_rows'] and on_line(claim, line)]
            if rows:
                by_axis[slot] = claim_axis_row(rows)
        placed.update(claim['claim_ref'] for claim in claims if on_line(claim, line))
        sheet.append(_line(identity_of(leader), by_axis,
                           [{**{name: row[name] for name in ('vocabulary', 'name', 'identifier') if name in row},
                             'axis': slot, 'score': row['score']} for slot, row in line], entry, call))
    # a claim whose annotation no axis names any more still has its line (the annotation it was made from)
    orphans = {}
    for claim in claims:
        if claim['claim_ref'] not in placed:
            orphans.setdefault((claim['feature_ref'], annotation_key(claim['annotation'])), []).append(claim)
    for group in orphans.values():
        call = feature_call_of(records, features, group[0]['feature_ref'])
        if call is None:
            continue
        by_axis = {}
        for slot, axis in axes.items():
            rows = [axis['claim_rows'][claim['claim_ref']] for claim in group if claim['claim_ref'] in axis['claim_rows']]
            if rows:
                by_axis[slot] = claim_axis_row(rows)
        if by_axis:
            sheet.append(_line(identity_of(group[0]['annotation']), by_axis, [], entry, call))
    return sorted(sheet, key=lambda annotation: (annotation['status'] == 'unknown', -annotation.get('score', 0.0)))


def _line(identity, by_axis, members, entry, call):
    """One line of the sheet: the identity it is shown under, the feature call it sits on (``call``:
    ``feature_call_of``), its merged score with what the organism (``entry``: ``organism_entry``) and the feature
    call's score entered into it, its axis rows and its members."""
    line = {**identity, 'feature_call': call}
    known = {slot: row for slot, row in by_axis.items() if row['status'] != 'unknown'}
    if known:
        line.update(
            status='measured_zero' if all(row['status'] == 'measured_zero' for row in known.values()) else 'measured',
            score=annotation_score({slot: known[slot]['score'] if slot in known else 0.0 for slot in AXIS_WEIGHTS},
                                   entry['organism_score'] if entry else 0.0, call['score']),
            **entry)
    else:
        line['status'] = 'unknown'
    return {**line, 'rows': [{'axis': slot, **row} for slot, row in by_axis.items()], 'members': members}


def genome_annotation(records, features, annotations, axes, organism):
    """The genome annotation and its score: ``organism factor x set coherence x`` the sum over the chosen feature calls
    of the term ``feature call score x (1 + annotation score) x agreement x part coherence``. The annotation score is a
    line's hypervolume over its axis scores alone. The agreement is ``TAXA_FLOOR + (1 - TAXA_FLOOR) x`` the share of the
    hits behind the line's members (``hit_organisms``) that are of the family of the leading candidate taxon; a line
    whose evidence names no organisms (a profile family) has agreement 1 (the owner, 2026-12-08). A feature
    call takes, of its two leading lines and no annotation (annotation score 0, agreement 1), the one of the highest
    term; of rival feature calls the one of the higher term is chosen. Part coherence and set coherence are slots, 1.0
    until they are filled."""
    part_coherence = set_coherence = 1.0
    leader = leading_taxon(organism)
    leader_family = None if leader is None else family(leader['taxon_id'])
    rows = []
    for target in features['targets']:
        calls = []
        for call in target['features']:
            best = {'annotation_score': 0.0, 'agreement': 1.0, 'part_coherence': part_coherence,
                    'term': call['score'] * part_coherence}
            scored = [(hypervolume({**{slot: 0.0 for slot in AXIS_WEIGHTS},
                                    **{row['axis']: row['score'] for row in line['rows'] if row['status'] != 'unknown'}}),
                       line) for line in annotations if line['feature_call']['feature_ref'] in call['feature_refs']]
            for over_axes, line in sorted(scored, key=lambda item: -item[0])[:2]:
                hits = [hit for member in line['members'] for row in axes[member['axis']]['annotation_rows']
                        if feature_call_of(records, features, row['feature_ref']) == line['feature_call'] and 'hit_organisms' in row
                        and member_identity(row) == member_identity(member) for hit in row['hit_organisms']]
                counted = sum(hit['hit_count'] for hit in hits)
                share = sum(hit['hit_count'] for hit in hits if leader_family is not None
                            and family(hit['taxon_id']) == leader_family) / counted if counted else 1.0
                agreement = TAXA_FLOOR + (1 - TAXA_FLOOR) * share
                term = call['score'] * (1 + over_axes) * agreement * part_coherence
                if term > best['term']:
                    best = {'annotation': member_identity(line), 'annotation_score': over_axes, 'agreement': agreement,
                            'part_coherence': part_coherence, 'term': term}
            calls.append({'feature_call': {name: call[name] for name in ('feature_refs', 'kind', 'strand', 'start', 'end',
                                                                         'score')}, **best})
        chosen = []
        for index in sorted(range(len(calls)), key=lambda index: -calls[index]['term']):
            won = [rival['rank'] for rival in target['features'][index]['rivals'] if rival['rank'] in chosen]
            if won:
                calls[index].update(chosen=False, lost_to=calls[max(won, key=lambda rank: calls[rank]['term'])][
                    'feature_call']['feature_refs'])
            else:
                chosen.append(index)
                calls[index]['chosen'] = True
        rows.extend(calls)
    factor = axis_gain(leader['score'] if leader else 0.0, ORGANISM_WEIGHT)
    return {'score': factor * set_coherence * math.fsum(row['term'] for row in rows if row['chosen']),
            'organism_factor': factor, 'set_coherence': set_coherence, 'feature_calls': rows}


def passed_down(organism):
    """What the root passes to a head that takes the organism: of the candidate taxa of the root's scoring sheet, the
    leading candidate with the nested candidates on its lineage (the vaguer calls that support it, so the
    receiver sees how much of its score each level carries) and the leading rival, each with its role. A head reads
    them by degree: the scores say how far the placement is settled."""
    rows, placement = organism['candidates'], organism['placement']
    leader = leading_taxon(organism)
    if leader is None:
        return []
    chosen = [{**leader, 'role': 'leader'}]
    chosen.extend({**row, 'role': 'on_the_leaders_lineage'} for row in rows
                  if row['taxon_id'] != leader['taxon_id'] and row['taxon_id'] in leader['lineage_taxon_ids'])
    if 'rival_taxon_id' in placement:
        chosen.extend({**row, 'role': 'rival'} for row in rows if row['taxon_id'] == placement['rival_taxon_id'])
    return [{name: row[name] for name in ('taxon_id', 'name', 'rank_code', 'score', 'role')} for row in chosen]


def custody(records, feature_ref):
    """The records an annotation head is passed with the feature record ``feature_ref``: the record, the protein it
    names and every held record that names in turn (the protein's letters, its translation's records)."""
    record = records.get(feature_ref)
    found, pending = [feature_ref], [record['protein_ref']] if 'protein_ref' in record else []
    while pending:
        ref = pending.pop(0)
        if ref not in found:
            found.append(ref)
            pending.extend(named_records(records, ref))
    return found


def internal_summary(view):
    axes = {slot: {'credit': 0.0, 'credit_after_each_return': [], 'finding': {}, 'record_refs': [],
                   'outstanding_job_refs': [], 'outstanding_jobs': 0, 'annotation_rows': [], 'grouped_rows': [],
                   'grouping_in_force': [], 'groups_sent': None, 'claims': [], 'claim_rows': {}, 'claim_sheets': {},
                   'claim_commissions': {}, 'on_feature': {}, 'in_flight': []}
            for slot in AXIS_WEIGHTS}
    commissions, units = [], []
    organism = {'commissions': 0, 'credit': 0.0, 'record_refs': [], 'remaining_max_potential': None}
    features = {'credit': 0.0, 'credit_after_each_return': [], 'targets': [], 'held_readings': [], 'record_refs': [],
                'remaining_max_potential': None, 'outstanding_jobs': 0}
    for outcome in view.outcomes:
        units.append({'pending': outcome['kind'] == 'child' and outcome['report']['outstanding_jobs'] > 0})
        if outcome['kind'] == 'child_launched':     # the head was put in flight on this feature record
            axes[outcome['slot']]['in_flight'].append(outcome['arguments']['feature_ref'])
            continue
        if outcome['kind'] == 'child' and outcome['slot'] == ORGANISM_FINDER:
            report = outcome['report']
            organism = {'commissions': organism['commissions'] + 1, 'credit': report['credit'],
                        'record_refs': list(dict.fromkeys([*organism['record_refs'], *report['record_refs']])),
                        'remaining_max_potential': report['remaining_max_potential']}
            continue
        if outcome['kind'] == 'child' and outcome['slot'] == FEATURE_FINDER:
            report = outcome['report']
            features['credit'] = report['credit']
            features['credit_after_each_return'].append(report['credit'])
            features['targets'], features['held_readings'] = report['targets'], report['held_readings']
            features['record_refs'] = list(dict.fromkeys([*features['record_refs'], *report['record_refs']]))
            features['remaining_max_potential'] = report['remaining_max_potential']
            features['outstanding_jobs'] = report['outstanding_jobs']
            continue
        slot, report = outcome['slot'], outcome['report']
        axis = axes[slot]
        commissions.append(slot)
        if outcome['arguments'].get('feature_ref') in axis['in_flight']:    # the head's return from its flight
            axis['in_flight'].remove(outcome['arguments']['feature_ref'])
        on = axis['on_feature'].setdefault(outcome['arguments'].get('feature_ref', ''), {
            'commissions': 0, 'credit': 0.0, 'annotation_rows': [], 'grouped_rows': [], 'grouping_in_force': [],
            'claims': [], 'record_refs': [], 'outstanding_job_refs': [], 'outstanding_jobs': 0})
        on['commissions'] += 1
        on['credit'] = on['credit'] + report['credit'] if CREDIT_RETURNED[slot] == 'rise' else report['credit']
        if report['annotation_rows']:
            on['annotation_rows'] = report['annotation_rows']
        on['grouped_rows'], on['grouping_in_force'] = report['grouped_rows'], report['grouping_in_force']
        on['claims'] = report['claims']
        on['record_refs'].extend(ref for ref in report['record_refs'] if ref not in on['record_refs'])
        on['outstanding_job_refs'], on['outstanding_jobs'] = report['outstanding_job_refs'], report['outstanding_jobs']
        returns = list(axis['on_feature'].values())
        axis['credit'] = math.fsum(item['credit'] for item in returns)
        axis['credit_after_each_return'].append(axis['credit'])
        axis['finding'] = report['finding']
        axis['annotation_rows'] = [row for item in returns for row in item['annotation_rows']]
        axis['grouped_rows'] = [row for item in returns for row in item['grouped_rows']]
        axis['grouping_in_force'] = [group for item in returns for group in item['grouping_in_force']]
        axis['groups_sent'] = outcome['arguments'].get('candidate_groups', [])
        axis['claims'] = [claim for item in returns for claim in item['claims']]
        axis['claim_rows'].update({row['claim_ref']: row for row in report['claim_rows']})
        if 'claim_ref' in outcome['arguments']:
            claim_ref = outcome['arguments']['claim_ref']
            axis['claim_sheets'][claim_ref] = report['sheet_state_refs']
            axis['claim_commissions'][claim_ref] = axis['claim_commissions'].get(claim_ref, 0) + 1
        axis['record_refs'] = list(dict.fromkeys([*axis['record_refs'], *report['record_refs']]))
        axis['outstanding_job_refs'] = [ref for item in returns for ref in item['outstanding_job_refs']]
        axis['outstanding_jobs'] = sum(item['outstanding_jobs'] for item in returns)
    features['custody'] = {ref: custody(view.records, ref) for ref in feature_records({'features': features})}
    features['protein_refs'] = [ref for ref in features['custody'] if 'protein_ref' in view.records.get(ref)]
    lines = function_lines(axes)
    claims = [claim for axis in axes.values() for claim in axis['claims']]
    organism.update(organism_table(view.records, view.parent_input['scope'],
                                   taxon_sources(view.records, organism['record_refs'],
                                                 [*features['record_refs'],
                                                  *axes['sequence_homology_evidence']['record_refs']])))
    annotations = scoring_sheet(view.records, axes, claims, organism, features)
    return {**view.parent_input, 'axes': axes, 'claims': claims,
            'features': features, 'feature_calls': feature_lines(features),
            'annotations': annotations,
            'genome_annotation': genome_annotation(view.records, features, annotations, axes, organism),
            'groups': {slot: groups_of(slot, lines) for slot in axes},
            'commissions': commissions, 'units': units,
            'organism': {**organism, 'passed_down': passed_down(organism)}}
