"""The grading of a multiple sequence alignment of the target with reference sequences (``msa_alignment_sheet``).

The aligned FASTA is read by the existing ``phylogeny_formats.parse_aligned_fasta`` (first whitespace token is the row's
name). Each row, with its gaps removed, must be the sequence that was given for it (``alignment_row_differs_from_input``
otherwise), the alignment must be rectangular and hold every given sequence once. Per reference sequence: the alignment
columns where both it and the target have a residue (``paired_columns``), how many of those are identical
(``identical_columns``; case-insensitive) and its value: ``identical_columns`` divided by the target's length (0 to 1).
The alignment's own facts: ``sequences``, ``columns`` and the target's row.

The PSSM GRADING (``pssm``, the owner, 2026-11-28: "PSSM it is then"; the section the head's alignment test reads) scores the
target against each function group of the alignment (the reference sequences of each product candidate; the target is in no
group). Per group ``c``, over ``c``'s aligned rows:

1. Position-based sequence weights (Henikoff & Henikoff 1994, J Mol Biol 243:574): per column, with ``k`` the number of distinct
   residues among ``c``'s non-gap residues and ``n_a`` the members carrying residue ``a``, a member carrying ``a`` gets
   ``1 / (k n_a)``; a member's weight is its sum over the columns, the weights normalized to sum to 1 (``henikoff_weights``).
2. The scored columns are those where BOTH the target and the group have a residue (the group's own aligned region); a column
   where the group has no residue does not count. ``N_eff = exp(mean over the scored columns of the weighted column entropy in
   nats)``, the effective number of residue types of the group's columns (HH-suite's Neff of a profile: Remmert et al. 2012,
   Nature Methods 9:173).
3. Per scored column, with ``q`` the target's residue and ``f`` the weighted residue frequencies of ``c`` (gaps skipped):
   ``p_q = (N_eff f_q + B bg_q) / (N_eff + B)``, ``B = PSEUDOCOUNT_WEIGHT`` (the textbook background pseudocounts, Henikoff &
   Henikoff 1996; Altschul et al. 1997 for the form), ``bg`` the BLOSUM62 background frequencies (Robinson & Robinson 1991,
   PNAS 88:8880), the column's score ``log2(p_q / bg_q)`` bits; the group's score ``S_c`` (``score_bits``) is the sum.
``S_c`` can be negative (a group the target fits worse than the background); it is measured as it is. ``score_bound`` and
``score_floor`` are the most and the least ``S_c`` can be for a group of a given size and a target of a given length (the
alignment's max potential).

The CONSERVED-SITE GRADING (``conserved_sites``, the owner's rule of 2026-11-21, from the alignment already read, no new job)
is the section the MetaCATS report's confirmed-site test reads (the alignment's own test does not). The groups are the
alignment's candidate groups. A group conserves its most frequent residue at an alignment column when the
column's information content, counting the group's n non-gap residues, ``log2(20) - H - e(n)`` (H the Shannon entropy in bits of
the residues present, ``e(n) = (20 - 1) / (2 ln 2 n)`` the small-sample correction, Schneider 1986), is at least
``MINIMUM_INFORMATION_BITS``: that residue is a conserved site of the group. A distinguishing site is a conserved site of a group whose residue differs from the residue another group
conserves at the same column; each pair of groups at a column is recorded once (``pairs``) and each group's site once
(``sites``, with the groups it differs from). Every column maps to the target's residue position through the target's row; a
column where the target has a gap maps to no position and is recorded as ``target_gap`` (it is neither matched nor
mismatched). A site is identified by (target position, the group's conserved residue, the group's candidate), never by column
or job. A site is ``matched`` where the target carries the group's residue. ``matched_stretches`` gives, per candidate, its
STRETCHES on the target: a run of its matched sites on target positions in which consecutive sites are at most
``STRETCH_GAP`` positions apart, spanning its first to its last site position (inclusive).
Nothing here reads a file or a service."""
import hashlib
from math import exp, log, log2

from function_library.readers.phylogeny_formats import parse_aligned_fasta

