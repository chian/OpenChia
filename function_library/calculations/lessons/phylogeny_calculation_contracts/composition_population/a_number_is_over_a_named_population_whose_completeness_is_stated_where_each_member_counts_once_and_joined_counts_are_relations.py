LESSON = {'topic': 'A number is over a named population that says what it holds and whether that is the whole: rows '
          'and columns of one alignment, or members of one kind; each member counts once however many '
          'records name it, and the counts of a join are relations and distinct things, never independent '
          'evidence',
 'use_when': 'saying over which rows, positions, sequences, features or genomes a count or a proportion was '
             'taken, where the things counted may be reported by several records or reached through a join, '
             'so that evidence repeated in several records cannot give one member several votes and a reader '
             'can tell a whole from a part',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. Every count and fraction is a number of a population (a quantity names it in '
         'population_ref), and the population is named and checked on its own: what it holds, that it fits '
         'what it is a part of, and how complete it is, as said by whoever supplied it. A member is '
         'identified by what it is, not by the record that reported it, so it counts once; where two '
         'collections are joined, the count of links and the count of distinct things are kept as two '
         'numbers.\n'
         '\n'
         "A population of an alignment (alignment_population). Exactly an id, the alignment's id, row "
         'indices, zero-based column indices, a completeness word (complete, partial, truncated, unknown) '
         "and its evidence. The alignment id must equal the alignment's own, so a population cannot be "
         'applied to another alignment. No index repeats, every row lies inside the alignment, and every '
         'column lies inside the column count, taken from the first that is known: the count observed in the '
         'output, the count declared, the longest row. The completeness is carried as given and never worked '
         'out from the indices: the function that binds a request to the retained output says it binds scope '
         "to identity and does not infer completeness, and that 'all output' means the retained output "
         'matrix, not every original input member. The order of the columns is kept: a result must list its '
         'sites in this order. Nothing is clipped to fit.\n'
         '\n'
         'A population of members (composition_population, taxon_population, both through one check). '
         'Exactly an id, a unit, the member subjects, an assignment completeness, a membership completeness '
         'and evidence; both completeness words are only checked against the four words, never worked out. '
         'Each subject is a kind (input_member, feature, genome), an id and the source record that reported '
         'it (subject checks one and returns the three; member checks a different identity, a pair of an '
         'input binding id and a member id, which no code of the library calls). The unit names the kind '
         'every subject must be: sequence_member means input members, feature means features. The same '
         'subject may not appear twice, and the kind and id together must be unique across the list: as the '
         'comment in the code says, two source records may record the same member, but may not create two '
         'population members and two votes for it. Adjusted in taxon_population: the unit genome is also '
         'allowed, so genomes can be the members of a taxonomic count; composition_population refuses it. A '
         "wrong unit, and a subject of another kind than its unit, are refused under each function's own "
         'code (taxon_... or composition_...).\n'
         '\n'
         'The counts of a join (bvbrc_data_calculators.calculate_feature_sequence_counts). The module says '
         'it counts selected occurrences and relations, never independent evidence. Two features that share '
         'one sequence are two relations and one distinct sequence; distinct sequences are counted by kind '
         'and exact native MD5, only over edges that joined; retained feature rows are counted once across '
         'the amino-acid and nucleotide edges; native sequence rows count every row of the supplied sequence '
         'pages, used or not; missing keys, missing records and conflicts (incompatible sequence kinds '
         "included) are counted from the edges' own statuses, and other states stay on the saved edges, not "
         'moved into any count. Before counting it checks the join against the pages it came from and raises '
         'with a code when they disagree: page counts, the two allowed collections, an edge repeated or '
         'outside the selection, the same occurrence twice, a row location outside its page, a length flag '
         'that does not follow from the two lengths, a selected feature and kind with no edge. Use the '
         'distinct counts where several occurrences of one sequence are one finding, and the relation count '
         'where each link is what matters.\n'
         '\n'
         'The same rule in the calculators: the alignment-site ratios divide by the distinct requested '
         'positions, so a position asked for twice moves no ratio.\n'
         '\n'
         'When to build it so: a count or proportion is taken over things that several records report, or '
         'over part of an output that may itself be cut short, and a reader must know which things a number '
         'stands for and whether that set was the whole of what was asked. Counting records would give a '
         'member more weight the more often it was recorded.\n'
         '\n'
         'Fixed numbers: none. The four completeness words, the three kinds and the units, the two '
         'collections and the two sequence kinds are vocabularies.',
 'with': ('taxon_population', 'alignment_population', 'subject', 'member'),
 'shows': 'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          "alignment = {'alignment_id': 'a1', 'observed_column_count': 3, 'declared_column_count': None,\n"
          "    'rows': [{'sequence': 'ACD'}, {'sequence': 'ACE'}]}\n"
          "part = {'population_id': 'p1', 'alignment_id': 'a1', 'row_indices': [0, 1], 'columns_0based': [2, "
          '0],\n'
          "    'completeness': 'partial', 'evidence': []}\n"
          'c.alignment_population(part, alignment)\n'
          "def members(subjects, unit='sequence_member'):\n"
          "    return {'population_id': 'p', 'unit': unit, 'member_subjects': subjects, "
          "'assignment_completeness': 'complete',\n"
          "        'membership_completeness': 'complete', 'evidence': []}\n"
          "one = {'kind': 'input_member', 'id': 'm1', 'source_record_id': 'r1'}\n"
          "again = {'kind': 'input_member', 'id': 'm1', 'source_record_id': 'r2'}\n"
          "genome = {'kind': 'genome', 'id': 'g1', 'source_record_id': 'r1'}\n"
          "assert c.composition_population(members([one])) == [('input_member', 'm1', 'r1')]\n"
          "assert c.taxon_population(members([genome], unit='genome')) == [('genome', 'g1', 'r1')]\n"
          'for check, value, code in ((c.composition_population, members([one, again]), '
          "'phylogeny_duplicate_member_identity'),\n"
          "        (c.composition_population, members([genome], unit='genome'), "
          "'phylogeny_composition_unit_invalid'),\n"
          '        (lambda p: c.alignment_population(p, alignment), dict(part, columns_0based=[3]),\n'
          "         'phylogeny_population_column_outside_alignment')):\n"
          '    try:\n'
          '        check(value)\n'
          "        raise AssertionError('must be refused')\n"
          '    except ValueError as error:\n'
          '        assert str(error) == code',
 'runs': 'python',
 'seen_in': (('calculations/phylogeny_calculation_contracts.py',
              'alignment_population; _member_population with the comment on two votes, called by '
              'composition_population and taxon_population (which alone allows genome); subject and member; '
              'COMPLETENESS'),
             ('forms/protein_conservation_result_contracts.py',
              'bind_conservation_population builds the population from a request and runs '
              'alignment_population on it; its docstring: binds scope to identity, does not infer '
              'completeness'),
             ('calculations/bvbrc_data_calculators.py',
              'calculate_feature_sequence_counts: the re-check of the join against its pages, then '
              'relations, distinct sequences by MD5 and distinct feature rows'),
             ('readers/bvbrc_data_feature_sequences.py',
              'extract_feature_sequence_join makes the edges, one for each occurrence and kind, that are '
              'counted'),
             ('forms/bvbrc_data_schema.py',
              'FeatureSequenceSheet and FeatureSequenceComponents: the join read and the counts returned'),
             ('readers/alignment_site_inputs.py',
              '_observed_counts counts each distinct requested position once')),
 'leads_to': (('forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py',
               'how a part says in its own record how it stands to the whole (what it covers, how much was '
               "left out, what could not be known), and where code rechecks a word such as 'complete' from "
               'facts in the same record, which this population only carries as given'),
              ('readers/lessons/bvbrc_data_feature_sequences/extract_feature_sequence_join/joining_fetched_collections_by_a_key_without_fetching_and_naming_what_to_fetch.py',
               'how the join these counts are made from is built, one link for each occurrence, with what to '
               'fetch to settle each gap'),
              ('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'the number that names this population, and is empty with a state when it cannot be made'),
              ('calculations/lessons/phylogeny_calculation_contracts/validate_literal_site_conservation_components/a_result_is_checked_against_its_one_convention_and_its_input_without_recounting_and_a_gap_is_named_from_a_closed_list.py',
               "the result that must list one site for each of the population's columns, in its order, "
               'checked against the population it names without recounting'))}
