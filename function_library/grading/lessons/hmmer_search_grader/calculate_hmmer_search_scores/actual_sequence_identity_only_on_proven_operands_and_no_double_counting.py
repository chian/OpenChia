LESSON = {'topic': 'Which identity and which counts the protein search grader will give: identity of two real '
          'sequences only on proven operands, and no counting the same evidence twice across rounds or '
          'duplicate rows',
 'use_when': "measuring how alike a query and what it matched are when the match may be against a model's "
             'consensus rather than a real sequence, or adding up hits and covered positions when an '
             'iterative search reports the same targets again in later rounds',
 'files': ('task.py',),
 'says': "The grader keeps four identity fractions apart, so that a model's consensus is never read as a "
         'sequence. consensus_identity_fraction is the identical shown residues over the paired columns, '
         'against the model line, which is a consensus and not an actual reference sequence; '
         'alignment_identity_fraction is the same identical count over all alignment columns, inserts and '
         "deletes included; api_identity_fraction is the hosted service's own figure, kept as it gave it. "
         'sequence_identity_fraction, the identity of two real sequences, is given only for phmmer and the '
         'first round of jackhmmer, where the model line stands for the supplied query itself (later '
         "jackhmmer rounds use a model learned from the previous round's alignment), and only when both "
         'supplied protein sequences, cut at the native intervals, equal the shown alignment letter for '
         'letter; otherwise it is null with the reason '
         "'actual_sequence_operands_and_correspondence_unavailable'. Downstream, hmmer_comparisons "
         "(grading/scoring) reads sequence_identity_fraction as the native identity, so a profile scan's "
         'match carries none. Use this split wherever a measure of sameness could be taken against something '
         'that only looks like a sequence. Counts are kept from claiming more evidence than there is. A '
         "hit's union of intervals is taken only over the domains joined to that exact hit occurrence and "
         "round, overlapping or touching intervals merged, never across models or rounds. A query's hit "
         'counts are of retained rows across explicitly identified rounds, and say that dependent rounds are '
         'not independent evidence; each jackhmmer round is marked dependent_round, with its included and '
         "newly found hits listed. When a search came back as tables with no report, the query's occurrence "
         'cannot be established and its hit counts are null with that reason rather than a guess.',
 'shows': 'from function_library.readers.hmmer_search_inputs import parse_hmmer_api_result, '
          'build_hmmer_search_sheet\n'
          'from function_library.grading.hmmer_search_grader import calculate_hmmer_search_scores\n'
          '\n'
          'display = {"hmmname": "q1", "sqname": "t1", "hmmfrom": 1, "hmmto": 6, "sqfrom": 3, "sqto": 8,\n'
          '           "m": 6, "l": 10, "n": 7, "model": "acDe.fg", "aseq": "ACNEK-G", "mline": "AC E  G",\n'
          '           "ppline": "99*87.8", "identity": [4 / 6, 4], "similarity": [4 / 6, 4]}\n'
          'hit = {"name": "t1", "evalue": 1e-10, "score": 40.0,\n'
          '       "domains": [{"bitscore": 38.0, "ievalue": 2e-10, "ienv": 2, "jenv": 9, '
          '"alignment_display": display}]}\n'
          'native = parse_hmmer_api_result({"result": {"hits": [hit]}}, algorithm="phmmer", '
          'artifact_ref="artifact_1")\n'
          'supplied = {"query": {"name": "q1", "kind": "protein_sequence", "sequence": "ACDEFG"},\n'
          '            "targets": [{"name": "t1", "kind": "protein_sequence", "sequence": "MMACNEKGMM"}]}\n'
          'proven = calculate_hmmer_search_scores(build_hmmer_search_sheet(native, '
          'inputs=supplied))["domains"][0]\n'
          'assert proven["consensus_identity_fraction"] == 0.8 and proven["alignment_identity_fraction"] == '
          '4 / 7\n'
          'assert proven["sequence_identity_fraction"] == 0.8\n'
          'unproven = calculate_hmmer_search_scores(build_hmmer_search_sheet(native, '
          'inputs={}))["domains"][0]\n'
          'assert unproven["consensus_identity_fraction"] == 0.8 and unproven["sequence_identity_fraction"] '
          'is None\n'
          'assert unproven["unavailable"]["sequence_identity_fraction"] == '
          '"actual_sequence_operands_and_correspondence_unavailable"\n',
 'runs': 'python',
 'leads_to': (('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               'the three stages this calculator is the last of, and what the reader and the sheet before it '
               'hand it'),
              ('readers/lessons/nhmmer_inputs/build_nhmmer_sheet/two_accounts_of_one_thing_are_joined_only_where_exactly_one_matches_and_every_printed_number_agrees.py',
               'where the sheet decides whether the supplied sequences equal the shown alignment, which the '
               'identity of two real sequences rests on'),
              ('grading/lessons/scoring/compile_native_sheet/every_tools_comparisons_on_one_scale_of_target_positions.py',
               'how the scoring reads a HMMER domain as the target positions it pairs, which side is the '
               'target in each program, and why it weighs a HMMER row with no identity factor'))}
