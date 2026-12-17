LESSON = {'topic': "The form the model fills is the grader's own input form, filled from credit.py, every value "
          "quoted and every quote checked by code on the same go; grading is the parent's next go, by code",
 'use_when': 'a model pulls values out of text for a grader written in code; deciding what the extraction '
             'form holds, where the call that fills it lives, how its values are checked, and who grades it '
             "and when, so that nothing must be submitted or graded by a model's choice",
 'files': ('credit.py', 'task.py'),
 'says': "The form the model fills for a named method is that method's grader input form, plus an identity "
         'block that says which experiment it is: the molecule tested as the passage names it, its partner, '
         "and the database identifier, organism, strain, residue range and mutations of each, the partner's "
         'role, conditions such as temperature, pH, buffer and tag, and the figure, table or section that '
         'reports it, only where the passage writes them for this experiment. The extraction takes exactly '
         'what the grader needs and nothing else, so the extractor is tied to the grader by the form itself. '
         'Each field is either stated, with its value, unit, a quote copied from the passage and a support '
         'word (direct, implied or about_something_else), or unavailable with a reason; nothing is guessed, '
         'and a yes or no is not worked out from other numbers. The model does not judge: a weakly supported '
         'field is still recorded, and the sheet side later lowers the degree it gives what that field '
         'supports, so weak evidence counts for less there instead of being dropped here.\n'
         'The call that fills the form sits in credit.py (fill_scoring_form), not inside the extraction '
         'tool, because filling the scoring form is the start of credit assignment; the tool in task.py '
         'calls it once per named method. A form that does not fit its schema goes back to the same model '
         'with what is invalid until it fits. Then code checks the content on the same go, before anything '
         'is held: every quote must occur exactly once in the passage, a name must lie inside its quote, an '
         'identity number must be written in its quote and fall in its range, the partner must differ from '
         'the target. An accepted form is held as one unchangeable, content-addressed record whose '
         "experiment reference is the method, the source and the passage's byte range. A refused form fails "
         'the go: the passage gives no record, not even for other methods named in it, and is not read '
         'again.\n'
         'The Episode grades and judges nothing, and no model chooses whether its records are graded. When '
         "they reach the page, the page's next go is its sheet update, run by code with no model asked. It "
         'groups the records of all its children into graders, one per experiment, merging records of the '
         'same source and method unless a stated identity conflicts, because what one experiment reports may '
         'be spread over several chunks and tables. Each grader is graded, converted and checked for '
         'relevance to the claim and for who was measured, and the subscoring rows, the main sheet, the '
         "claim's scores and the page's credit are updated in that one step. The grader holds what the paper "
         'reports of the experiment; the subscoring sheet makes the judgement of how good it is.',
 'leads_to': (('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               "How each kind's form is built field by field from its grader's record, what every field "
               'object holds, and how a new kind is added.'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'Every rule code checks before a filled form is held, the words of a refusal, and the bounds '
               'each kind adds to its quantities.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/records_kept_unchanged_and_regrouped_into_one_grader_per_experiment.py',
               'How the page decides which records describe one experiment: merged by default, split only on '
               'a stated identity that differs.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'What happens to the grader this form fills: a subscoring sheet that judges it on one scale, '
               'and a scoring sheet that adds the kinds so that a kind not measured erases nothing.'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               "Why grading is done by code and never by a model's choice, and why it sits on the parent's "
               'next go rather than in this Episode: no reading Episode holds every record of one '
               'experiment.'))}
