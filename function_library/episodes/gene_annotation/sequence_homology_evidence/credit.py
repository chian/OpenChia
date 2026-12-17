"""Credit: the owner's differential credit over the candidate annotations the head holds evidence for (2026-11-20).

``credit(summary, records)`` is ``candidate_table(...)['credit']`` (library: ``grading/sequence_homology_evidence/
candidate_measurements.py``, which reads the held graded sources in the order the head obtained them and calls
``differential_credit``): a candidate annotation with positive evidence is admitted and earns its score; applying a
test earns the difference of the moves of the top two of the candidates already on the list that it measures (one
pair, nothing for any other); a repeat changes nothing, so it earns nothing. The sum has no fixed maximum, so the credit's controller is the
accumulation controller (``yield_estimator.py``); ``A101DifferentialCredit`` is its definition record.

``A101SequenceCredit`` is no longer the credit. It stays as the reader of the residue-similarity index of the
target (``read_details``: the private copy of the old ``native_correspondence_credit.py`` projector, over the
library's ``NativeCorrespondenceScoring``), which the head still reports as a feature of each target
(``axis_findings`` of ``messages/internal_summary.py``). ``read_details`` scores the native BLAST and HMMER gradings
of the received observations inside the scope's target segments and reads only through the custody reader."""
from dataclasses import dataclass
import heapq
import json
from pathlib import Path

from method_loop import UNBOUNDED
from function_library.yield_estimators.yield_control import size_levels


from function_library.grading.native_correspondence import NativeCorrespondenceScoring
from function_library.grading.candidate_measurements import (
    EXPECTED_DISTINGUISHING_SITES,
    REGION_RESIDUES,
    SITE_WEIGHT,
    candidate_standing,
    candidate_table,
    dataset_bests,
    held_groupings,
    held_sources,
    unconfirmed_positions,
)
from function_library.grading.differential_credit import (
    CLUSTER_PSEUDO_COUNT,
    SHEET_WEIGHT,
    cluster_test_bound,
    dataset_test_max_potential,
    metacats_test_max_potential,
    msa_test_max_potential,
    test_max_potential,
)
from function_library.tools import bvbrc_metacats_search as metacats
from function_library.tools.bvbrc_blast_search import DATABASES as BVBRC_DATABASES
from function_library.grading.msa_alignment_sheet import PSSM_SCALE, score_bound, score_floor
from function_library.tools.bvbrc_msa_alignment import (
    alignment_rows,
    commission_size as msa_commission_size,
    plan_rows,
    search_rows,
)
from function_library.tools.all_vs_all_run import (
    MINIMUM_CANDIDATES as ALL_VS_ALL_MINIMUM_CANDIDATES,
    PER_CANDIDATE_RANGE as ALL_VS_ALL_PER_CANDIDATE_RANGE,
    commission_keys as all_vs_all_commission_keys,
)
from function_library.grading.scoring import SCALES, VERSION
from function_library.grading.genomad_grader import VIRUSES
from function_library.grading.ncbi_taxonomy import lineage, prepared_taxonomy
from function_library.grading.search_taxon_claims import ARCHAEA, BACTERIA


@dataclass(frozen=True)
class A101SequenceCredit(NativeCorrespondenceScoring):
    """One deterministic projection for normal actions, details and parents."""
    requires_episode_receipts = True
    requires_known_record_refs = True
    def as_record(self):
        return {'kind': 'a101_native_sequence_correspondence', 'version': VERSION, 'axis': 'A101',
                'sheet': 'convention_015_native_correspondence',
                'supported_algorithms': ['blastp', 'phmmer', 'hmmsearch', 'hmmscan'],
                'inverse_bit_scales': dict(SCALES), 'receipt': 'explicit_known_record_refs',
                'target_aggregation': 'supplied_scope_length_weighted_mean',
                'function_specific_support': 'separate_unknown_without_grounded_inputs',
                'interpretation': 'dimensionless_native_correspondence_not_function_probability',
                'duplicate_handling': 'per_position_max_not_sum_of_hits_or_assertions'}

    def __call__(self, store, scope, *, known_record_refs, assignment=None, episode_id=None, run_id=None):
        return self.read_details(store, scope, known_record_refs=known_record_refs, assignment=assignment,
                                 episode_id=episode_id, run_id=run_id, details_limit=0, details_offset=0)


class A101DifferentialCredit:
    """The definition record of the head's credit and its estimator kind."""
    yield_method = 'forecast'

    def as_record(self):
        return {'kind': 'a101_differential_credit', 'version': 'a101_differential_credit', 'axis': 'A101',
                'measurement': 'subscore_of_one_references_alignments_over_the_scope_regions',
                'subscore_version': VERSION,
                'candidates': 'product_from_database_search_functions_that_are_no_label_of_ignorance_profile_family_reference_sequence',
                'test': 'one_graded_source_kind_with_its_program_and_database',
                'sheet_weights': dict(SHEET_WEIGHT),
                'score': 'sum_over_subscoring_sheets_of_weight_times_sum_of_value_in_test_of_that_kind',
                'database_search_value': 'top_hit_value_times_run_over_run_plus_one_times_taxa_factor_of_the_run',
                'admission': 'first_value_above_zero',
                'entry': 'score_after_the_admitting_test_only',
                'differential': 'abs_difference_of_the_score_moves_of_the_top_two_candidates_listed_before_the_test_that_it_measures_nothing_for_any_other_pair',
                'credit': 'sum_of_entry_scores_and_differentials', 'maximum': 'none',
                'dataset': 'tests_of_one_dataset_earn_their_largest_test_credit_once_and_sheet_reads_largest_value',
                'metacats': 'target_positions_of_stretches_of_matched_conserved_sites_confirmed_significant_not_covered_before_over_region_residues_times_expected_sites_times_site_weight_msa_family',
                'cluster_evidence': 'top_pair_times_min_r_entry_times_own_r_r_is_n_over_n_plus_pseudo_count_value_stays_share',
                'cluster_pseudo_count': CLUSTER_PSEUDO_COUNT,
                'repeat': 'earns_nothing'}


