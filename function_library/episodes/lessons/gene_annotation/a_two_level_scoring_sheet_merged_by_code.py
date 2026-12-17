LESSON = {'topic': "Graders and sheets in each child, one score row per candidate sent up, and the parent's code "
          'merging the rows into one scoring sheet of two levels',
 'use_when': 'the answer is built from candidates that several children grade and score on their own scales, '
             'and the parent must join duplicates and score everything on one sheet, wholes above and the '
             'candidates on each whole below, with no model judging',
 'files': ('messages/internal_summary.py', 'messages/read_from_child.py'),
 'says': 'Each child grades by code on the go that holds a result and sends up one score row per candidate '
         'on its own scale (status measured, measured_zero or unknown; an unknown support is absent, never '
         "0). The parent's code rebuilds one sheet of two levels from all returns at every go, since it must "
         'give the best annotation at the end: above, the feature calls, each a line with its own score; '
         'below, annotation lines, each on one feature call. Duplicates across children are joined at the '
         'parent, where all the evidence is: scoring one function on several lines wastes work, and joining '
         'two functions corrupts the score. Two names are one line only when a deciding source of function '
         'identifiers gives both the same identifier and none separates them; a name never joins two, and '
         "the relation does not chain. One child's own candidates are joined by that child. A line's row "
         "from an axis is that child's group score for exactly those members, else the highest score it gave "
         'a member, never their sum, which counts the same tests twice; a claim axis gives tanh((support - '
         "opposition) / 2) over the line's claims. The line's score is the axes' hypervolume * the "
         "organism's factor * the feature call's score: the last two are pure multiples, so an organism call "
         'alone earns nothing. Fixed numbers, inside scoring code: the divisor 2.0, the one the checking '
         "child's own sheet uses; OrthoDB, eggNOG and PIRSF decide nothing until measured, because on the "
         'case checked (CspA and CspC) they joined what the other sources keep apart.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "how one child's score rows are made before they come up: a graded sheet per tool run, a "
               'subscoring sheet per kind of test, and a weighted scoring sheet'),
              ('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               "the offset product a line's axis rows are merged by, with worked numbers, and why an axis "
               'with nothing yet erases nothing'),
              ('episodes/lessons/gene_annotation/claims_made_by_children_and_placed_by_code.py',
               "where the claim axis's rows come from: claims made in one child, put on their annotation's "
               "line by the parent's code and checked by another child"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/joining_names_counts_by_its_best_reading.py',
               'the joining this sheet leaves to each child: names one child sorted together read as one '
               "function, each member's measurement taken as its group's, and why that child's credit takes "
               'the highest reading'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the whole path from a raw result to the score rows this sheet merges: a grader that states '
               'facts, a subscoring sheet per kind that judges them on one scale, a scoring sheet that adds '
               'the kinds, and why a score of unknown status is left out and never written as 0'))}
