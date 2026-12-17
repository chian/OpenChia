LESSON = {'topic': "Checking that an alignment is the one a profile was built from by recomputing the program's own "
          'checksum over the actual symbols, and counting the rows a program carried over from that '
          "alignment as carried over, apart from the new rows, only after the checksum and the rows' own "
          'symbols agree',
 'use_when': 'a program adds new items to an existing alignment (or a profile built from an earlier '
             'alignment is used with it again) and returns old and new together, so that what the run added '
             'must be told from what it was handed, and a statement that the two belong together is not '
             'enough',
 'files': ('task.py',),
 'with': ('build_hmmalign_sheet',),
 'says': 'Point. A claim that two things belong together is checked by recomputing the number the program '
         'itself stores for that purpose, over the actual symbols, never by accepting the claim. The '
         "module's docstring: claiming compatibility without the seed's actual symbols cannot establish it. "
         'Rows the output holds from the earlier alignment are then counted as carried over only where that '
         'check and their own symbols agree, so they are never counted as new support.\n'
         '\n'
         'The checksum. stockholm_digital_checksum(rows, alphabet=) returns the unsigned 32-bit number HMMER '
         "stores as a profile's CKSUM, computed from the aligned rows as given, in order. Names and "
         "annotations take no part; row order does; each symbol is hashed by its position in the alphabet's "
         "list, after being put in the program's form (upper case, '.' and '_' read as '-', and for DNA and "
         "RNA X as N, I as A, U or T as the alphabet's own). A symbol outside the alphabet, rows of unequal "
         'length or arguments of the wrong kind raise ValueError, each with its own code: a checksum of rows '
         "it cannot read is never made. It is the program's compatibility check, not an identity of a file: "
         'two different alignments may agree, and the same alignment with other names agrees. Custody of a '
         'file (which bytes were stored) is kept apart, by its own digest (the docstring: keep custody '
         'separate).\n'
         '\n'
         "Where it decides. build_hmmalign_sheet takes the earlier alignment ('mapali': its actual text, an "
         'optional reference and an optional checksum) and reads it with the same reader. Its status is '
         "'compatible' only when it is one complete alignment whose rows are readable, unambiguous and well "
         "formed, the profile's map (the 1-based seed column of every model position) is a strictly "
         "increasing list inside the seed's columns as long as the profile, and the recomputed checksum "
         "equals the profile's stored one (and the one supplied with the seed, if any); 'incompatible' when "
         "a recomputed checksum differs; 'unavailable' when something is missing or unreadable; "
         "'not_selected' without a seed. The program writes the seed's rows first, in their order (the "
         "code's comment), so output row i is taken as seed row i when the names agree and its origin is "
         "'inherited'; when they do not, the origin is 'unknown' with "
         "hmmalign_mapali_output_prefix_mismatch. Rows after the seed's are 'newly_aligned' when the seed is "
         "compatible or the caller declares them new, and otherwise 'unknown'; with no seed at all, every "
         "row not declared inherited or unknown is 'newly_aligned'. An inherited row's join is 'verified' "
         "only when the seed is compatible, the output's mask and geometry are readable, its symbols at the "
         "model columns are the seed row's symbols at the profile's mapped columns (case and gap characters "
         "normalized), and its residues equal the seed row's (trim false) or lie inside them; otherwise it "
         "is 'unverified' with an issue, still called inherited, and the sheet says it was not shown. A "
         'verified row with no entry from the caller takes its sequence from the seed itself. A caller who '
         "declares a row 'new' where its place says inherited gets hmmalign_sequence_origin_conflict, and "
         'that entry is not joined to the row, so a record sharing only its name cannot lend its sequence, '
         "taxon or function to a carried-over row (the code's comment).\n"
         '\n'
         "Why the care: every column's occupancy is counted apart for new, carried-over and unknown rows, "
         'and the grader says carried-over rows are not new support; the record step uses a carried-over row '
         'as an operand only when its join is verified. Elsewhere in the library the alignment-preparation '
         'calculations compare this checksum with the CKSUM of the model built from the alignment: a '
         "ValueError makes the answer 'unknown', a difference 'fail'. Use this design wherever new items are "
         'placed into an old structure and the old items would otherwise be counted as evidence for the new '
         'ones.\n'
         '\n'
         "Fixed numbers: the alphabets' symbol lists, the shifts 10, 6, 3, 11 and 15 and the 32 bits are the "
         "program's own and must be exact for the result to equal the stored one; no decision of an Episode "
         'turns on them. The check is by symbols and checksum, with no threshold.',
 'shows': 'from function_library.readers.hmmalign_inputs import parse_hmmalign_stockholm, '
          'build_hmmalign_sheet, stockholm_digital_checksum\n'
          '\n'
          'rows = ["ACD-F", "AC-EF"]\n'
          'checksum = stockholm_digital_checksum(rows, alphabet="amino")\n'
          'assert 0 <= checksum <= 0xFFFFFFFF\n'
          'assert stockholm_digital_checksum(["acd.f", "ac_ef"], alphabet="Protein") == checksum\n'
          'assert stockholm_digital_checksum(rows[::-1], alphabet="amino") != checksum\n'
          '\n'
          'seed = "# STOCKHOLM 1.0\\n\\ns1  ACD-F\\ns2  AC-EF\\n//\\n"\n'
          'out = "# STOCKHOLM 1.0\\n\\ns1  ACD-F.\\ns2  AC-EF.\\ns3  ACDEFG\\n#=GC RF xxxxx.\\n//\\n"\n'
          'native = parse_hmmalign_stockholm(out, artifact_ref="out", engine_version="3.4")\n'
          'profile = {"length": 5, "alphabet": "amino", "map": [1, 2, 3, 4, 5], "checksum": checksum}\n'
          'sheet = build_hmmalign_sheet(native, inputs={"profile": profile, "mapali": {"artifact_ref": '
          '"seed", "stockholm": seed}})\n'
          'assert sheet["mapali"]["status"] == "compatible"\n'
          'assert [r["origin"] for r in sheet["sequences"]] == ["inherited", "inherited", "newly_aligned"]\n'
          'assert [r["inherited_join"]["status"] for r in sheet["sequences"][:2]] == ["verified", '
          '"verified"]\n'
          'assert sheet["columns"][0]["populations"]["inherited"]["row_count"] == 2\n'
          'wrong = build_hmmalign_sheet(native, inputs={"profile": dict(profile, checksum=1), "mapali": '
          '{"stockholm": seed}})\n'
          'assert wrong["mapali"]["status"] == "incompatible" and wrong["sequences"][2]["origin"] == '
          '"unknown"\n'
          'assert [r["inherited_join"]["status"] for r in wrong["sequences"][:2]] == ["unverified", '
          '"unverified"]\n',
 'runs': 'python',
 'seen_in': (('readers/hmmalign_inputs.py',
              "stockholm_digital_checksum; _mapali_context sets the seed's status; build_hmmalign_sheet "
              "decides each row's origin and verifies the carried-over rows"),
             ('grading/hmmalign_grader.py',
              'counts the populations apart and says carried-over rows are not new support'),
             ('records/native_hmmer_*_values.py',
              '_operands takes a carried-over row as an operand only when its join is verified'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              "the source alignment's checksum compared with the model's CKSUM: a ValueError gives "
              "'unknown', a difference 'fail'")),
 'leads_to': (('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'The general rule this is one case of: two accounts are joined or trusted only where exactly '
               'one candidate matches and the data they share agree.'),
              ('readers/lessons/hmmalign_inputs/posterior_bin_bounds/a_measure_taken_from_printed_output_claims_no_more_than_was_printed.py',
               "The populations a row's origin separates, each counted with its own numerator and "
               'denominator.'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'How the grader marks rows carried over from an earlier alignment as not new support when it '
               'measures.'))}