def real_groupings(records):
    """The groupings this episode holds that join something: a joining record with no group is no grouping (the credit reads it
    as found)."""
    return [grouping for grouping in held_groupings(records) if grouping]


def grouping_in_force(summary, records):
    """The latest joining of its candidates this episode made (``annotation_settling.settle_annotations``) when it joins any of them,
    else ``None``: before the first joining, or when it joined none, the table is read as found."""
    held = held_groupings(records)
    return held[-1] if held and held[-1] else None


def held_candidate_table(summary, records):
    """The table of candidates of the records this episode holds over the commissioned scope, its credit over the
    groupings it holds and, with a grouping in force, its candidates rescored under it."""
    return candidate_table(records, summary['scope'], held_sources(records), grouping_in_force(summary, records))


def grouping_room(summary, records, action_type):
    """What a grouping can add to the as-found max potential of one further test: one differential. The max potentials below are
    proved for the table as found. With a grouping held, the credit is the highest ``credit_under`` over the held
    groupings, and one further test raises each of them by its entries as found (which the as-found max potential covers)
    plus ONE differential of the two leading candidates read under that grouping, which may be a pair the as-found
    max potential did not count (a group whose listed member the test does not measure, a group against a third candidate).
    That differential is the difference of two values of the test, so it is at most the largest value the test can
    give one candidate: the sheet weight for a test whose values are in [0, 1] (search, scan, pairwise comparison,
    clustering: the evidence of a clustering is at most 1), the widest range a group's value can span for an alignment (the PSSM
    bound less the floor of a group of as many sequences as a search has hits, ``bvbrc_hit_bound``, over the longest target:
    ``msa_alignment_sheet.score_bound`` less ``score_floor``, x ``PSSM_SCALE`` x the msa sheet weight) and the whole target for a MetaCATS report (a candidate's covered positions are at most
    the target's length: that / ``REGION_RESIDUES`` x ``EXPECTED_DISTINGUISHING_SITES`` x ``SITE_WEIGHT`` x the msa sheet
    weight). So the as-found max potential plus this is a proved bound under every held grouping; it is not tight."""
    family = {'pairwise_blast': 'pairwise', 'bvbrc_blast': 'database_search', 'hmmer_profile_scan': 'profile_scan',
              'all_vs_all': 'cluster'}.get(action_type)
    if family is not None:
        return SHEET_WEIGHT[family]
    length = max(records.subject_length(target) for target in summary['targets'] if target in summary['held_sequences'])
    if action_type == 'bvbrc_msa':
        return (score_bound(bvbrc_hit_bound(), length) - score_floor(bvbrc_hit_bound(), length)) * PSSM_SCALE * SHEET_WEIGHT['msa']
    return length / REGION_RESIDUES * EXPECTED_DISTINGUISHING_SITES * SITE_WEIGHT * SHEET_WEIGHT['msa']


def credit(summary, records):
    """The differential credit of the held graded sources over the commissioned scope: counted as soon as a graded
    sheet is held. No assessment or reasoning commit switches it on or off, and no model step stands between a graded
    result and its being counted. A child's credit is information in the summary and is never added."""
    return held_candidate_table(summary, records)['credit']


BVBRC_HOMOLOGY_SPEC = (Path(__file__).parents[3] / 'forms' / 'application_service_specs' / 'original' / 'Homology.json'
)


def bvbrc_hit_bound():
    """The most hits a BV-BRC Homology search returns: the default of the application's parameter ``blast_max_hits`` in
    the retained application definition (the route sets no other value)."""
    (parameter,) = [item for item in json.loads(BVBRC_HOMOLOGY_SPEC.read_text())['parameters']
                    if item['id'] == 'blast_max_hits']
    return parameter['default']


def msa_state(summary, records):
    """What the max potential of one alignment reads, once per call: where the candidates stand, and a cache of the searches' product rows."""
    return {'standing': candidate_standing(records, summary['scope'], held_sources(records)), 'rows': {}, 'plans': {}}


def msa_value(state, records, query, search_ref, candidates):
    """The proved maximum of one commission of ``bvbrc_msa`` that is not an exact repeat (see ``max_potential``: a repeat of a
    held or commissioned (search, candidate set) is 0 there, ``msa_refused`` in ``msa_best``):
    ``differential_credit.msa_test_max_potential`` over the plan's function groups, each between ``msa_alignment_sheet.score_floor``
    and ``score_bound`` (its size, the target's length) x ``PSSM_SCALE`` x the msa sheet weight. An alignment of a search that
    holds one already, with another set of candidates, is bounded the same way: what it can add above the dataset's best so
    far is never more than that."""
    if search_ref not in state['rows']:
        state['rows'][search_ref] = search_rows(records, {'subject_refs': [query]}, search_ref)
    plan = state['plans'].setdefault((search_ref, tuple(sorted(candidates))),
                                     alignment_rows(state['rows'][search_ref], sorted(candidates)))
    names = sorted({row['candidate'] for row in plan})
    sizes = {name: sum(1 for row in plan if row['candidate'] == name) for name in names}
    length = records.subject_length(query)
    return msa_test_max_potential(state['standing'].get(query, {}),
                                  {'product:' + name: score_bound(sizes[name], length) * PSSM_SCALE * SHEET_WEIGHT['msa']
                                   for name in names},
                                  {'product:' + name: score_floor(sizes[name], length) * PSSM_SCALE * SHEET_WEIGHT['msa']
                                   for name in names},
                                  ['product:' + name for name in names])


