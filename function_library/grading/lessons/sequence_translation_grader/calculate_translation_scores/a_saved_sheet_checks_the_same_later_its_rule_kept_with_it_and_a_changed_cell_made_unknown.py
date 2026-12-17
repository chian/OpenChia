LESSON = {'topic': 'A saved grading sheet must check the same way whenever it is read again: the rule it was made by '
          'is kept with it or frozen in the grader, the calculator works every cell out again by that one '
          'rule and compares, a cell that no longer agrees is made unknown and never repaired, and only '
          'plain finite JSON is let in',
 'use_when': 'a result is graded now and its saved sheet will be recalculated, checked or read back later, '
             'perhaps after a library or a reference table has changed; deciding what a check of a saved '
             'record compares against, what it does with a cell that was changed, and how a writer and a '
             'later checker are kept to one definition',
 'files': ('task.py',),
 'says': 'A saved sheet is worth keeping only if checking it later gives the answer checking it now gives. '
         'So keep the rule it was made by with it, check it by that rule alone, and never mend what does not '
         "agree. Four things do this in the graders of one tool's output. (1) The rule is kept with the "
         'sheet, or frozen in the grader, never taken from whatever is installed when the check runs. A '
         'translation is checked against the genetic code table the translation itself returned (the code, '
         'its names, starts, stops, forward table and Biopython version): the translation keeps it because '
         "'Saved-result calculations must not silently adopt a later installed table, including its "
         "dual-coding stops or alternative starts' (calculations/sequence_ops.translate), and this "
         "calculator uses 'No translation, present-day genetic table, I/O or Store lookup'. A table that is "
         'missing, names another code, another Biopython version, or differs from the snapshot the native '
         "result carries makes every codon 'unknown'; a table that has those but lacks a valid start, stop "
         'or forward field, or covers fewer than all 64 codons, is still used and only the codons it cannot '
         "read become 'unknown'. A reverse-complement cut is checked by frozen_reverse_complement, a fixed "
         "table in the grader ('Fixed semantics of explicit_sequence_view, independent of installed Bio at "
         "recalculation'), and the minimap2 sheet is read by conventions pinned to minimap2 2.31. (2) The "
         'calculator works every saved cell out again from the kept operands with the code that wrote it, '
         "and compares. calculate_translation_scores runs the sheet's own population code on the saved "
         "native result, input, mapping, request and table; calculate_extraction_scores runs the sheet's "
         'reader on the saved operands; calculate_sequence_composition_scores counts the saved strings again '
         "with the builder's own counting; calculate_minhash_components parses the saved native response "
         'again with parse_minhash_result and compares row by row; calculate_minimap2_placement_scores '
         'imports the path and correspondence code of the sheet module and recounts from the saved cg or cs '
         'operations, but its native facts (lengths, matching bases, block length, mapping quality) it '
         'checks only for type and range, the intervals also against the path, and uses as saved, so a '
         'well-typed changed matching-base count is used. Where a number is written by one step and checked '
         'later by another, both call one function: calculate_minhash_shared_hash_fraction is what the '
         'calculator fills each row with and what both readers of the saved grading check a saved fraction '
         "against, refusing the record otherwise ('shared_fraction_operands'). It returns None for an "
         'unidentified pair, counts that are not plain ints, shared above union or a zero union, assumes no '
         "sketch size, and writes no diagnostic, which 'the full calculator owns'. Comparisons are made "
         'through JSON or by exact type, so True is not taken for 1 nor 1.0 for 1. (3) A cell that does not '
         'agree is made unknown and kept, never replaced by the value worked out again: the worked-out value '
         'is used only to compare. A changed cell becomes null with an issue '
         "('saved_cell_conflicts_with_operands' here, 'saved_cell_conflicts_with_retained_operands' in the "
         "extraction grader, 'count_conflicts_with_retained_input' in the composition grader), and so does "
         "what is worked out from it; a changed codon row is kept as it was saved ('saved_row') with "
         "compatibility 'unknown' beside it: 'Retain actual saved data alongside explicit unavailable "
         "calculated fields. Do not overwrite a corrupt row with a reconstructed answer.' The composition "
         "grader: 'Check saved associations without repairing or mutating historical cells'; the extraction "
         "grader: 'Tampering does not silently repair the saved sheet: affected components become "
         "unavailable.' (4) Only plain finite JSON is let in or kept: dicts with string keys, lists, "
         'strings, ints, finite floats, booleans and None, tested by exact type. require_finite_json '
         "(minimap2_grading_inputs), finite_json (the HMMER readers) and each grader's JSON copy refuse "
         'anything else with a named code, on what comes in and on the saved sheet (the minimap2, protein '
         'search and profile alignment calculators on their own scores too), and change nothing; the '
         'reference-site readers import the minimap2 one for their own inputs. So a saved sheet reads back '
         'as the same thing. The MinHash grader is the exception: it refuses nothing, and keeps a non-finite '
         "native number in the native response with the diagnostic 'nonfinite_native_number'. The other "
         'design, and where it is used: the protein search, nucleotide search and profile alignment '
         "calculators take the sheet's parsed values as the authority and never read the native text again "
         "('removing retained raw text leaves all numerical calculations unchanged'); they check each saved "
         "value's type and range and, for the alignment, that counts and posterior sums add up, so a "
         'malformed cell is made unknown (in the alignment, its whole row or column) but a well-formed '
         'changed value that still adds up is used as saved. Which to take turns on what the sheet keeps: '
         "work every cell out again where the sheet keeps its operands whole ('Full supplied data is "
         "retained for independent recalculation', the minimap2 sheet module); take the parsed values as the "
         "authority where the program's text is read once by streaming readers and the sheet must give the "
         'same numbers without it. The literature stores check a saved sheet without recalculating at all, '
         'by comparing its saved parts with one another. Its fixed numbers are facts of what is checked '
         "(three letters a codon, frames 0 to 2, 64 codons, the IUPAC letters); no Episode's decision turns "
         'on them. How a codon is read against the kept table, for a designer who checks other saved '
         'translations: each IUPAC letter is expanded to every plain codon it can stand for; one amino acid '
         'from all of them gives that letter, D or N gives B, E or Q gives Z, I or L gives J, any other mix '
         "gives X (a stop with an amino acid included), all stops give '*'; a codon in both the forward "
         'table and the stops is read by its forward entry; with cds, the first codon must be a start for '
         "every expansion and reads 'M', the last must be a stop and is left out of the product, a stop "
         'inside is incompatible. The module exports the table check and the codon check as '
         'inspect_frozen_genetic_code and inspect_frozen_codon, so that other readers of saved measurements '
         "can inspect their references 'without manufacturing a sequence.translate result or copying a "
         "second codon model'.",
 'shows': 'import copy, json\n'
          'from itertools import product\n'
          'from function_library.grading.sequence_translation_grader import build_translation_sheet, '
          'calculate_translation_scores\n'
          'from function_library.grading.sequence_extraction_grader import frozen_reverse_complement\n'
          'from function_library.grading.minimap2_grading_inputs import require_finite_json\n'
          '\n'
          'amino = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"\n'
          'codons = ["".join(letters) for letters in product("TCAG", repeat=3)]\n'
          'table = {"code": 11, "names": ["Bacterial"], "start_codons": ["TTG", "CTG", "ATT", "ATC", "ATA", '
          '"ATG", "GTG"],\n'
          '         "stop_codons": ["TAA", "TAG", "TGA"], "biopython_version": "1.84",\n'
          '         "forward_table": {codon: aa for codon, aa in zip(codons, amino) if aa != "*"}}\n'
          'request = {"code": 11, "strand": "+", "frame": 0, "start": 0, "end": 12, "cds": True}\n'
          'native = {"sequence": "MKL", "code": 11, "strand": "+", "frame": 0, "input_interval": [0, 12],\n'
          '          "translated_interval": [0, 12], "trailing_untranslated_bases": 0, "cds": True,\n'
          '          "internal_stop_positions": [], "terminal_stop": False, "biopython_version": "1.84",\n'
          '          "genetic_code_snapshot": table}\n'
          '# The sheet keeps the code table the translation ran under; the check later uses that table, not '
          "today's.\n"
          'sheet = build_translation_sheet(native, input_sequence="GTGAAACTNTAA", subject_ref="feature1", '
          'parent_mapping=None,\n'
          '                                request=request, genetic_code=native["genetic_code_snapshot"])\n'
          'saved = json.loads(json.dumps(sheet))\n'
          'assert calculate_translation_scores(saved)["summary"]["compatible_codon_count"] == 4   # GTG read '
          'as M at a CDS start\n'
          '\n'
          '# A changed codon row is kept as it was saved and made unknown; it is never rebuilt.\n'
          'changed = copy.deepcopy(saved)\n'
          'changed["codons"][1]["product_symbol"] = "Q"\n'
          'rescored = calculate_translation_scores(changed)\n'
          'assert rescored["codons"][1]["saved_row"]["product_symbol"] == "Q"\n'
          'assert rescored["codons"][1]["compatibility"] == "unknown" and rescored["status"] == "partial"\n'
          'assert rescored["summary"]["mapped_output_symbol_count"] is None\n'
          '\n'
          '# Without the table the translation recorded, no codon is judged.\n'
          'blind = calculate_translation_scores(dict(saved, genetic_code=None))\n'
          'assert blind["summary"]["unknown_codon_count"] == 4\n'
          '\n'
          '# A rule frozen in the grader, and the storage boundary.\n'
          'assert frozen_reverse_complement("ACGu", molecule="rna") == "aCGU"\n'
          'try:\n'
          '    require_finite_json({"dv": float("nan")}, "my_sheet_invalid")\n'
          '    raise AssertionError("NaN was accepted")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "my_sheet_invalid"\n',
 'runs': 'python',
 'seen_in': (('grading/sequence_translation_grader.py',
              "calculate_translation_scores runs the sheet's population again on the saved operands, the "
              "saved genetic code among them, and keeps a changed codon row as 'saved_row'; _table_operands "
              'and _codon_operands (exported as inspect_frozen_genetic_code and inspect_frozen_codon) are '
              'the check of the kept table and of each codon'),
             ('grading/sequence_extraction_grader.py',
              'frozen_reverse_complement: a fixed table over ACGTU and the IUPAC letters, case kept, T and U '
              "both to A, A to T for 'dna' and to U for 'rna', None when a symbol has no complement; "
              'calculate_extraction_scores reads the saved operands again and makes a changed cell or '
              "segment row 'incompatible'; a changed segment row or output order also makes the source paths "
              'null'),
             ('grading/sequence_composition_grader.py',
              "_validated_measurements counts the saved sequence and quality string again with the builder's "
              'own code; a changed count is null and what depends on it is null; quality cells compared '
              'through JSON'),
             ('grading/bvbrc_minhash_grader.py',
              'calculate_minhash_components parses the saved native response again and compares each row '
              'exactly (_same: type-strict, so 1, 1.0 and True differ); a different row count gives no rows, '
              "a changed row is not calculated ('sheet_native_row_mismatch'); "
              'calculate_minhash_shared_hash_fraction is the one definition of the fraction shared with the '
              'readers of the saved grading'),
             ('grading/minimap2_grader.py',
              "_validate_sheet recounts the saved path with the sheet module's _path and _correspondence and "
              'refuses the whole sheet on any difference; the native facts are checked for type and range '
              'only; require_finite_json on the saved sheet and on its own scores'),
             ('grading/minimap2_grading_inputs.py',
              'require_finite_json: the storage boundary, checked without changing the value; the sheet '
              "builder calls it on the native row and both operands' metadata at once"),
             ('grading/hmmer_search_grader.py',
              'the other design: saved values taken as the authority, each checked for type and range, a '
              'malformed one made null with an issue'),
             ('grading/nhmmer_grader.py',
              "the other design: 'The sheet's parsed native values are authoritative inputs'; the retained "
              'native text is never read again'),
             ('grading/hmmalign_grader.py',
              "the other design with internal sums: a row's counts must add up to its retained residues and "
              'model positions and its posterior sums to what its bins give, or the row is invalid'),
             ('calculations/sequence_ops.py',
              'translate keeps the genetic_code_snapshot the translation ran under, so the check later has '
              'it'),
             ('readers/sequence_homology_evidence_bvbrc_minhash_views.py',
              '_validate_component checks a saved fraction against calculate_minhash_shared_hash_fraction'),
             ('readers/gene_context_evidence_bvbrc_minhash_views.py',
              'the same check for the gene context readers'),
             ('readers/alignment_site_inputs.py',
              "imports require_finite_json for its own inputs and sheet ('site_finite_json_required')")),
 'leads_to': (('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               'The design this check is the second half of: a sheet kept whole with literal counts, then '
               'scores worked out from it that measure and judge nothing, and how the members differ in '
               'their unit and in what a bad cell costs.'),
              ('calculations/lessons/sequence_ops/translate/a_translation_says_what_it_translated_on_which_strand_and_frame_under_which_code_and_refuses_an_unclear_request.py',
               'The other side of the kept rule: the translation that copies the code table it ran under '
               'into its record, so the check later has it.'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'The third design, which checks a saved sheet by comparing its saved parts with one another, '
               'with no source read and no arithmetic done again.'),
              ('grading/lessons/bvbrc_minhash_grader/calculate_minhash_components/checks_the_saved_sheet_and_its_boundary_cases.py',
               "One member's check in full: each saved row compared exactly with its native row and nothing "
               'worked out from a row that differs, with what it gives at its boundary cases and how it says '
               'an inexact 0 or 1.'))}
