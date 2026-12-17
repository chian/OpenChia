LESSON = {'topic': "The result is fetched, graded into a sheet and settled in one unit by this Episode's code; the "
          "parent's code reads the sheet into one measurement per candidate on a subscoring sheet that adds "
          "into each candidate's score",
 'use_when': "a step's raw output must be graded before anything can count it, the grading should run by "
             'code in the unit that fetched it, and the graded sheet should feed a parent that scores '
             'several candidate answers through subscoring sheets that add into one score',
 'files': ('task.py', 'credit.py', 'goal.py'),
 'says': 'The grader. Once a status shows the job finished, extract is the only step on offer, and that one '
         "unit fetches the service's table of significant positions (only it: the grading reads nothing "
         'else) and grades it by code (bvbrc_metacats_analysis.grade). The sheet holds the positions the '
         'service found significant at the fixed p-value, each with the residue counts per group and the '
         "target's residue; per group a value, the mean over those positions of the share of the group's "
         "sequences that carry the target's residue (a target gap counts 0); and per candidate its confirmed "
         "stretches: the candidate's matched conserved sites, taken from the alignment's own sheet, whose "
         'columns are significant, joined into one stretch while consecutive sites are at most 5 target '
         'positions apart, first to last site inclusive. The regions are put in the grading report so that '
         'later reports can be compared with earlier sheets for what is new. With no significant position '
         'the sheet says so and gives no value: the groups were measured not to differ, which places no '
         'candidate. A table that cannot be read, or whose groups are not the commissioned ones, comes back '
         'once as grading_refused. The same unit keeps the sheet as a grading artifact, a source, one '
         'reference record per group and, when the sheet gives values, one comparison observation per group, '
         'the report as a labelled data product and the grading as one, and then settles the annotations of '
         "the parent's scope: one model call joins candidate names that mean the same, and the two leading "
         'annotations get claims. Nothing waits on a choice to grade, keep or hand in: what must be graded '
         "to count is graded on the go that fetched it, so credit and the parent's scores move at once. The "
         "subscoring and scoring sheets are the parent's code, run on each of the parent's goes over every "
         'sheet it holds. This sheet makes one test, and one measurement per candidate whose stretches cover '
         'target positions that no earlier report covered for it: those new positions / 70 x 7 x 1/7 (7 '
         "distinguishing sites expected in a 70-residue protein, each worth 1/7), on the alignment family's "
         'subscoring sheet. Graders add into subscoring sheets, and subscoring sheets add into the score: a '
         "candidate's value on a subscoring sheet sums its tests, and its score sums its weighted subscoring "
         'sheets. The report earns because it confirms conserved sites against a gene family, and only for '
         'new regions, never merely for running on another alignment. The per-group values stay on the sheet '
         "and in the observations; the parent's score does not read them.",
 'shows': 'from function_library.tools.bvbrc_metacats_analysis import build_groups, grade, parse_alignment\n'
          "rows = parse_alignment('>T\\nMKCA\\n>a1\\nMKCA\\n>a2\\nMKCS\\n>b1\\nMRGS\\n>b2\\nMRGS\\n')\n"
          "groups = build_groups({'a1': 'CspA', 'a2': 'CspA', 'b1': 'CspB', 'b2': 'CspB'}, 'T', [name for "
          'name, _ in rows])\n'
          'header = '
          "'Position\\tChi-square_value\\tP-value\\tDegrees_of_freedom\\tFewer_5\\tgroup_01\\tgroup_02\\n'\n"
          "table = header + '2\\t4.0\\t0.04\\t1\\tY\\t2 K\\t2 R\\n3\\t4.0\\t0.04\\t1\\tY\\t2 C\\t2 G\\n'\n"
          "# the alignment's own conserved sites of CspA; the one at column 4 is not significant\n"
          "sites = [{'candidate': 'CspA', 'matched': True, 'target_position': p, 'column': p} for p in (2, "
          '3, 4)]\n'
          "sheet = grade(rows, groups, 'T', table, sites)\n"
          "assert sheet['significant_count'] == 2\n"
          "assert [(v['product'], v['value']) for v in sheet['values']] == [('CspA', 1.0), ('CspB', 0.0)]\n"
          "assert sheet['confirmed_stretches'] == [{'candidate': 'CspA', 'stretches': [{'first_position': 2, "
          "'last_position': 3, 'sites': 2}]}]\n"
          '# no significant position: the sheet says so and gives no value\n'
          "none = grade(rows, groups, 'T', header, sites)\n"
          "assert none['no_significant_position'] and none['values'] == [] and none['confirmed_stretches'] "
          '== []\n'
          "print(sheet['confirmed_stretches'])\n",
 'runs': 'python',
 'leads_to': (('tools/lessons/bvbrc_metacats_analysis/grade/the_sheet_of_a_position_comparison.py',
               "the grading function the extract unit calls: the table it reads, the sheet's schema and the "
               'set of p-values a job is checked against'),
              ('grading/lessons/msa_alignment_sheet/grade_alignment/an_alignment_graded_against_candidate_groups.py',
               "where the conserved sites this report confirms are found on the alignment's sheet, and how "
               'matched_stretches joins them and gives the most a further report could newly cover'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "the parent's three layers, grader, subscoring sheet and weighted scoring sheet, with the "
               'weight of each kind of test and where the 70 and the 7 sites come from'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the whole design of grading where the result arrives, and the case where grading belongs in '
               'the parent on the next go instead'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               'why the two leading annotations get claims, and how the root places each claim on its '
               "annotation's line and offers it to every head that can check it"))}