def msa_refused(summary, search_ref, names):
    """Whether ``msa_best`` leaves this commission out: an exact repeat (the same search and the same set of candidates): an
    alignment product of it is held, or it was commissioned and no outstanding job of it is continued."""
    ordered = sorted(names)
    if any(search_ref in row['used'] and row['settings']['candidates'] == ordered
           for row in summary['reusable_alignments']):
        return True
    commissioned = [(row['arguments']['search_ref'], sorted(row['arguments']['candidates']))
                    for row in summary['units'] if row['kind'] == 'child' and row['slot'] == 'bvbrc_msa']
    return (search_ref, ordered) in commissioned and not any(
        job['outstanding'] and job['identity']['search_ref'] == search_ref
        and job['identity']['candidates'] == ordered for job in summary['bvbrc_msa_jobs'])


def msa_best(summary, records):
    """``(max_potential, arguments)`` of the commission of ``bvbrc_msa`` with the largest proved maximum among those the head's checks
    would accept now: every held graded search with at least two admitted candidates (``summary['msa_options']``) and every
    subset of at least two of them (in the option's order), a repeat of a held or commissioned (search, candidate set) left
    out; ties go to the smaller candidate set (a candidate that adds nothing is not named), then the first found.
    ``(0.0, None)`` when there is none. More than 12 admitted candidates: only the full set is tried (the maximum is not
    lowered by adding a candidate); when the full set is a repeat, a new candidate set of the search can still be
    commissioned and its bound is that of the full set, computed as for a non-repeat, with arguments ``None`` (no set is
    named): 0 only when every candidate set of the search is held or commissioned."""
    state, best = msa_state(summary, records), (0.0, None)
    for item in summary['msa_options']:
        names = item['candidates']
        if len(names) < 2 or summary['held_sequences'].get(item['query_ref']) != 'protein':
            continue
        subsets = ([names] if len(names) > 12 else [[name for i, name in enumerate(names) if mask >> i & 1]
                                                   for mask in range((1 << len(names)) - 1, 0, -1)])
        for chosen in subsets:
            if len(chosen) < 2:
                continue
            refused = msa_refused(summary, item['search_ref'], chosen)
            if refused and len(names) <= 12:
                continue
            value = msa_value(state, records, item['query_ref'], item['search_ref'], chosen)
            if value > best[0] + 1e-12 or (best[1] is not None and abs(value - best[0]) <= 1e-12 and value > 0
                                           and len(chosen) < len(best[1]['candidates'])):
                best = (value, None if refused else {'query_ref': item['query_ref'], 'search_ref': item['search_ref'],
                                                     'candidates': list(chosen)})
    return best


def metacats_refused(summary, records, alignment_ref):
    """Whether a MetaCATS commission of this alignment is a repeat:
    a report of its groups is held (the reuse check), or it was commissioned and
    no outstanding job of it is continued."""
    if metacats.reusable_report(records, alignment_ref) is not None:
        return True
    commissioned = [row['arguments']['alignment_ref'] for row in summary['units']
                    if row['kind'] == 'child' and row['slot'] == 'bvbrc_metacats']
    groups = metacats.group_artifact_ref(metacats.plan(records, alignment_ref))
    return alignment_ref in commissioned and not any(
        job['outstanding'] and job['identity']['groups_ref'] == groups for job in summary['bvbrc_metacats_jobs'])


def metacats_value(summary, records, alignment_ref, standing=None):
    """The proved maximum of one commission of ``bvbrc_metacats`` of the held alignment ``alignment_ref`` (see ``max_potential``): 0 when
    it is a repeat (``metacats_refused``); else ``differential_credit.metacats_test_max_potential`` over the alignment's group candidates,
    each at most (the positions its matched stretches in the alignment cover that no held report covered) / ``REGION_RESIDUES`` x
    ``EXPECTED_DISTINGUISHING_SITES`` x ``SITE_WEIGHT`` x the msa sheet's weight."""
    if metacats_refused(summary, records, alignment_ref):
        return 0.0
    scope, sources = summary['scope'], held_sources(records)
    target, open_positions = unconfirmed_positions(records, scope, sources, alignment_ref)
    names = [group['product'] for group in metacats.plan(records, alignment_ref)['groups']]
    if standing is None:
        standing = candidate_standing(records, scope, sources)
    return metacats_test_max_potential(standing.get(target, {}),
                                       {'product:' + name: open_positions.get(name, 0) / REGION_RESIDUES
                                        * EXPECTED_DISTINGUISHING_SITES * SITE_WEIGHT * SHEET_WEIGHT['msa']
                                        for name in names},
                                       ['product:' + name for name in names])


def metacats_best(summary, records):
    """``(max_potential, arguments)`` of the commission of ``bvbrc_metacats`` with the largest proved maximum among the alignments a
    commission may name now (``summary['metacats_options']``; the first found on a tie), as ``{'query_ref', 'alignment_ref'}``
    (the resource and ``until`` do not change the max potential). ``(0.0, None)`` when none can earn."""
    best, standing = (0.0, None), candidate_standing(records, summary['scope'], held_sources(records))
    for item in summary['metacats_options']:
        value = metacats_value(summary, records, item['alignment_ref'], standing)
        if value > best[0] + 1e-12:
            best = (value, {'query_ref': item['query_ref'], 'alignment_ref': item['alignment_ref']})
    return best


