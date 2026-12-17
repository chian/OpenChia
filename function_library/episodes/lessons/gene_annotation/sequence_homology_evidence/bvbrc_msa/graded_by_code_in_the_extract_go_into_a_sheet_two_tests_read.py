LESSON = {'topic': 'The alignment is fetched, checked and graded by code in the same go that extracts it, into one '
          "sheet that two of the parent's tests read: a position-specific score per candidate group, and "
          'conserved sites',
 'use_when': 'a result fetched from an outside job must be graded before it can count, the grading should '
             'happen in the go that fetches it with no step anyone chooses, and one graded sheet should '
             'serve several later tests',
 'files': ('task.py', 'credit.py'),
 'says': 'What must be graded to earn credit and to track progress is graded automatically: the extract unit '
         'fetches the aligned file, grades it and keeps the records in one go, and the same unit then '
         "settles the parent's annotations (while names are held that no joining sorted, one model call "
         'sorts them by the function they indicate; the two leading annotations of each target get their '
         'claims). No go of the model grades or hands in anything. The grader first checks the file: every '
         "row given is there once, the target's row without gaps is the target, and each reference row's "
         "checksum is its hit's; a mismatch is refused and returned once as the failure grading_refused. The "
         'sheet then holds, per reference sequence, the columns it pairs with the target and how many are '
         'identical; per candidate group (the references of one function name; the target is in no group) '
         "the target's position-specific score in bits: the group's sequences weighted by position so near "
         'copies count about once, the effective number of sequences N_eff, and over the columns where the '
         'target and the group both have a residue log2(p / bg), with p = (N_eff f + B bg) / (N_eff + B) '
         "mixing the group's weighted frequency f with BLOSUM62 background bg; and the conserved sites where "
         'groups differ. The score a test reads is made per group, not per aligned sequence (a reference row '
         "keeps its paired and identical columns, and their share of the target's length, which the parent's "
         "alignment test does not read); a group's score can be below 0. Size enters only as evidence: few "
         'or near-identical sequences stay near the background, and the pseudocount favours diverse '
         "families. Once the graded records come back, the parent's code reads the sheet: its alignment test "
         "takes each group's score times a tunable constant into the msa subscoring sheet (a candidate's "
         "value from one search is its largest there), which the scoring sheet weighs into the candidate's "
         "score; the parent's MetaCATS test reads the conserved sites of the same sheet. So one grader, run "
         "once by this Episode's code, feeds two tests of the parent, each by the parent's code.",
 'shows': 'import hashlib\n'
          'from function_library.grading.msa_alignment_sheet import grade_alignment\n'
          'md5 = lambda text: hashlib.md5(text.encode()).hexdigest()\n'
          'aligned = '
          "b'>target\\nMKV-LA\\n>fig|a1\\nMKVQLA\\n>fig|a2\\nMKI-LA\\n>fig|b1\\nMRVQ-S\\n>fig|b2\\nMRV--S\\n'\n"
          "given = [{'name': 'target', 'sequence': 'MKVLA'},\n"
          "         {'name': 'fig|a1', 'candidate': 'A', 'accession': 'a1', 'md5': md5('MKVQLA')},\n"
          "         {'name': 'fig|a2', 'candidate': 'A', 'accession': 'a2', 'md5': md5('MKILA')},\n"
          "         {'name': 'fig|b1', 'candidate': 'B', 'accession': 'b1', 'md5': md5('MRVQS')},\n"
          "         {'name': 'fig|b2', 'candidate': 'B', 'accession': 'b2', 'md5': md5('MRVS')}]\n"
          "sheet = grade_alignment(aligned, given=[dict(row) for row in given], target_name='target', "
          "aligner='muscle',\n"
          "                        alphabet='protein', source_ref='handoff_1', "
          "search_ref='source_1')['sheet']\n"
          "print([(row['name'], row['paired_columns'], row['identical_columns']) for row in "
          "sheet['references']])\n"
          "scores = {row['candidate']: row['score_bits'] for row in sheet['pssm']}\n"
          'print({name: round(bits, 3) for name, bits in scores.items()})\n'
          "assert scores['A'] > scores['B']  # the target fits the group it shares more residues with\n"
          'wrong = [dict(row) for row in given]\n'
          "wrong[4]['md5'] = md5('MRVT')\n"
          'try:\n'
          "    grade_alignment(aligned, given=wrong, target_name='target', aligner='muscle', "
          "alphabet='protein',\n"
          "                    source_ref='handoff_1', search_ref='source_1')\n"
          'except ValueError as error:\n'
          '    print(error)  # a row that is not the sequence given is refused, never graded\n',
 'runs': 'python',
 'leads_to': (('grading/lessons/msa_alignment_sheet/grade_alignment/an_alignment_graded_against_candidate_groups.py',
               "the grader in full: how near copies are weighted, how a group's score and its conserved "
               'sites are worked out, and what it refuses and raises'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               "the path this is one step of: where grading goes when the result arrives in the Episode's "
               "own step, and where when it must wait for several children's returns"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "how the parent's code turns this sheet into values on a subscoring sheet and weighs them "
               "into each candidate's score"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_metacats/the_job_is_built_by_code_from_a_held_labelled_product.py',
               'the second test that reads this alignment: how the site analysis Episode beside it builds '
               'its job from the held alignment and its graded sheet'),
              ('tools/lessons/annotation_settling/settle_annotations/settling_after_a_unit_changed_the_candidates.py',
               'the settling that runs after the grading in the same unit: how candidate names are joined '
               'and the two leading annotations get their claims'))}
