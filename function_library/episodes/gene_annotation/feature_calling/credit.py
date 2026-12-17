"""The credit of the feature calling head.

The credit is the feature credit of the graded sheets this episode holds over the commissioned scope
(``feature_candidates.feature_table``): the entries of the slots (the candidate feature calls), what more support of a
listed slot and the claims in no listed slot earned (the rise of ``S / (S + 1)``), and the differentials of the two
leading rival slots, counted as soon as a graded sheet is held. No model step stands between a graded result and its being counted. A slot's
score is not the credit: the score is how well a type at a location is supported (and is part of the scoring of the
annotations that belong to that feature), the credit is what this episode gained.

Every action has a finite max potential, derived from how its program operates on a stretch of a given length (the
owner, 2026-11-25: "For a given slice of genome, they can only annotate so much right? so they can only at most provide X score.
just think about the density of potential RNA genes on any given segment"): ``search_max_potential``,
``rna_scan_max_potential``, ``gene_finding_max_potential``. An action that is already made earns nothing if made again: 0."""
import json
import math
from pathlib import Path

from function_library.grading.feature_types import KINDS
from function_library.jobs.bvbrc_job_route import SPECS

# importing a converter enters its reader and its family's weight into the sheet of feature calls
from function_library.grading import blast_claims, infernal_calls, prodigal_calls
from function_library.grading.feature_candidates import (
    ABOVE,
    COMPETING,
    RIVAL_LETTERS,
    RNA_SHARE,
    RNA_UNITS,
    SAME_SHARE,
    SHEET_WEIGHT,
    feature_table,
    held_sources,
)

from function_library.tools.blast_search import PROGRAM_UNITS
from function_library.tools import bvbrc_blast_search as bvbrc

from function_library.tools.prodigal_gene_calls import (
    MODE_CODES,
    SEARCHED_MOLECULES as PRODIGAL_LETTERS,
    prodigal_mode,
)

from .task import (CMSCAN, CMSCAN_LETTERS, DATABASES, PRODIGAL, PROGRAMS, SEARCH, code_share, expected_code,
                   gene_findings_made, offered_codes, rna_scans_made, searchable)


class FeatureDifferentialCredit:
    """The definition record of the head's credit and its estimator kind."""
    yield_method = 'forecast'

    def as_record(self):
        return {'kind': 'feature_differential_credit', 'episode': 'feature_calling',
                'feature_call': 'a_statement_of_a_feature_with_its_start_and_its_end_type_position_ranges_strand',
                'claim': 'a_statement_that_letters_lie_inside_a_feature_of_a_type_and_reading_with_at_most_one_end',
                'slot': 'the_feature_calls_that_are_the_same_one_type_strands_agree_coding_calls_share_letters_in_one_frame_other_types_share_same_share_of_the_longer_call',
                'same_share': SAME_SHARE,
                'claim_in_slot': 'same_type_strands_agree_letters_wholly_inside_one_version_with_every_end_it_claims_and_in_the_slots_frame',
                'waiting_claim': 'a_claim_no_slot_includes_kept_as_stated_adds_to_no_score',
                'within': 'type_under_the_others_in_the_hierarchy_strands_agree_letters_wholly_inside_and_a_part_of_a_protein_in_its_coding_sequences_frame',
                'types_above': {kind: list(above) for kind, above in ABOVE.items()},
                'test': 'one_graded_sheet_of_one_sequence_from_one_source',
                'support': 'sum_over_tests_of_sheet_weight_times_the_tests_bits_at_the_slots_calls_and_claims',
                'blast_claim_bit': 'top_hit_strength_times_run_over_run_plus_one_times_taxa_factor_of_the_run',
                'score': 'support_over_support_plus_one_at_the_slot_plus_that_at_every_slot_within_it',
                'sheet_weights': dict(SHEET_WEIGHT),
                'rivals': ('two_slots_of_a_competing_type_neither_one_slot_nor_nested_that_share_rival_letters_or_more_'
                           'or_more_than_rna_share_of_the_rna_gene_when_one_is_an_rna_unit'),
                'competing_types': list(COMPETING), 'rival_letters': RIVAL_LETTERS,
                'rna_units': list(RNA_UNITS), 'rna_share': RNA_SHARE,
                'rival_is': 'a_competitor_for_letters_not_a_verdict_nothing_is_removed_or_lowered',
                'measurable': 'the_test_can_speak_of_the_slots_kind',
                'settling': 'slots_claims_in_them_and_waiting_claims_follow_from_all_the_records_held_whatever_their_order',
                'counting': 'tests_in_the_order_they_came_over_what_all_held_records_settle',
                'entry': 'support_over_support_plus_one_of_the_slots_own_support',
                'more_support': 'more_support_of_a_listed_slot_earns_the_rise_of_its_support_over_support_plus_one',
                'claim_credit': 'a_claim_in_no_listed_slot_earns_the_rise_of_support_over_support_plus_one_of_the_claims_of_its_type_and_reading_on_its_letters_and_that_is_taken_off_the_first_entry_of_a_slot_that_counts_it',
                'differential': 'abs_difference_of_the_moves_of_the_two_leading_rival_slots_listed_before_the_test_that_it_can_measure',
                'credit': 'sum_of_entries_more_support_claim_credits_and_differentials', 'maximum': 'none',
                'repeat': 'earns_nothing',
                'one_reading': 'tests_under_different_values_of_one_dimension_of_the_whole_sequence_such_as_its_genetic_code_are_alternatives_only_the_value_its_tests_state_the_most_support_for_counts',
                'reading_support': 'what_a_test_states_for_the_value_it_was_made_under_for_a_genetic_code_the_gene_finders_own_score_of_its_genes_summed_counted_at_the_tests_share',
                'reading_share': 'one_plus_the_organisms_support_of_a_value_the_test_stands_for_over_one_plus_its_highest_support_of_any_value_the_organisms_support_of_a_genetic_code_is_the_score_of_the_leading_candidate_taxon_or_of_its_rival_whose_code_it_is',
                'share_applies_to': 'what_a_test_states_for_its_value_and_the_bit_of_every_statement_the_test_makes',
                'can_step_down': 'when_a_later_call_joins_two_slots_the_seconds_entry_is_no_longer_counted'}