def all_vs_all_sizes(records, query, search_ref, names, per_candidate, rows=None):
    """``{'product:<name>': n}``: each named candidate's sequences in the set of the commission (``all_vs_all_run.set_members``
    plans it with ``plan_rows`` over the held search: each candidate's hits by value, one per distinct sequence, the first
    ``per_candidate``). ``rows`` are the search's ``search_rows`` when the caller holds them."""
    rows = search_rows(records, {'subject_refs': [query]}, search_ref) if rows is None else rows
    plan = plan_rows(rows, list(names), per_candidate)
    return {'product:' + name: sum(1 for row in plan if row['candidate'] == name) for name in names}


def all_vs_all_value(standing, bests, query, search_ref, sizes, room):
    """The proved maximum of one commission of ``all_vs_all`` that the head's check accepts (see ``max_potential``):
    ``differential_credit.cluster_test_max_potential`` over the named product candidates with their planned sizes (``all_vs_all_sizes``),
    less the dataset's (the search's) best test credit so far (``dataset_bests``); with a grouping held, the bound of the test
    plus ``room`` (``grouping_room``) less that best, never below 0. ``standing`` and ``bests`` are
    ``candidate_standing`` and ``dataset_bests`` of the head."""
    return dataset_test_max_potential(cluster_test_bound(standing.get(query, {}), sizes) + room,
                                      bests.get(query, {}).get(search_ref, 0.0))


def all_vs_all_room(summary, records):
    """What a held grouping can add to the cluster test's bound (``grouping_room``): 0 with no real grouping held (``real_groupings``)."""
    return grouping_room(summary, records, 'all_vs_all') if real_groupings(records) else 0.0


def all_vs_all_best(summary, records):
    """``(max_potential, arguments)`` of the commission of ``all_vs_all`` with the largest proved maximum among those the head's check
    (``all_vs_all_run.check_commission``) would accept now: the query a protein sequence of the scope, a held graded search of it
    (``summary['msa_options']``), two or more of the candidates admitted from it, the candidate set of that search not
    commissioned or graded before at any ``per_candidate`` (``commission_keys``: the same candidates again are a replicate). The
    arguments are ``{'query_ref', 'search_ref', 'candidates', 'per_candidate'}``; ``(0.0, None)`` when none can earn.

    The max potential of a set ``S`` is ``w (sum of r_c over the unlisted c in S + min(r_a, r_b))``, ``a`` and ``b`` the top two listed
    candidates of ``S`` by score (``cluster_test_max_potential``), less the dataset's best (with a grouping held, the bound plus ``all_vs_all_room``: ``all_vs_all_value``). It does not fall when ``per_candidate`` rises (a
    candidate's planned sequences do not fall, so its evidence ``n / (n + 4)`` does not fall, and the top two do not depend on
    it): the commission is at the largest ``per_candidate``, and each candidate's planned size is its own (``plan_rows`` plans each
    candidate alone), so the sizes are planned once. It is NOT monotone in the candidate set (a listed candidate added above the pair
    replaces a member of it). So the sets are searched best first: the largest set of each kind (``a`` and ``b`` the top two listed,
    every unlisted candidate and every listed one below ``b``; or one listed, or none) is a start; a start that is commissioned is
    expanded into the sets with one candidate fewer (never fewer than ``ALL_VS_ALL_MINIMUM_CANDIDATES``), each worth no more
    than it unless it changes the top two, and the first set popped that is not commissioned is the maximum (a set not
    commissioned of a kind is reached from that kind's start by removing one candidate at a time, the values of which do not rise, and the
    first one of the chain that is not commissioned was on the queue before any worth less). A winner is then reduced by removing the
    candidates that add nothing (later in the option's order first), when what is left is not commissioned. Ties: the options in
    their order, then the order of discovery."""
    scope, high = summary['scope'], ALL_VS_ALL_PER_CANDIDATE_RANGE[1]
    options = [item for item in summary['msa_options'] if item['query_ref'] in summary['targets']
               and summary['held_sequences'].get(item['query_ref']) == 'protein'
               and len(set(item['candidates'])) >= ALL_VS_ALL_MINIMUM_CANDIDATES]
    if not options:
        return (0.0, None)
    sources = held_sources(records)
    standing = candidate_standing(records, scope, sources)
    bests, room = dataset_bests(records, scope, sources), all_vs_all_room(summary, records)
    commissioned, best = all_vs_all_commission_keys(summary), (0.0, None)
    for item in options:
        query, search, names = item['query_ref'], item['search_ref'], list(dict.fromkeys(item['candidates']))
        held, place = standing.get(query, {}), {name: i for i, name in enumerate(names)}
        sizes = all_vs_all_sizes(records, query, search, names, high, search_rows(records, {'subject_refs': [query]}, search))

        def value(chosen):
            return all_vs_all_value(standing, bests, query, search, {'product:' + name: sizes['product:' + name] for name in chosen}, room)
        listed = sorted((name for name in names if held.get('product:' + name, {}).get('listed')),
                        key=lambda name: (-held['product:' + name]['score'], 'product:' + name))
        unlisted = [name for name in names if name not in listed]
        starts = [frozenset(unlisted)] + [frozenset(unlisted) | {name} for name in listed] + [
            frozenset(unlisted) | set(listed[i:i + 1] + listed[j:]) for i in range(len(listed)) for j in range(i + 1, len(listed))]
        queue, seen, found = [], set(), 0
        for chosen in starts:
            if len(chosen) >= ALL_VS_ALL_MINIMUM_CANDIDATES and chosen not in seen:
                seen.add(chosen)
                heapq.heappush(queue, (-value(chosen), found, chosen))
                found += 1
        winner = None
        while queue:
            negative, _, chosen = heapq.heappop(queue)
            if (search, sorted(chosen)) not in commissioned:
                winner = (-negative, chosen)
                break
            if len(chosen) > ALL_VS_ALL_MINIMUM_CANDIDATES:
                for name in sorted(chosen, key=place.get):
                    smaller = chosen - {name}
                    if smaller not in seen:
                        seen.add(smaller)
                        heapq.heappush(queue, (-value(smaller), found, smaller))
                        found += 1
        if winner is None or winner[0] <= best[0] + 1e-12:
            continue
        top, chosen = winner
        for name in sorted(chosen, key=place.get, reverse=True):
            smaller = chosen - {name}
            if (len(smaller) >= ALL_VS_ALL_MINIMUM_CANDIDATES and abs(value(smaller) - top) <= 1e-12
                    and (search, sorted(smaller)) not in commissioned):
                chosen = smaller
        best = (top, {'query_ref': query, 'search_ref': search, 'candidates': sorted(chosen, key=place.get), 'per_candidate': high})
    return best


