LESSON = {'topic': 'The result is fetched, named, graded and kept by code in the one go that extracts it: this '
          "Episode is the grader layer, and the parent's subscoring and scoring sheets read what it keeps",
 'use_when': 'a child runs a job whose result must be graded before anyone can score or credit it, and the '
             "grading, the lookups it needs and the records the parent's scoring reads should all happen "
             'automatically in the step that fetches the result',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'says': 'Extract is one action and one go, and no model decides whether any part of it runs: once a status '
         'shows the job finished, the extract unit fetches the report, grades it, keeps it and settles what '
         'it bears on, and the credit counts the graded result with no further call. Inside it: the report '
         "is graded once bare, to order the hits by the value the parent's credit reads of each; the hits "
         "are named through the service's data API in that order, a batch at a time, until a batch admits no "
         "new answer and moves no candidate's score by more than 0.01 (stopped settled) or every hit is "
         'named; the report is graded again with those names as reference metadata and refused if it is of '
         'another query or database; and code keeps the grading artifact, a source over the report, the '
         "search row that enters it into the parent's evidence sheet, one reference record per hit and one "
         'comparison observation per alignment, with the report, the names and the grading labelled as data '
         'products. A hit never asked about is counted as not asked, apart from a hit asked about whose name '
         'is missing. How many hits to name is not a cutoff: it depends on how mixed the answers are near '
         "the top, so it is decided by that rule from the data and is no one's choice. The same go then "
         "keeps the hits' taxon claims for the organism side and settles the parent's annotations: one model "
         'call sorts the candidate names by the function they mean, and claims are written for the two '
         'leading annotations; a model is asked inside the step, but whether the step runs is asked of no '
         'one. A fetch or grading that fails returns its failure and nothing is settled. This is the first '
         'layer of the grader, subscoring sheet, scoring sheet structure: this Episode fills one graded '
         "sheet for one job and judges nothing; the parent's credit turns the kept observations into one "
         "value per candidate (the hit list's claim value), its database-search subscoring sheet sums those, "
         "and its scoring sheet weighs that sheet with the others into each candidate's score. A grader "
         'extracts information about the experiment, a subscoring sheet makes the judgement of how good it '
         'is for each answer, and a scoring sheet weighs the kinds together; all three are code. What the '
         'child hands up of the sheet is its controlled identification features (counts, the smallest '
         "E-value, one row per function), never the sheet's text.",
 'leads_to': (('tools/lessons/bvbrc_blast_search/fetch_and_grade_search/what_it_gives_and_when.py',
               'the one library call that fetches, names, grades twice and keeps, with what it refuses and '
               'the counts of what it could not do'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_hit_list_claim_valued_by_its_top_hit_run_and_taxa.py',
               "how the parent's credit turns the observations kept here into one value per candidate"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               "how the parent's subscoring sheets sum those values by kind of test and its scoring sheet "
               "weighs the kinds into each candidate's score"),
              ('tools/lessons/annotation_settling/settle_annotations/settling_after_a_unit_changed_the_candidates.py',
               'the settling that ends the extract: when the one model call joins candidate names and which '
               'annotations get claims'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the rule this extract follows and its other case: grading in the step that brings the result '
               'when one step holds all the grader reads, grading in the parent on its next go when it does '
               'not, and how the stop rule is kept out of any gap between'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "what becomes of the taxon claims this go keeps: the root scores them on the organism's sheet "
               'with no commission of the organism head, and how the claims made for the two leading '
               'annotations are offered to other heads to check'))}
