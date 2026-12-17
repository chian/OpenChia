LESSON = {'topic': 'Code that looks for particular words to decide whether an answer, a finding or a judgment counts '
          'is nearly always the wrong design: what counts is measured, or read by a model; exact words are '
          'matched where the task itself is about exact words, such as a quote copied from a text',
 'use_when': 'deciding how code tells whether an answer, a finding or a judgment counts: whether a passage '
             'is evidence for what is needed, whether a report covers a point, whether two points are the '
             'same, whether a paper is about the right subject, whether a judge would accept a file; tempted '
             'to look for keywords, phrases or a text pattern in what a model wrote; deciding when matching '
             'exact words is right, as for a quote copied from a text',
 'files': ('task.py', 'credit.py'),
 'says': 'Nearly always, code should not look for particular words (a keyword, a phrase, a pattern of text) '
         'in an answer, a finding or a judgment to decide whether it counts: whether a passage shows what is '
         'needed, whether a report makes a point, whether two points are one, whether an experiment was done '
         'on the protein asked about, whether a hidden judge would accept a file. What counts is decided by '
         "measuring or by a model's reading, and credit, which pays for progress, then pays for what was "
         'found rather than for the words it was said in.\n'
         '\n'
         'Why. What counts is what a text shows or what a thing is, and the same thing is said in many '
         'words, while the same words stand in text that is only on the subject and shows none of it. A list '
         'of words written in code decides that once, for every text and every task, and nothing the run '
         'meets corrects it: a finding said in other words earns nothing, and an Episode can earn by writing '
         'the words the code looks for. A model asked to read the text, or a measure of the thing itself, '
         'follows what is there, and its number can be shown, ranged and weighed.\n'
         '\n'
         'The exception: matching exact words makes sense where the task itself is about exact words, such '
         'as finding a quote in a text. The library has such cases, and in each the check is whether words '
         'were copied, never what they show. find keeps a finding only when its quote is words of the page '
         "it names, compared by letters and digits in order so that spacing, a line's hyphen, markdown "
         "marks, a ligature or a capital do not make the page's own words another text; two findings are the "
         "same evidence when the quoted words of one hold those of the other, in find's credit and in the "
         "root's; the literature reader holds a stated value only when its quote occurs once in the passage "
         'it read. Two other matches of exact text in the library decide nothing of what counts: think '
         "refuses a point given twice in the very same words, a check of the answer's form, and leaves the "
         "same point said differently to its model; and the report's citation marks [F#] are references its "
         'own form defines, read as such.\n'
         '\n'
         'Built instead. A model\'s reading: find\'s model gives each finding it keeps "bears", how much of '
         'what is needed the quoted words show, from 0 to 1 (1 when they show all of it directly, near 0 '
         "when they are on its subject and show none of it), and find's credit and the root's credit read "
         'that number. A stand-in judge: what a hidden judge will check is not something code can know, so a '
         'model writes it as yes-or-no questions and answers them of the file, and code only counts the yes. '
         'A measuring model: every search result and every part of a page is given, once, a probability that '
         'it could add to each need, which the deciding model chooses with. A measure of the thing: where '
         'the protein a paper used is identified, whether it is the one asked about is measured as the '
         "closeness of its sequence to the target's, a smooth number with no step, and a name that differs "
         "no longer excludes it. A grader on what the text states: the reader fills the grader's own form, "
         'each value with its quote and a support word the model gives (direct, implied or '
         'about_something_else), the grader in code works on the values, and a weakly supported value counts '
         'for less rather than being dropped.',
 'seen_in': (('episodes/answer_question/find/task.py',
              'INSTRUCTIONS and KEPT_FORM: the model gives "bears" for each finding, its reading of how much '
              'of the need the words show; _letters, _quoted and _where_it_parts: the exact-words check, '
              'kept to whether the quote is words of the page'),
             ('episodes/answer_question/find/credit.py',
              "credit: each paper counts at the best bears of its findings, the model's reading, never a "
              'word found in them; it sums over summary["distinct"], the findings told apart by their quoted '
              'words, the exception'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              'same, and the end of internal_summary: a finding is not new when its quoted words hold, or '
              'are held in, those of one the parent holds, and not distinct when they hold or are held in '
              'those of another new one'),
             ('episodes/answer_question/credit.py',
              'bearing and established: a point counts by the bears of a finding its section cites; _same: '
              'two findings are one evidence when one quote holds the other; JUDGE_HALF: the other half is '
              "the stand-in judge's score"),
             ('episodes/answer_question/task.py',
              "_hand_in: the report is judged by judge_file, a model's reading of the whole file against the "
              'whole statement, and no line of code looks for words in it'),
             ('episodes/answer_question/think/task.py',
              'OUTLINE_INSTRUCTIONS and INSTRUCTIONS: the same point said differently is given once by the '
              'model; _admit_for refuses only a point given twice in the very same words, a check of the '
              "answer's form; cited (think's credit.py) reads the [F#] marks the form defines"),
             ('judging/judging.py',
              'the module docstring: what a hidden judge will check is not something code can know, so a '
              'model writes yes-or-no questions and answers them, and code only tabulates the answers'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              'assess_search_results: every result measured once by the measuring model against the search '
              'goal, as the probability it can contribute to that goal, shown to the deciding model for its '
              'pick'),
             ('literature/search_result_assessment.py',
              'INSTRUCTIONS and CRITERIA: the question the measuring model answers of each result, possible '
              'contribution to the declared result, not general topical similarity'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'every part of the paper measured once against the needs of the claim; page_update runs the '
              "target match with the measured closeness of the paper's protein"),
             ('literature/literature_subject_closeness.py',
              "closeness_of_features: the paper's protein compared with the target by pairwise alignment, "
              'identity and both coverages in one smooth number, in place of comparing names'),
             ('literature/literature_target.py',
              'target_match: once the assayed protein is identified, the sequence decides and a name that '
              'differs no longer excludes; when it is not identified, the names still decide'),
             ('literature/literature_leaf_extraction.py',
              'keep_leaf_record: a stated value is held only when its quote occurs once in the passage, the '
              "exact-words check; the support word is the model's reading of how directly the words state "
              'it'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              "the model fills the grader's own form from the passage and judges nothing; what the "
              'experiment is worth is graded by code on the values')),
 'leads_to': (('episodes/lessons/answer_question/find/credit_by_papers_with_a_bounded_stop.py',
               "how the model's reading, bears, becomes find's credit: each paper once at its best finding, "
               'so the same quote found again earns nothing'),
              ('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               'the exception done well: a quote checked as words of the page by letters and digits in '
               "order, so spacing, marks or capitals do not refuse the page's own words"),
              ('judging/lessons/judging/judge_file/when_a_stand_in_judge_is_the_right_measure.py',
               "when what counts is a hidden judge's to decide, so a model's yes-or-no questions answered of "
               'the file are the measure, and when criteria counted from the work are the better one'),
              ('model_exchange/lessons/jev_client/JevDecisionClient/a_measuring_model_for_relevance_as_planning_evidence.py',
               'how relevance is measured by a classifying model as a probability for each candidate, given '
               'to the deciding model to choose with and never as a rule'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/the_form_filled_is_the_graders_input_checked_by_code.py',
               "the grader built on what the text states: the model fills the grader's own form with a quote "
               "and a support word for each value, code checks the quotes, and grading is code's on the next "
               'go'))}