def unsearched_databases(summary, query):
    """The BV-BRC databases that hold no graded search of ``query``: the databases a new search of it can still be
    sent to. The databases hold different proteins (``bacteria-archaea``, ``viral-reference``), so a graded search of one
    says nothing of what the other holds."""
    graded = {row['database'] for row in summary['bvbrc_searches'] if row['query_ref'] == query and row['graded']}
    return [database for database in BVBRC_DATABASES if database not in graded]


def bvbrc_blast_best(summary, records):
    """``(max_potential, arguments)`` of ``bvbrc_blast`` over the scope's held sequences with a database not yet searched
    (``unsearched_databases``; the max potential ``max_potential`` gives with ``arguments`` ``None``; the first query on a tie). The arguments are the continuation of the
    query's outstanding search (its query, program, database and resource, and ``until`` ``extracted``: the one commission
    of that query the head's check accepts while it is outstanding; it extracts what the launch started, so its max potential is
    the search's), or ``None`` when the query has no outstanding search (a new search: its fields are the model's)."""
    standing, limit, best = candidate_standing(records, summary['scope'], held_sources(records)), bvbrc_hit_bound(), None
    for query in (ref for ref in summary['targets'] if ref in summary['held_sequences']):
        searches = [row for row in summary['bvbrc_searches'] if row['query_ref'] == query]
        if not unsearched_databases(summary, query):
            continue
        products = [candidate for candidate in standing.get(query, {}) if candidate.startswith('product:')]
        value = test_max_potential(standing.get(query, {}), products, 'database_search', unseen=limit, limit=limit)
        if best is None or value > best[0] + 1e-12:
            best = (value, [row for row in searches if row['outstanding']])
    if best is None:
        return (0.0, None)
    value, outstanding = best
    return (value, None if not outstanding else {
        'query_ref': outstanding[0]['query_ref'], 'program': outstanding[0]['program'],
        'database': outstanding[0]['database'], 'resource_id': outstanding[0]['resource_id'], 'until': 'extracted'})


def best_arguments(summary, records, action_type, ctx):
    """The commission that reaches the action's max potential asked with ``arguments`` ``None`` (``max_potential``), as the arguments a
    decision can name, or ``None`` when no choice of arguments changes the action's max potential or none can earn
    (the actions whose arguments the max potential does not distinguish here). For ``bvbrc_blast``: the
    continuation (``until`` ``extracted``) of the outstanding search of the query that reaches the max potential, when it has one
    (``bvbrc_blast_best``; a new search: ``None``). For ``bvbrc_msa``:
    the query, the search and the candidates (a subset of those admitted) (``msa_best``). For
    ``bvbrc_metacats``: the query and the alignment (``metacats_best``). For ``all_vs_all``: the query, the search, the
    candidates and the sequences per candidate (``all_vs_all_best``)."""
    if action_type == 'bvbrc_blast':
        return bvbrc_blast_best(summary, records)[1]
    if action_type == 'bvbrc_msa':
        return msa_best(summary, records)[1]
    if action_type == 'bvbrc_metacats':
        return metacats_best(summary, records)[1]
    if action_type == 'all_vs_all':
        return all_vs_all_best(summary, records)[1]
    return None


# The kinds of organism a database search's forecast is kept apart by, each by the taxon that heads its lineages (the
# owner, 2026-12-08: "it can know kind if you mean bacterial, viral, archaea, etc.., so it can judge likely outcome
# better").
EUKARYOTA = 2759
ORGANISM_KINDS = {VIRUSES: 'viral', BACTERIA: 'bacterial', ARCHAEA: 'archaeal', EUKARYOTA: 'eukaryotic'}


