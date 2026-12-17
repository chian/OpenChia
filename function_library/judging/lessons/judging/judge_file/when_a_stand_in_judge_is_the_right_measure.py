LESSON = {'topic': 'When a stand-in judge is the right measure of a handed-in file, and when it is not',
 'use_when': 'a task says what file to hand in and in what form but nothing of how its content is scored, '
             'and the Episode needs a measure of that content that can move; or a designer must choose '
             'between a model judging the work and criteria counted from the work',
 'files': ('task.py', 'credit.py', 'episode.py'),
 'says': 'judge_file measures the content of a handed-in file when the one who scores it is hidden and what '
         'it checks cannot be known by code: a model, asked by code, writes what that judge would check as '
         'yes-or-no questions and answers them of the file, and code only counts the answers. The '
         'circumstance is a statement that says what to hand in and nothing of how its content is scored. '
         'There, measures named only from what the statement states with a number (how many rows, how many '
         'columns, a valid form) stand at their target with the first draft, and a stop rule then ends the '
         'run with nothing of the content established. On such a task the measure is the expected accuracy '
         'of the content: that is not a limit of the measure, it is the task. Code does not decide what to '
         "measure; it sets up a model that decides it, so the questions are the stand-in's, never written "
         'into code. It is not the measure where the criteria the work must meet can be counted from the '
         "work itself, as how well a table's columns hang together can: there the judge is not reliable and "
         'the scoring criteria are, so measure those criteria from the work instead. Nor is it the measure '
         'where the task returns a truth during the work: enter that truth. A measure is given to the '
         'stand-in judge only when its truth is with a judge the run never meets. The judge argument says '
         'who or what scores the work and against what (who), the file it reads (file), whether the '
         'statement says how the work is scored (said, "stated") or it is read from the statement '
         '("inferred"), and the statement\'s words it comes from (quoted_from_task); the stand-in is shown '
         'those words as how the work is scored when said is "stated", and as what the reading is inferred '
         "from otherwise. Call it by code, not by a model's choice: once the judge is named, calling it is "
         'automatic, since the credit of the Episode whose work is judged must be built outside that '
         'Episode. An Episode that holds a measure for the judge reads the file at the end of every go, '
         "whatever was chosen, and calls judge_file when the content's hash differs from the content last "
         'asked about. The answer_question example calls it inside its hand-in step, which its own code runs '
         "on the go after a report is written, and keeps each report's reading by its text so the same "
         'report is not judged twice.',
 'leads_to': (('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'how the call is made once it is chosen: what it returns the first time and later, the '
               'versions kept for the run, and a failure returned rather than raised'),
              ('judging/lessons/judging/sheet_of/what_the_stand_in_judges_value_assumes.py',
               "how far a stand-in's value can be trusted against a score the task returns: why it runs high "
               'and is less certain than its range says'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'the design for the other circumstance, where what the work must meet is measured from the '
               "work itself: each part's score multiplied by a measure of how it agrees with the rest"),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'why judging is a step of code and never a choice of the model, and where it goes: in the '
               "step that makes the result, or in the parent's next go"),
              ('episodes/lessons/answer_question/find/never_code_that_looks_for_words_to_decide_what_counts.py',
               'why code that looks for particular words cannot decide what counts, and what is built in its '
               "place beside a stand-in judge: a model's reading, a measuring model, a measure of the thing "
               'itself, or a grader on what a text states'))}