SCHEMA = 'msa_alignment_sheet'
# The owner (2026-11-28): "a constant multiplier that we can tune for the annotation score". The alignment test's value of a
# group is PSSM_SCALE x its score in bits. Derived so that the typical strong result is worth 1 (``differential_credit.
# TYPICAL_STRONG_VALUE['msa']``): the first alignment of run 15 (runs/root_dna_20261127_j/workspace; target of 2260 residues, 35
# function groups, 101 sequences): the leading group ``polyprotein`` (20 sequences, N_eff 4.861) scores 719.78 bits (B = 80,
# over the columns where the target and the group both have a residue).
PSSM_SCALE = 1 / 719.78
# B of the pseudocounts ``p = (N_eff f + B bg) / (N_eff + B)``. 80: the lowest weight at which run 15's subsets of its 20-sequence
# groups score no higher than the full group (the owner, 2026-11-28: "remove the award for smaller groups"). Derived on that one
# target (a 2260-residue polyprotein of near-identical groups); re-derive as runs of other targets accumulate.
PSEUDOCOUNT_WEIGHT = 80
# BLOSUM62 background frequencies of the residues (Robinson & Robinson 1991, PNAS 88:8880; the values NCBI BLAST uses).
BACKGROUND = {'A': 0.07805, 'R': 0.05129, 'N': 0.04487, 'D': 0.05364, 'C': 0.01925, 'Q': 0.04264, 'E': 0.06295,
              'G': 0.07377, 'H': 0.02199, 'I': 0.05142, 'L': 0.09019, 'K': 0.05744, 'M': 0.02243, 'F': 0.03856,
              'P': 0.05203, 'S': 0.07120, 'T': 0.05841, 'W': 0.01330, 'Y': 0.03216, 'V': 0.06441}
# a group conserves its most frequent residue at a column when the column's corrected information content is at least this many bits
MINIMUM_INFORMATION_BITS = 2.5
ALPHABET_SIZE = 20
# consecutive matched sites at most this many target positions apart are one stretch
STRETCH_GAP = 5


def information_bits(counts):
    """The corrected information content in bits of a column whose residues have the counts ``counts``
    (``{residue: count}``, gaps not counted): ``log2(20) - H - e(n)``."""
    total = sum(counts.values())
    entropy = -sum(count / total * log2(count / total) for count in counts.values())
    return log2(ALPHABET_SIZE) - entropy - (ALPHABET_SIZE - 1) / (2 * log(2) * total)


def henikoff_weights(rows):
    """The position-based sequence weights of the aligned ``rows`` (upper case, gaps ``-``), normalized to sum to 1 (the module
    text, step 1)."""
    weights = [0.0] * len(rows)
    for column in zip(*rows):
        counts = {}
        for residue in column:
            if residue != '-':
                counts[residue] = counts.get(residue, 0) + 1
        for member, residue in enumerate(column):
            if residue != '-':
                weights[member] += 1 / (len(counts) * counts[residue])
    total = sum(weights)
    return [weight / total for weight in weights]


def group_pssm(rows, target):
    """``(N_eff, S_c)`` of one group: ``rows`` its aligned sequences (upper case), ``target`` the aligned target (the module
    text, steps 2 and 3)."""
    weights = henikoff_weights(rows)
    frequencies = []
    for column in zip(*rows):
        held = {}
        for weight, residue in zip(weights, column):
            if residue != '-':
                held[residue] = held.get(residue, 0.0) + weight
        total = sum(held.values())
        frequencies.append({residue: weight / total for residue, weight in held.items()})
    columns = [(frequency, residue) for frequency, residue in zip(frequencies, target) if residue != '-' and frequency]
    effective = exp(sum(-sum(f * log(f) for f in frequency.values()) for frequency, _ in columns) / len(columns))
    return effective, sum(log2((effective * frequency.get(residue, 0.0) + PSEUDOCOUNT_WEIGHT * BACKGROUND[residue])
                               / ((effective + PSEUDOCOUNT_WEIGHT) * BACKGROUND[residue]))
                          for frequency, residue in columns)