def situations(summary, records, action_type, arguments, ctx):
    """In which situation an action is taken, for the forecast controller (``yield_estimator.py``). An alignment
    (``bvbrc_msa``) names one: ``first_alignment`` when the head holds no graded alignment of the commission's protein
    (no row of ``summary['held_alignments']`` whose source has ``query_ref`` as its target), ``further_alignment`` when
    it holds one. A database search (``bvbrc_blast``) names the kind of organism the query's DNA is from
    (``ORGANISM_KINDS``: the kind the lineage of the leading candidate organism of ``summary['organism_candidates']``
    lies in), and no name when the commissioner passed no leading candidate or its lineage lies in none of the kinds.
    No other action names a situation. An alignment (``bvbrc_msa``) and a MetaCATS report
    (``bvbrc_metacats``) state the size of the commission's job (``yield_control.size_levels`` of the tool's
    ``commission_size``: the fields its job rows record), which only the head's cost estimator reads. With
    ``arguments`` ``None``: of the commission the action's max potential is for (``best_arguments``; none: no name and no size,
    except a new candidate set of a search whose full set is held or commissioned (``msa_best``: a positive max potential
    with no arguments), which is ``further_alignment`` with no size)."""
    if action_type == 'bvbrc_blast':
        return [[ORGANISM_KINDS[taxon] for row in summary['organism_candidates'] if row['role'] == 'leader'
                 for taxon in lineage(prepared_taxonomy(), row['taxon_id']) if taxon in ORGANISM_KINDS]]
    sizes = {'bvbrc_msa': msa_commission_size, 'bvbrc_metacats': metacats.commission_size}
    if action_type in sizes and arguments is None:
        arguments = best_arguments(summary, records, action_type, ctx)
        if action_type == 'bvbrc_msa' and arguments is None and msa_best(summary, records)[0] > 0:
            return [['further_alignment']]
    if action_type not in sizes or arguments is None:
        return [[]]
    levels = size_levels(sizes[action_type](records, arguments))
    if action_type == 'bvbrc_msa':
        held = any(records.get(row['source_ref'])['operand_refs'][0] == arguments['query_ref']
                   for row in summary['held_alignments'])
        levels = ['further_alignment' if held else 'first_alignment', *levels]
    return [levels]


def outcome_pending(summary, records, position):
    """Whether the outcome of unit ``position`` is pending (``method_loop.episode_type``; ``summary`` after the unit): a
    child commission whose child returned parked (``bvbrc_blast``, ``bvbrc_msa`` or ``bvbrc_metacats``: its job launched and
    not extracted, by ``until`` ``launched`` or wound down before the job ended). Its rise (0: nothing is extracted yet) does
    not measure its action and its seconds cover only the launch, so the forecast controller learns neither from it and
    its ledger row is resolved ``pending``; the commission that continues the job (``until`` ``extracted``) is the
    observation. A tool unit ends its work in the unit and is never pending."""
    row = summary['units'][position]
    return row['kind'] == 'child' and row['parked']


JOB_CHILDREN = ('bvbrc_blast', 'bvbrc_msa', 'bvbrc_metacats')
# The failure codes of a job child that are the service's: it reported the job failed or lost it, or it could not be reached.
SERVICE_FAILURES = ('service_reported_failed', 'service_lost_the_job', 'provider_connection_failed',
                    'provider_request_timeout', 'provider_http_error')


def service_used(summary, records, action_type):
    """The service an action uses (``method_loop.episode_type``): the BV-BRC job service for the three job children,
    none for every other action."""
    return 'bvbrc' if action_type in JOB_CHILDREN else None


def service_result(summary, records, position):
    """What unit ``position`` (``summary`` after it) says of the service (``method_loop.episode_type``): a job child that
    returned its job extracted is a success of ``bvbrc``; one whose last failure is the service's own (``SERVICE_FAILURES``)
    is a failure of it; any other unit says nothing."""
    row = summary['units'][position]
    if row['kind'] != 'child' or row['slot'] not in JOB_CHILDREN:
        return None
    if row['child_state'] == 'extracted':
        return {'service': 'bvbrc', 'failed': False}
    if row['last_failure_code'] in SERVICE_FAILURES:
        return {'service': 'bvbrc', 'failed': True}
    return None


# What ``max_potential`` (and the library's ``test_max_potential``, ``msa_test_max_potential``, ``metacats_test_max_potential`` and
# ``cluster_test_max_potential`` it calls) means for each action type the head offers. The forecast controller learns each
# action's share of its max potential only from ledger rows recorded under the same credit definition and the same name of
# that action's max potential (``yield_estimator.py``). Every offered action has one; an action without one raises
# (``forecast_definition_missing_for_action``). The differential of a test is ONE pair's (the top two of the listed
# candidates it measures).
MAX_POTENTIALS = {'execute_selected_tool': 'a101_max_potential',
                  'pairwise_blast': 'a101_max_potential', 'hmmer_profile_scan': 'a101_max_potential',
                  'bvbrc_blast': 'a101_max_potential', 'bvbrc_msa': 'a101_max_potential_of_pssm_score_bound',
                  'bvbrc_metacats': 'a101_max_potential_of_unconfirmed_positions', 'all_vs_all': 'a101_max_potential'}


def max_potential(summary, records, action_type, arguments, ctx):
    """The most the head's credit can rise if the action ``action_type`` with ``arguments`` is the next unit: the max potential
    proved for the table as found (``found_max_potential``), and, while this episode holds a grouping of its candidates, that
    plus the one differential a grouping can add (``grouping_room``), while it holds a real grouping (``real_groupings``).
    An ``all_vs_all`` is bounded the same way, by the test's bound plus that room, less the dataset's best so far under the
    lowest reading of the credit (``dataset_bests``), never below 0 (``all_vs_all_value``): what a clustering of that search
    can still earn. An action that earns nothing as found because it is a repeat (max potential 0)
    earns nothing under a grouping either: no test is run."""
    found = found_max_potential(summary, records, action_type, arguments, ctx)
    if found is UNBOUNDED or action_type == 'all_vs_all' or not real_groupings(records):
        return found
    return 0.0 if found == 0.0 else found + grouping_room(summary, records, action_type)