def held_table(summary, records):
    """The sheet of the scope from the graded sources this episode holds: those of its own searches, and any graded
    source it was given with the commission. A feature record given without a graded source is shown to the model and
    adds to no score."""
    return feature_table(records, summary['scope'], held_sources(records))


def credit(summary, records):
    """The feature credit of the held graded sheets over the commissioned scope."""
    return held_table(summary, records)['credit']


def _searched(arguments):
    """The (searched sequence, program, database) of a commission of the search child."""
    return (arguments['searched_ref'], arguments['program'], arguments['database'])


def extracted_searches(summary):
    """The (searched sequence, program, database) of the searches whose result this episode holds."""
    return [(search['query_ref'], search['program'], search['database']) for search in summary['searches']
            if search['graded']]


def open_searches(summary):
    """The searches that can still be sent, as (searched sequence, program, database): every held sequence the service
    can take as a query (``task.searchable``), with every
    program that takes its letters and every database of this head that holds what that program searches, that has not
    been sent yet (no search of it held; a commission that failed holds none). Which program takes which letters is the
    search library's own table."""
    sent = {(search['query_ref'], search['program'], search['database']) for search in summary['searches']}
    return [(ref, program, database)
            for ref, letters in summary['held_sequences'].items() if searchable(summary, ref)
            for program in PROGRAMS if PROGRAM_UNITS[program][0] == bvbrc.MOLECULE_UNITS[letters]
            for database, entry in DATABASES.items() if entry['unit'] == PROGRAM_UNITS[program][1]
            and (ref, program, database) not in sent]


# What ``max_potential`` means for each action type the head offers. The forecast controller learns each action's
# typical gain only from ledger rows recorded under the same credit definition and the same name of that action's max
# potential (``yield_estimator.py``). Every offered action has one.
MAX_POTENTIALS = {SEARCH: 'feature_calling_max_potential',
                  PRODIGAL: 'gene_finding_max_potential_at_the_share_of_its_genetic_code',
                  CMSCAN: 'feature_calling_max_potential'}


def open_gene_findings(summary):
    """The Prodigal runs that can still be made, as (searched sequence, genetic code): every held sequence of its
    letters with every code the mode of its length can take (``task.offered_codes``), that is not held (a run that
    failed holds none and can earn)."""
    made = gene_findings_made(summary)
    return [(ref, code) for ref, letters in summary['held_sequences'].items() if letters in PRODIGAL_LETTERS
            for code in offered_codes(summary, ref) if (ref, code) not in made]


def open_rna_scans(summary, ctx):
    """The cmscan runs that can still be made, as (searched sequence, database): every held sequence of its letters
    with every covariance database of the run's settings, that is not held (a run that failed holds none and can
    earn)."""
    made = rna_scans_made(summary)
    return [(ref, database) for ref, letters in summary['held_sequences'].items() if letters in CMSCAN_LETTERS
            for database in ctx.settings.get('covariance_databases', {}) if (ref, database) not in made]


