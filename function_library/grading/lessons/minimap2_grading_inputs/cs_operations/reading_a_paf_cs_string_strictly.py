LESSON = {'topic': 'Reading the cs difference string of a minimap2 PAF row into operations with their bases',
 'use_when': 'an aligner reports which bases differ along an alignment in a compact string, and a grader '
             'needs the identical runs, substitutions, insertions, deletions and skipped reference stretches '
             'as separate counted operations',
 'files': ('task.py',),
 'says': "cs_operations(cs) returns [{'operation', 'length', 'value'}, ...] in order, for a cs string made "
         "only of: ':n' (a run of n identical bases, short form), '=bases' (identical bases written out, "
         "long form), '*xy' (one substitution, reference base x then query base y), '+bases' (inserted in "
         "the query), '-bases' (deleted from the query) and '~xxNyy' (a skipped reference stretch of N bases "
         "between two flanking base pairs). Bases may only be A, C, G, T or N in either case. 'value' is the "
         'text after the sign. Anything else (an empty string, another letter, a zero run, a skipped stretch '
         "shorter than 2, text left over) raises ValueError 'invalid_native_paf_cs'. In this file the cs "
         'operations give the placement its own path (checked against the reported intervals and against the '
         'cg path), the counts cs_equal_positions and cs_substituted_positions, and, with operand sequences '
         'supplied, the check that those sequences agree with the bases the cs writes out. The module '
         'docstring says what they cannot show: cs compares bases normalized to ACGTN, and "Neither a '
         'normalized N match nor CIGAR M establishes original-symbol equality". A \':\' run writes out no '
         'bases, so when the row has no nn tag the placement leaves the number of ambiguous columns unknown '
         "rather than taking it as zero. A substitution of a base by itself ('*aa') is read here and refused "
         "later, when the placement is counted ('native_paf_cs_substitution_has_equal_symbols'). "
         'records/read_mapping_values wraps it, giving (operation, length, value) triples. It holds no fixed '
         "number beyond the format's own: a substitution is one base, and a skipped stretch carries two "
         'flanking pairs.',
 'shows': 'from function_library.grading.minimap2_grading_inputs import cs_operations\n'
          '\n'
          'ops = cs_operations(":5+a:2*ga:1")\n'
          'assert [(op["operation"], op["length"]) for op in ops] == [(":", 5), ("+", 1), (":", 2), ("*", '
          '1), (":", 1)]\n'
          'assert ops[3]["value"] == "ga"\n'
          'assert cs_operations("=ACGT~gt120ag")[1] == {"operation": "~", "length": 120, "value": '
          '"gt120ag"}\n'
          'for bad in ("", ":0", ":5*a", "~gt1ag"):\n'
          '    try:\n'
          '        cs_operations(bad)\n'
          '        raise AssertionError("accepted " + bad)\n'
          '    except ValueError as error:\n'
          '        assert str(error) == "invalid_native_paf_cs"\n',
 'runs': 'python',
 'leads_to': (('grading/lessons/minimap2_grading_inputs/parse_minimap2_paf_row/reading_one_mapped_placement_row.py',
               "where the cs path is checked against the intervals, the CIGAR path and the row's counts"),
              ('grading/lessons/minimap2_grading_inputs/build_minimap2_placement_sheet/joining_operand_lengths_and_sequences_without_letting_them_change_the_placement.py',
               'where the bases cs writes out check supplied sequences, and why only the joined sequences '
               'can establish original-base identity'))}