def found_max_potential(summary, records, action_type, arguments, ctx):
    """The most the head's credit can rise if the action ``action_type`` with ``arguments`` is the next unit (with
    ``arguments`` ``None``: the most over every arguments the action type can take now).

    The credit is, per target, the sum of the entry scores of the candidates and of the differential of each test, ONE pair's
    (``differential_credit``: the top two of the candidates listed before the test that the test measures). A unit adds at most one graded source, which is one test appended after the earlier ones.
    A candidate's score is the sum of its weighted values over the tests (``differential_credit.SHEET_WEIGHT``: the value of a test
    of a family is the family's weight times its raw value, which is in [0, 1] except an alignment's, below), so that test moves a
    candidate's score by its weighted value. ``differential_credit.test_max_potential`` (for the alignment, ``msa_test_max_potential``) then bounds what the one test can add to
    the target's credit: the one pair, the top two of the candidates on the list that the test measures, earns at most ``w`` (the
    family's weight: the difference of two moves in [0, ``w``]), and only when at least two listed candidates are measured; a
    candidate the test admits earns its entry, its first score, at most ``w``; a test that measures one candidate on the list and
    admits none earns 0. Per action type:

    * ``pairwise_blast``: the one test measures one candidate, the reference sequence (``reference_sequence:<ref>``)
      of the target ``query_ref``. With no pair, a candidate already on the list earns 0; one not on the list can be
      admitted for at most 1.
    * ``bvbrc_blast``: the same, with the hits bounded by the application's ``blast_max_hits`` default
      (``bvbrc_hit_bound``).
    * ``bvbrc_msa``: derived from the current state, as a proved maximum (the proof is in
      ``differential_credit.msa_test_max_potential``). For one commission (the target, the search and the candidates named) the plan
      is deterministic (``alignment_rows``: every distinct sequence of those candidates in the search, each in the group of its
      own hit's function name), so each group's size in the alignment is known. An alignment is one test and its search is its
      dataset (``candidate_measurements.alignment_dataset``), so the alignments of one search earn together the largest test
      credit among them. An exact repeat (the same search and the same set of candidates) is the same alignment, which
      cannot beat the dataset's best: it earns 0 (a held alignment product of it, ``reusable_alignments``, or one
      commissioned and not continued). An alignment of a search that holds one, with another set of candidates, is priced by
      the bound below, never 0: what it can add above the dataset's best is never more. A group's value is at most ``msa_alignment_sheet.score_bound`` (its size, the
      target's length: ``length x log2((n + B bg_min) / ((n + B) bg_min))`` bits) and at least ``score_floor`` (``-length x
      log2((n + B) / B)`` bits), x ``PSSM_SCALE`` x the msa sheet's weight, and the alignment's rise is at most the entries of the
      candidates it can admit plus the largest (bound of one less floor of another) among the listed candidates (one pair:
      ``msa_test_max_potential``). With ``arguments`` ``None`` the max potential is the largest over every commission
      the head's checks would accept now (``msa_best``: every held search, every subset of at least two of its admitted
      candidates; commissions already held or already commissioned are left out; a search of more than 12 admitted
      candidates whose full set is held keeps the full set's bound, as for a non-repeat, because a new candidate set of it
      can still be commissioned: no set is named then, ``best_arguments`` is ``None``), so that the
      max potential of the row shown to the model is the max potential of one named commission, ``best_arguments``.
    * ``all_vs_all``: derived from the current state, as a proved and tight maximum (the proof is in
      ``differential_credit.cluster_test_max_potential``). The cluster test of the commission's committed clustering measures each named
      candidate once, its value ``w`` x the share of its sequences in the target's cluster, in [0, ``w``], with its evidence
      ``r = n / (n + 4)`` for its ``n`` sequences in the planned set (``all_vs_all_sizes``: the plan is deterministic); appended
      last, its own test credit is ``r`` x the entry of each candidate it admits plus ``min(r_a, r_b) |v_a - v_b|`` for the ONE pair
      of the top two listed candidates (fixed by their scores), so it is at most ``w`` (the sum of ``r`` over the unlisted
      candidates plus ``min(r_a, r_b)`` of the top two). Its dataset is the commission's search: all the clusterings of one dataset earn one test's credit together, the largest (the
      owner: "You only can earn one credit for one dataset - you can improve a clustering to earn more, but you cannot
      replicate"), so the max potential is that bound minus the dataset's best test credit so far, floored at 0
      (``dataset_test_max_potential``; ``dataset_bests``). With a real grouping held (``real_groupings``) the bound is raised by
      ``grouping_room`` (one differential under the grouping, at most ``w``; not tight) and the best is ``dataset_bests``' (the
      lowest over the readings the credit takes the highest of of the dataset's best under the reading plus what the
      reading is below the credit): the credit rises by at most ``max(0, T_g - best_g)`` under the reading ``g``, ``T_g <=
      bound + room``. A commission identical to one already commissioned or already graded (the
      search and the candidates, at any sequences per candidate) earns 0. With ``arguments`` ``None``: the largest over every
      commission the head's check would accept now (``all_vs_all_best``), and ``best_arguments`` names that commission.
    * ``bvbrc_metacats``: derived from the current state, as a proved maximum (proof in
      ``differential_credit.metacats_test_max_potential``). The owner: "It's wrong that it has no credit. i told you it gains credit by
      confirming conserved sites in comparison to a gene family." A report of the named alignment measures the alignment's group
      candidates; a candidate's value is ``EXPECTED_DISTINGUISHING_SITES`` x ``SITE_WEIGHT`` x (the target positions that the stretches of the sites the report
      confirms (matched conserved sites of that alignment) cover and that no earlier held report covered) / ``REGION_RESIDUES``, so
      at most that weight x (the positions its matched stretches there cover that no held report covered:
      ``candidate_measurements.unconfirmed_positions``) x the msa sheet's weight, and the rise is at most the entries of the candidates it can admit plus the largest of those bounds among the listed candidates
      (one pair). An alignment whose report is held (the reuse check; or commissioned and not
      continued) earns 0. With ``arguments`` ``None``: the largest over the alignments a commission may name now
      (``metacats_best``), and ``best_arguments`` names that commission.
    * ``hmmer_profile_scan``: the scan of the target ``query_ref`` against the profile database ``database`` reports
      each family at most once, so it measures at most as many families as the database holds profiles (``model_count``
      of the manifest the setting ``profile_databases`` names; the family's own reporting threshold only lowers the
      number): at most that many candidates (``profile_family:<accession>``), any on the list or new.
    * ``execute_selected_tool``: ``UNBOUNDED``: a selected registry tool can import a search report of any size and its
      arguments fix no bound on the candidates it measures.

    A repeat of a step whose result is held earns nothing, so its max potential is 0: a pairwise
    comparison already held (``held_comparisons``), a profile scan of the same query and database already held
    (``held_profile_scans``), a search of the same query, program and database already graded (a graded search of
    ``bvbrc_searches``; with no arguments the max potential stands while a database holds no graded search of the query; an
    outstanding one can still be continued and keeps its max potential: the continuation, ``until``
    ``extracted``, extracts what the launch started, so its max potential is the search's, and ``best_arguments`` names it)."""
    if action_type == 'bvbrc_metacats':
        if arguments is None:
            return metacats_best(summary, records)[0]
        return metacats_value(summary, records, arguments['alignment_ref'])
    scope = summary['scope']
    standing = candidate_standing(records, scope, held_sources(records))
    sequences = [ref for ref in summary['targets'] if ref in summary['held_sequences']]
    queries = sequences if arguments is None else [arguments['query_ref']]
    scanned = {(row['query_ref'], row['database']) for row in summary['held_profile_scans']}

    def searched(view, query):
        """Whether a search of ``query`` with the arguments' program and database is graded; with no arguments, whether
        every database holds a graded search of it (``unsearched_databases``)."""
        if arguments is None:
            return not unsearched_databases(summary, query)
        return any(row['query_ref'] == query and row['graded']
                   and (row.get('program'), row.get('database')) == (arguments.get('program'), arguments.get('database'))
                   for row in summary[view])

    def products(target):
        return [candidate for candidate in standing.get(target, {}) if candidate.startswith('product:')]
    if action_type == 'pairwise_blast':
        compared = {(row['query_ref'], row['reference_ref']) for row in summary['held_comparisons']
                    if arguments is None or row['program'] == arguments['program']}
        references = list(summary['held_sequences']) if arguments is None else [arguments['reference_ref']]
        return max((test_max_potential(standing.get(query, {}), ['reference_sequence:' + reference], 'pairwise')
                    for query in queries for reference in references if (query, reference) not in compared),
                   default=0.0)
    if action_type == 'bvbrc_blast':
        limit = bvbrc_hit_bound()
        return max((test_max_potential(standing.get(query, {}), products(query), 'database_search',
                                       unseen=limit, limit=limit)
                    for query in queries if not searched('bvbrc_searches', query)), default=0.0)
    if action_type == 'all_vs_all':
        if arguments is None:
            return all_vs_all_best(summary, records)[0]
        if (arguments['search_ref'], sorted(arguments['candidates'])) in all_vs_all_commission_keys(summary):
            return 0.0
        return all_vs_all_value(standing, dataset_bests(records, scope, held_sources(records)), arguments['query_ref'],
                                arguments['search_ref'], all_vs_all_sizes(records, arguments['query_ref'], arguments['search_ref'],
                                                                          arguments['candidates'], arguments['per_candidate']),
                                all_vs_all_room(summary, records))
    if action_type == 'bvbrc_msa':
        if arguments is None:
            return msa_best(summary, records)[0]
        if any(arguments['search_ref'] in row['used'] and row['settings']['candidates'] == sorted(arguments['candidates'])
               for row in summary['reusable_alignments']):
            return 0.0
        return msa_value(msa_state(summary, records), records, arguments['query_ref'], arguments['search_ref'],
                         arguments['candidates'])
    if action_type == 'hmmer_profile_scan':
        databases = (ctx.settings['profile_databases'] if arguments is None
                     else {arguments['database']: ctx.settings['profile_databases'][arguments['database']]})
        sizes = [json.loads(Path(path).read_text())['model_count'] for path in databases.values()]
        families = lambda target: [candidate for candidate in standing.get(target, {})
                                   if candidate.startswith('profile_family:')]
        return max((test_max_potential(standing.get(query, {}), families(query), 'profile_scan',
                                       unseen=size, limit=size)
                    for query in queries for name, size in zip(databases, sizes) if (query, name) not in scanned),
                   default=0.0)
    if action_type == 'execute_selected_tool':
        return UNBOUNDED
    raise ValueError('a101_max_potential_not_derived_for_action_type:' + action_type)