def gene_finding_max_potential(summary, ref, code):
    """The most the credit can rise by one Prodigal run on the sequence ``ref`` under the genetic code ``code``. Prodigal calls no gene under 90 letters
    (60 at an edge of the sequence) and lets two genes share at most 60 letters, so on one strand each further gene needs
    at least 30 letters of its own: at most ``length // 30 + 1`` genes a strand, twice that on both. A call's bit is its
    confidence as a share, at most 1, times the weight of its family, times the share of itself the run counts for
    given the organism (``task.code_share``: 1 under the organism's code, less under another). A call that opens a slot earns at most its score:
    its own bit and the support of the waiting coding claims that come to sit in it (each waiting claim sits in at most
    one such slot: two coding calls that share letters in one frame are one slot), less what those claims were already
    paid; a call cut off at an end is a claim and earns at most its bit, whether it waits or sits in a slot called
    before it (what it earned is taken off a later entry that counts it, never paid twice). One differential, at most
    the weight. So: the weight times the share times the number of genes, plus the support of the waiting coding claims
    of the scope, plus the weight."""
    weight = SHEET_WEIGHT[prodigal_calls.FAMILY]
    genes = 2 * (summary['sequence_lengths'][ref] // 30 + 1)
    waiting = sum(claim['support'] for finding in summary['target_findings'] for claim in finding['waiting_claims']
                  if claim['kind'] == prodigal_calls.CODING)
    # Findings under different genetic codes are alternatives in the sheet of feature calls, where one genetic code
    # controls the scoring of a run and the other genetic codes are set aside (the owner's rule, 2026-11-25: a finding
    # earns once per genetic code, one genetic code per run controls the scoring, and the scores of different genetic
    # codes are kept apart). The codes differ in their max potential by their share alone.
    return weight * code_share(summary, ref, code) * genes + waiting + weight


def waiting_support(summary, ref):
    """The support of the claims that wait on the sequence ``ref``: what the entry of a slot a unit's own feature call
    opens can gain from claims held before it (each sits in the slot with its support; what a claim was already paid is
    taken off, so this is an upper bound)."""
    return sum(claim['support'] for finding in summary['target_findings'] if finding['target_ref'] == [ref]
               for claim in finding['waiting_claims'])


def search_max_potential(summary, ref, program, database):
    """The most the credit can rise by one search of the sequence ``ref``. A claim earns at most its weighted bit, and
    the claims of one search with one reading share no letter (they would be one place): one reading holds at most
    ``length // span + 1`` of them, ``span`` the shortest stretch an
    alignment the search reports can cover. The search reports an alignment only under its E-value cutoff (the
    application's default), which needs at least ``log2(letters searched / cutoff)`` bits (the database counted as one letter: the least it can be). Nucleotides give
    at most 2 bits a letter. Proteins under the service's scoring (BLOSUM62, gapped: lambda 0.267, K 0.041, the highest
    substitution score 11) give at most 4.24 bits a residue after 4.6 bits, and a residue is three letters. The readings:
    six frames against proteins; against nucleotide entries the two strands for each type an entry can be of. The service
    returns at most its hit limit (the application's default), which bounds the claims too. A claim's value is below 1,
    times the weight of its family. A hit that reaches both ends of its entry is a feature call: the entry of the slot
    it opens can also gain the support of the claims that wait (``waiting_support``). One differential, at most the
    weight."""
    parameters = {item['id']: item for item in json.loads((SPECS / 'Homology.json').read_text())['parameters']}
    length = summary['sequence_lengths'][ref]
    bits = math.log2(length / parameters['blast_evalue_cutoff']['default'])
    if DATABASES[database]['unit'] == 'aa':
        family, readings, span = 'protein_similarity', 6, 3 * max(1, math.ceil((bits - 4.6) / 4.24))
    else:
        family, readings, span = 'nucleotide_similarity', 2 * len(KINDS), max(1, math.ceil(bits / 2))
    claims = min(parameters['blast_max_hits']['default'], readings * (length // span + 1))
    return SHEET_WEIGHT[family] * claims + waiting_support(summary, ref) + SHEET_WEIGHT[family]


def rna_scan_max_potential(summary, ref, database, ctx):
    """The most the credit can rise by one cmscan run on the sequence ``ref``. RNA genes are not dense without limit: a
    hit is reported only at or above its family's threshold, a covariance model gives at most 2 bits a letter, so no hit
    is shorter than half the lowest threshold of the database in letters; and of the hits of one strand that share
    letters Infernal marks one as the best and the converter leaves out those it marks as overlapped by it. So one strand
    holds at most ``length // shortest + 2`` statements (the 2: a hit cut off at each edge), twice that on both. A
    statement's value is below 1, times the weight of its family. One differential, at most the weight. (A hit marked
    ``$``, overlapped by a better hit that is the second or later of its group, is kept and adds to the count this
    argument gives: the bound is the episode's estimate.)"""
    manifest = json.loads(Path(ctx.settings['covariance_databases'][database]).read_text())
    index = json.loads(Path(manifest['files']['family_index']['path']).read_text())
    shortest = math.ceil(min(family['ga'] for family in index.values()) / 2)
    weight = SHEET_WEIGHT[infernal_calls.FAMILY]
    # a full hit is a feature call: the entry of the slot it opens can also gain the support of the claims that wait
    return weight * 2 * (summary['sequence_lengths'][ref] // shortest + 2) + waiting_support(summary, ref) + weight


def max_potential(summary, records, action_type, arguments, ctx):
    """The most the head's credit can rise if the action ``action_type`` with ``arguments`` is the next unit (the
    module's description): the max potential of that run when it can still be made, 0 when it is already made. With no
    arguments: the highest over the runs that can still be made (for a search, also the one left running), 0 when none
    is left: nothing more can be earned, and the forecast of 0 lets the episode stop."""
    if action_type not in MAX_POTENTIALS:
        raise ValueError('feature_calling_max_potential_of_unknown_action:' + str(action_type))
    if action_type == PRODIGAL:
        still = open_gene_findings(summary)
        if arguments is not None:
            key = (arguments['searched_ref'], arguments['code'])
            return gene_finding_max_potential(summary, *key) if key in still else 0.0
        return max((gene_finding_max_potential(summary, ref, code) for ref, code in still), default=0.0)
    if action_type == CMSCAN:
        still = open_rna_scans(summary, ctx)
        if arguments is not None:
            key = (arguments['searched_ref'], arguments['database'])
            return rna_scan_max_potential(summary, *key, ctx) if key in still else 0.0
        return max((rna_scan_max_potential(summary, ref, database, ctx) for ref, database in still), default=0.0)
    if arguments is not None:
        if _searched(arguments) in extracted_searches(summary):
            return 0.0
        return search_max_potential(summary, *_searched(arguments))
    running = [(search['query_ref'], search['program'], search['database']) for search in summary['searches']
               if search['outstanding']]
    return max((search_max_potential(summary, *search) for search in [*running, *open_searches(summary)]),
               default=0.0)


def best_arguments(summary, records, action_type, ctx):
    """The commission the max potential with no arguments stands for: the continuation of a search left running (its own
    commission again, followed to its result), or ``None`` when none is running (a new search: its fields are the
    model's). A tool's fields are the model's: ``None``."""
    if action_type != SEARCH:
        return None
    running = [search for search in summary['searches'] if search['outstanding']]
    if not running:
        return None
    search = min(running, key=lambda item: item['launched_at'])
    return {'searched_ref': search['query_ref'], 'program': search['program'], 'database': search['database'],
            'resource_id': search['resource_id'], 'until': 'extracted'}


def outcome_pending(summary, records, position):
    """Whether the outcome of unit ``position`` is pending: a commission of the search child that came back with the
    search launched and not extracted. Its rise (nothing is extracted yet) does not measure the search and its seconds
    cover only the launch, so the forecast controller learns from neither; the commission that continues the search is
    the observation."""
    row = summary['units'][position]
    return row['kind'] == 'child' and row['parked']


def situations(summary, records, action_type, arguments, ctx):
    """In which situation a search is made, for the forecast controller's use of the estimate ledger: the letters of the
    searched sequence, then the database, then the program (general to specific). A past search counts for the forecast
    of a search when the two are the same search: the same letters, database and program.
    With arguments: the one situation of that commission. With no arguments: the situation of every search that can
    still be sent (``open_searches``) and of every search left running."""
    def of(ref, program, database):
        return [summary['held_sequences'][ref], database, program]
    if action_type == PRODIGAL:
        # letters, the program, the mode its length gives, and how the genetic code stands to the one expected of the
        # sequence (``task.expected_code``: the organism's, the default when no organism is held): a run under the code
        # expected and a run under any other are two kinds of run, and what one run under another code earned says what
        # a run under yet another will
        def run(ref, code):
            return [summary['held_sequences'][ref], 'prodigal', prodigal_mode(summary['sequence_lengths'][ref]),
                    'expected_code' if code == expected_code(summary, ref) else 'another_code']
        if arguments is not None:
            return [run(arguments['searched_ref'], arguments['code'])]
        return [list(found) for found in dict.fromkeys(tuple(run(ref, code))
                                                       for ref, code in open_gene_findings(summary))]
    if action_type == CMSCAN:
        if arguments is not None:
            return [[summary['held_sequences'][arguments['searched_ref']], 'cmscan', arguments['database']]]
        return [list(found) for found in dict.fromkeys((summary['held_sequences'][ref], 'cmscan', database)
                                                       for ref, database in open_rna_scans(summary, ctx))]
    if arguments is not None:
        return [of(*_searched(arguments))]
    running = [(search['query_ref'], search['program'], search['database']) for search in summary['searches']
               if search['outstanding']]
    return [list(found) for found in dict.fromkeys(tuple(of(*search)) for search in [*running, *open_searches(summary)])]