def score_bound(size, length):
    """The most ``S_c`` can be for a group of ``size`` sequences and a target of ``length`` residues. ``N_eff`` is at most the
    group's size (``exp`` of a mean of column entropies, each at most ``ln`` of the distinct residues of the column, at most
    the size); a column's ``p_q / bg_q = (N_eff f_q + B bg_q) / ((N_eff + B) bg_q)`` rises with ``f_q`` and, for ``f_q`` above
    ``bg_q``, with ``N_eff``, and for ``f_q`` at or below ``bg_q`` it is at most that of ``f_q = bg_q``, which is 1; so it is at most
    its value at ``f_q = 1`` and ``N_eff = size``, largest for the rarest residue. The scored columns are at most the target's
    ``length`` (the bound does not use the group's own columns), and a column's score is positive at that value, so ``S_c`` is at
    most ``length`` of that, in bits."""
    rarest = min(BACKGROUND.values())
    return length * log2((size + PSEUDOCOUNT_WEIGHT * rarest) / ((size + PSEUDOCOUNT_WEIGHT) * rarest))


def score_floor(size, length):
    """The least ``S_c`` can be for a group of ``size`` sequences and a target of ``length`` residues: a column's ``p_q / bg_q``
    is least at ``f_q = 0``, where it is ``B / (N_eff + B)``, and that falls as ``N_eff`` rises, to ``B / (size + B)`` at
    ``N_eff = size``; the scored columns are at most ``length``, each at most 0 at that value, so ``S_c`` is at least
    ``-length x log2((size + B) / B)`` bits."""
    return -length * log2((size + PSEUDOCOUNT_WEIGHT) / PSEUDOCOUNT_WEIGHT)


def conserved_sites(rows, groups, target_name):
    """The conserved-site grading of an alignment: ``rows`` is ``{row name: aligned sequence}``, ``groups`` is
    ``{candidate: [row names of its reference sequences]}``. Returns the section described at the top of this module:
    ``minimum_information_bits``, ``groups`` (each candidate with its ``size`` and ``conserved_count``), ``sites`` (each distinguishing site of a group: ``column``
    (1-based), ``target_position`` (1-based, ``None`` at a target gap), ``target_gap``, ``target_residue``, ``candidate``,
    ``residue``, ``differs_from`` (the other candidates conserving another residue there), ``matched``), ``pairs`` (each
    pair of groups that conserve different residues at a column, once)."""
    target = rows[target_name]
    positions, position = [], 0
    for residue in target:
        if residue != '-':
            position += 1
        positions.append(None if residue == '-' else position)
    conserved = {}
    for candidate, names in groups.items():
        for column in range(len(target)):
            counts = {}
            for name in names:
                residue = rows[name][column].upper()
                if residue != '-':
                    counts[residue] = counts.get(residue, 0) + 1
            if counts and information_bits(counts) >= MINIMUM_INFORMATION_BITS:
                conserved[candidate, column] = max(counts, key=counts.get)
    sites, pairs = [], []
    for (candidate, column), residue in conserved.items():
        others = [other for other in groups if other != candidate and (other, column) in conserved
                  and conserved[other, column] != residue]
        if others:
            carried = target[column].upper()
            sites.append({'column': column + 1, 'target_position': positions[column], 'target_gap': carried == '-',
                          'target_residue': None if carried == '-' else carried, 'candidate': candidate,
                          'residue': residue, 'differs_from': others, 'matched': None if carried == '-' else carried == residue})
    order = list(groups)
    for column in range(len(target)):
        for first in order:
            for second in order[order.index(first) + 1:]:
                if (first, column) in conserved and (second, column) in conserved and conserved[first, column] != conserved[second, column]:
                    pairs.append({'column': column + 1, 'target_position': positions[column],
                                  'first': {'candidate': first, 'residue': conserved[first, column]},
                                  'second': {'candidate': second, 'residue': conserved[second, column]}})
    sites.sort(key=lambda site: (site['column'], order.index(site['candidate'])))
    return {'minimum_information_bits': MINIMUM_INFORMATION_BITS,
            'groups': [{'candidate': candidate, 'size': len(names),
                        'conserved_count': sum(1 for key in conserved if key[0] == candidate)}
                       for candidate, names in groups.items()],
            'sites': sites, 'pairs': pairs}


