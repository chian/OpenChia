LESSON = {'topic': 'Grader per run, a reader per kind of sheet that puts it on one scale, one scoring sheet: every '
          'tool run graded by code on the go that made it and counted at once',
 'use_when': 'several tools each give their own kind of output about the same question and their results '
             'must be put on one scale and merged by code, with no model judging a result and nothing '
             'waiting to be handed in before it earns',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'says': 'Each tool is one library function that runs the program, grades its output and keeps the grading, '
         'in the one unit the model chose; the credit is read from the scoring sheet in the same go. What '
         'must be graded to earn credit is graded automatically, so no model step stands between a result '
         "and its being counted. The grader states the facts of the program's own output per taxon, with no "
         'threshold and no judgement (lineage names that do not resolve to NCBI taxon ids are reported '
         "unresolved, never guessed); kept beside the run's source, it is the run's graded sheet. The "
         "subscoring is each tool's reader, which turns a graded sheet into bits that sum to at most 1, and "
         "the sheet's weight, one over its typical strong value, so that a strong result of any tool counts "
         "about 1; the scoring sheet (taxon_candidates) sums the weighted bits on each candidate's lineage. "
         'One sheet then serves the credit, the answer and the parent. The weighting rightly makes one '
         'strong VITAP result worth about seven times a faint Kraken 2 result. A sheet with no stated weight '
         'raises, so a new index or database is not scored until its typical strong value is stated.',
 'leads_to': (('grading/lessons/genomad_grader/grade_genomad_classification/a_classifier_run_graded_into_facts_per_taxon_on_one_taxonomy.py',
               "the grader step in full: what the three classifier graders keep of each tool's tables, how "
               'names become ids of one taxonomy, and how a name that does not resolve stays visible'),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               'the subscoring step in full: how each reader turns a graded sheet into bits of at most 1 '
               "(k-mer shares, geNomad's scores, VITAP's lineage scores) and how each sheet's weight was "
               'derived'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               "the scoring sheet in full: weighted bits summed along each candidate's lineage, and claims "
               'that add to candidates or wait'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the same three steps stated for any kinds of evidence: where thresholds and judgements '
               'belong, and when a pure multiple is right in place of adding the kinds'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'the pathway this grading on the go that made the run is one case of: why grading is a reflex '
               "of code joined to the step that brings the result, and when it moves to the parent's next go "
               'because no one step holds everything the grader reads'))}
