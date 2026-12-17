LESSON = {'topic': 'When a tool reports several alignments for one pair of sequences: each measured on its own with '
          'its own scores, and joined only as a union of positions that counts every position once, keeps '
          'alternative mappings as conflicts and is never read as one chosen alignment',
 'use_when': 'a comparison of two sequences comes back as several partial alignments (repeats, overlapping '
             'or alternative pieces), and one coverage and identity for the pair is wanted without counting '
             "the same residues twice, without adding the pieces' scores, and without hiding that two pieces "
             'disagree',
 'files': ('episode.py', 'task.py', 'credit.py'),
 'says': 'Each alignment (HSP) BLAST reports for one query and one reference is measured on its own, and its '
         "native scores stay with it: the module says 'Native HSP scores remain separate; alternative HSPs "
         "are never summed', and the pairwise sheet writes "
         "'preserved_per_HSP_without_summing_alternative_or_overlapping_HSPs'. The pieces are put together "
         'in one place only, the union the common calculator makes over the HSP rows of one pair, which '
         "project_blast_union renames into the pairwise sheet ('Rename the common calculated union without "
         "changing its population'). The union holds every distinct residue pair once, with the HSPs that "
         'report it; the paired positions of each sequence are the length of the union of their intervals; '
         "and it says what it is: 'union_of_observed_correspondences_not_a_selected_global_alignment'.\n"
         '\n'
         'So repeated evidence adds nothing: an HSP that maps exactly the same pairs as another counts once '
         'and is named in identical_mapping_hsp_groups. Disagreement is shown, not averaged: where two HSPs '
         'put the same residues of one sequence against different residues of the other, each overlap is an '
         "'alternative_residue_mapping' conflict, the conflicts join the sheet's issues (so its status is "
         "'partial'), and the union's paired identity is null, since which mapping holds is not known "
         "(build_pairwise_artifacts: 'An aggregate identity fraction is unavailable when alternatives "
         "conflict'). The coverages stay, as the share of each sequence some HSP pairs. And a piece that "
         "cannot be placed is not a zero: 'Missing HSP geometry makes the observed union incomplete, not "
         "zero evidence.' The pairwise sheet's coverages are the observed ones, given when at least one HSP "
         'has geometry, with complete_for_reported_hsps and hsps_without_geometry saying whether every HSP '
         'was counted.\n'
         '\n'
         "Which coverage of the union is read is adjusted by the reader's need. The pairwise sheet reads the "
         'observed coverage, so a comparison with one HSP whose strings are missing still says how much the '
         'others pair. The database grader, which builds the same union for each hit of a search '
         '(_hit_measurement_artifacts, all HSPs of the hit on one common sheet), reads the coverage that is '
         "complete for the original rows, null unless every HSP was placed and the hit's rows are all there, "
         "and it keeps the native scores as the hit's best (maximum bit score, minimum E-value), never a "
         'sum. A reader that needs a lower bound from whatever was placed wants the first; one that must not '
         'report a coverage from an incomplete set of alignments wants the second. When nothing aligned, the '
         "union's pairs and positions are 0 and its identity and coverages null; the reader decides what "
         'that means for its measure (grading/blast_pairwise_features and '
         "literature/literature_pairwise_grading turn a sheet of status 'no_reported_alignment' into "
         'coverage 0, and the literature closeness takes its missing paired identity as 0; the BLAST scoring '
         'reads it as no comparison at all).\n'
         '\n'
         "Further up, the scoring of BLAST sheets (grading/scoring.py) reads each HSP's components on its "
         "own again and takes the strongest comparison at each target position: compile_native_sheet, 'A "
         "repeated result or another reference on the same residues cannot add an independent vote.' The "
         'pairwise Biopython grader has no union: it is given one alignment, and its sheet says so '
         "('only_the_supplied_native_alignment_is_available_not_all_optimal_alternatives').\n"
         '\n'
         "No fixed number decides anything here: the union renames and copies the calculator's cells, and "
         'the comparisons are of exact positions.',
 'shows': 'from function_library.grading.evolutionary_history_evidence_blast_pairwise_grader import '
          'build_pairwise_artifacts\n'
          '\n'
          "a = {'bit_score': 30.0, 'query_from': 1, 'query_to': 6, 'hit_from': 1, 'hit_to': 6, 'qseq': "
          "'MKTAYI', 'hseq': 'MKTAYI'}\n"
          "b = {'bit_score': 12.0, 'query_from': 1, 'query_to': 6, 'hit_from': 5, 'hit_to': 10, 'qseq': "
          "'MKTAYI', 'hseq': 'MKSAYI'}\n"
          "c = {'bit_score': 9.0, 'query_from': 1, 'query_to': 6, 'hit_from': 20, 'hit_to': 25}  # "
          'endpoints, no strings\n'
          'def graded(hsps):\n'
          "    result = {'schema': 'blast_normalized_result', 'mode': 'pairwise', 'format': 'json2', "
          "'query': {'length': 6},\n"
          "              'search': {'program': 'blastp', 'hit_array_present': True},\n"
          "              'hits': [{'length': 30, 'hsps': hsps}], 'issues': []}\n"
          '    return build_pairwise_artifacts(result)\n'
          '# each HSP is measured on its own and keeps its own native scores; nothing adds them up\n'
          'sheet = graded([a, b])[0]\n'
          "assert [row['components']['native_scores']['bit_score'] for row in sheet['hsps']] == [30.0, "
          '12.0]\n'
          '# an exact repeat adds nothing: the same pairs count once and the repeat is named\n'
          "repeated = graded([a, a])[0]['union']\n"
          "assert repeated['counts']['distinct_residue_pairs'] == 6 and "
          "repeated['identical_mapping_hsp_groups'] == [[0, 1]]\n"
          '# two HSPs that put the same query residues against different reference residues: a conflict, not '
          'an average\n'
          "union = sheet['union']\n"
          "assert {c['code'] for c in union['conflicts']} == {'alternative_residue_mapping'} and "
          "sheet['status'] == 'partial'\n"
          "assert union['fractions']['paired_identity'] is None and "
          "union['fractions']['query_paired_coverage'] == 1.0\n"
          "assert union['meaning'] == 'union_of_observed_correspondences_not_a_selected_global_alignment'\n"
          '# an HSP with no strings leaves the union incomplete, not zero: observed coverage stands, the '
          'complete one does not\n'
          'sheet, _, calculated = graded([a, c])\n'
          "assert sheet['union']['complete_for_reported_hsps'] is False\n"
          "assert sheet['union']['fractions']['query_paired_coverage'] == 1.0\n"
          "assert calculated['union']['fractions']['query_supplied_complete_coverage'] is None",
 'runs': 'python',
 'with': ('build_pairwise_artifacts',),
 'seen_in': (('grading/evolutionary_history_evidence_blast_pairwise_grader.py',
              "build_pairwise_artifacts measures each HSP alone, puts all of one pair's HSPs on one common "
              'sheet, and takes the union through project_blast_union; its docstring says what union '
              'coverage and identity mean'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py', 'the same file'),
             ('grading/structural_homology_evidence_blast_pairwise_grader.py', 'the same file'),
             ('grading/similarity_search_blast_pairwise_grader.py',
              "the same code; the literature closeness comparison reads its union's paired identity and "
              'coverages'),
             ('tools/alignment_correspondence.py',
              '_union and _mapping_conflicts: distinct pairs once, identical mapping groups, alternative '
              'mappings as conflicts, and the observed, supplied-complete and original-complete coverages'),
             ('grading/*_blast_database_grader.py',
              '_hit_measurement_artifacts: the same union for each hit of a database search, read as '
              'original-complete coverage, with the best native scores kept and none summed'),
             ('grading/scoring.py',
              'blast_comparisons reads each HSP on its own; compile_native_sheet takes the strongest '
              'comparison at each position, so repeats add no vote'),
             ('grading/blast_pairwise_features.py',
              "grading_features: a reader that decides what the union's nulls mean for its own measure"),
             ('literature/literature_pairwise_grading.py',
              "grading_features: the same reading of 'no_reported_alignment' as coverage 0; it leaves out a "
              'null paired identity, which literature/literature_subject_closeness.closeness_of_features '
              'then takes as 0.0'),
             ('grading/evolutionary_history_evidence_biopython_pairwise_grader.py',
              'the one-alignment grader: no union, and a limitation that says only the supplied alignment is '
              'known')),
 'leads_to': (('grading/lessons/evolutionary_history_evidence_biopython_pairwise_grader/grade_biopython_pairwise/every_aligner_graded_through_one_common_correspondence_sheet.py',
               'how each alignment is measured through the one common sheet before the union is taken'),
              ('tools/lessons/alignment_correspondence/calculate_correspondence_components/ratios_and_coverage_from_a_saved_sheet.py',
               "the union's several coverages, each of a different population, and when its pooled identity "
               'is null'),
              ('grading/lessons/scoring/compile_native_sheet/every_tools_comparisons_on_one_scale_of_target_positions.py',
               'how the scoring above joins comparisons: the strongest at each target position, never a sum'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               'the same refusal to count repeats as independent, one level up: hits and sequences of a '
               'database search'))}
