LESSON = {'topic': 'Graders fill one sheet per tool run, subscoring sheets sum a kind of test, and a weighted scoring '
          "sheet sums the subscoring sheets into each candidate's score",
 'use_when': 'evidence comes from several kinds of tests whose raw numbers are on different scales, and each '
             'kind should add into one score per candidate at a comparable weight, with grading done by code',
 'files': ('credit.py', 'task.py'),
 'says': "Three layers, all code. A grader extracts one tool run's facts into a graded sheet, in the unit "
         'that ran it. Each go candidate_measurements turns the held sheets into one value per candidate per '
         "test, a judgement of how good the experiment was for it (a hit list's claim value, an alignment "
         'subscore from 0 to 1, a PSSM score that can be below 0, a cluster share, newly covered conserved '
         "positions). A subscoring sheet is one kind of test: a candidate's value on it is the SUM of its "
         'values in the tests of that kind (the largest per dataset). The scoring sheet weighs each kind by '
         "SHEET_WEIGHT, one over that kind's typical strong value, so each kind's strong result counts "
         "comparably, and a candidate's score is the sum of its weighted sheet values. The weights (database "
         "search 0.959, profile scan 0.820, the others 1.0) and a MetaCATS value's new positions / 70 x 7 x "
         '1/7 (7 distinguishing sites in a typical 70-residue alignment) are derived from real runs, to be '
         'derived again as runs of other targets accumulate; a cluster test weighs its credit by evidence '
         'n/(n+4), so a cluster with little data earns less (one sequence 0.2, four 0.5). They sit inside '
         "scoring code: no decision of an Episode turns on them. A label of ignorance ('hypothetical "
         "protein') names no candidate and is reported apart.",
 'leads_to': [('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               'How each sheet weight is derived from real runs and written beside it, and how a new kind of '
               'test is given its weight.'),
              ('grading/lessons/candidate_measurements/candidate_measurements/one_test_one_graded_sheet_held_in_receipt_order.py',
               'What one test is, and how each kind of graded sheet is read into one value per candidate in '
               'the order the results arrived.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/fetched_graded_and_kept_in_the_one_extract_go.py',
               'The grader layer in a child: the search child fills the graded sheet in the go that fetches '
               "the result, and this Episode's code reads it."),
              ('episodes/lessons/gene_annotation/a_two_level_scoring_sheet_merged_by_code.py',
               "What happens to these scores one level up: the parent merges each child's score rows into "
               'one sheet of two levels and joins duplicates across children.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'The whole path this is one case of: why a grader states facts and judges nothing, why a '
               'sheet is classed by what is evidenced and not by the tool that ran, and when a pure multiple '
               'is right instead of a sum.')]}