def matched_stretches(sites, columns=None):
    """Per candidate, the stretches of the target of the matched sites of ``sites`` (the section's ``sites``; a site with a
    target position), on one of ``columns`` when given: ``{candidate: [{'first_position', 'last_position', 'sites'}]}``. A
    stretch is a run of the candidate's matched sites on target positions in which consecutive sites are at most
    ``STRETCH_GAP`` positions apart; it spans its first to its last site position, inclusive."""
    found = {}
    for site in sorted((site for site in sites if site['matched'] and site['target_position'] is not None
                        and (columns is None or site['column'] in columns)), key=lambda site: site['target_position']):
        stretches, position = found.setdefault(site['candidate'], []), site['target_position']
        if stretches and position - stretches[-1]['last_position'] <= STRETCH_GAP:
            stretches[-1]['last_position'] = position
            stretches[-1]['sites'] += 1
        else:
            stretches.append({'first_position': position, 'last_position': position, 'sites': 1})
    return found


def grade_alignment(aligned, *, given, target_name, aligner, alphabet, source_ref, search_ref):
    """The sheet of the aligned FASTA ``aligned`` (bytes); ``search_ref`` is the graded search the alignment's sequences are
    drawn from (its dataset, ``commission``). ``given`` is the plan's rows: the target's own
    ``{'name': target_name, 'sequence'}`` and the references ``{'name', 'candidate', 'accession', 'md5'}`` (a reference
    row, gaps removed, must have the MD5 of its hit's protein sequence, BV-BRC's ``aa_sequence_md5``) or with a
    ``sequence`` the row must equal."""
    parsed = parse_aligned_fasta(aligned, artifact={'raw_artifact_ref': source_ref, 'source_ref': source_ref,
                                                    'sha256': hashlib.sha256(aligned).hexdigest()},
                                 id_rule='first_whitespace_token')
    if parsed['status'] != 'ok':
        raise ValueError('alignment_unreadable:' + ','.join(item['code'] for item in parsed['diagnostics']))
    rows = {row['member_label']: row['sequence'] for row in parsed['value']['rows']}
    if len(rows) != len(parsed['value']['rows']) or set(rows) != {item['name'] for item in given}:
        raise ValueError('alignment_rows_differ_from_the_sequences_given')
    columns = parsed['value']['observed_column_count']
    for item in given:
        ungapped = rows[item['name']].replace('-', '').upper()
        if 'sequence' in item:
            if ungapped != item['sequence'].upper():
                raise ValueError('alignment_row_differs_from_input:' + item['name'])
        elif hashlib.md5(ungapped.encode('ascii')).hexdigest() != item['md5']:
            raise ValueError('alignment_row_differs_from_the_hit_md5:' + item['name'])
        item.setdefault('length', len(ungapped))
    target = rows[target_name]
    length = len(target.replace('-', ''))
    references = []
    for item in given:
        if item['name'] == target_name:
            continue
        row = rows[item['name']]
        paired = [(a, b) for a, b in zip(target, row) if a != '-' and b != '-']
        identical = sum(1 for a, b in paired if a.upper() == b.upper())
        references.append({'name': item['name'], 'candidate': item['candidate'], 'accession': item['accession'],
                           'aa_sequence_md5': item['md5'], 'length': item['length'],
                           'paired_columns': len(paired), 'identical_columns': identical, 'value': identical / length})
    groups = {}
    for item in given:
        if item['name'] != target_name:
            groups.setdefault(item['candidate'], []).append(item['name'])
    pssm = []
    for candidate, names in groups.items():
        effective, score = group_pssm([rows[name].upper() for name in names], target.upper())
        pssm.append({'candidate': candidate, 'size': len(names), 'effective_number': effective, 'score_bits': score})
    return {'sheet': {'schema': SCHEMA, 'aligner': aligner, 'alphabet': alphabet, 'commission': {'search_ref': search_ref},
                      'alignment': {'sequences': len(rows), 'columns': columns, 'target_row': [item['name'] for item in
                                    given].index(target_name), 'target_name': target_name, 'target_length': length},
                      'references': references, 'pssm': pssm,
                      'conserved_sites': conserved_sites(rows, groups, target_name)}}


__all__ = ['BACKGROUND', 'MINIMUM_INFORMATION_BITS', 'PSEUDOCOUNT_WEIGHT', 'PSSM_SCALE', 'SCHEMA', 'STRETCH_GAP',
           'conserved_sites', 'grade_alignment', 'group_pssm', 'henikoff_weights', 'information_bits', 'matched_stretches',
           'score_bound', 'score_floor']
