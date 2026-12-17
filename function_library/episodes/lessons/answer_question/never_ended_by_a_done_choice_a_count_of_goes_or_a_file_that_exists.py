LESSON = {'topic': 'Never built: an Episode ended by a choice that says it is done, by a count of goes, or because a '
          'file exists; it is ended by its own estimator fitted to its record of credit',
 'use_when': "deciding how an Episode's run comes to an end: whether to give the model a choice to finish, "
             'to cap the run at a number of goes or steps, or to end it once the answer file or output is '
             'written; what to build instead so the run ends when what it holds is certain enough and more '
             'goes are not expected to add',
 'files': ('yield_estimator.py', 'task.py', 'credit.py'),
 'says': 'Three ends are never built: a choice the model can take that says the work is done, a stop after a '
         'fixed number of goes, and a stop because the answer file or some output exists. Each takes the '
         "decision of when to stop away from the means that can learn it, the Episode's own estimator fitted "
         'to its record of credit, which ends the run when what is held is certain enough and more goes are '
         'not expected to add to it. A count of goes is the plainest case of a fixed number standing in for '
         'a decision the Episode should be learning to make.\n'
         '\n'
         'Why. A model saying done ends the run on its own say-so, while the record of what each go earned '
         'is the evidence of whether more goes will add; and a choice to end would only say again what the '
         'stop rule decides from those numbers. A count ends a run that is still earning and keeps going a '
         'run that stopped earning long ago: it reads nothing of what the goes brought. A file existing says '
         'nothing of whether what it holds is certain or could still improve: the answer file is written on '
         'the go after the first report and can get better for many goes after.\n'
         '\n'
         'The exception is only the one the rule on fixed numbers gives: a number written into a stop is '
         'fine where it is practical, as a tuned setting of the rule (the continuation cost, the window and '
         'streak, the price of a second) or a guard. Such settings set how eager the fit is to stop, and so '
         'how long runs go, and they act through what was earned; a number is wrong exactly where it says '
         'when to stop in place of the fit.\n'
         '\n'
         "What is built instead. The model's choices are only steps of work, and none of them ends the "
         "Episode (here think, or find with the goals to look for; the gene annotation root's instructions "
         'also tell its model that it cannot end the Episode, its controller does). Whatever must happen for '
         'credit to count is done by code, so a file written is a result the credit reads, never a signal to '
         'stop (here the answer file is written and judged by code on the go after a report is written). '
         'yield_estimator.py binds a stop fitted to the record of credit, go by go (the real time of a go is '
         'read only where the task names a time limit, and this one names none); the ready rules for a '
         'finish or a quality with a declared best stop when even the top of the forecast band for the next '
         'go is at or below the smallest gain worth a go, and here the stop is also held while a written '
         'report not yet handed in could add more than that. The number of goes that add nothing before a '
         "stop follows from the tuned cost and moves with what earlier goes earned (the find Episode's file "
         'works it out as about 16 equal goes from a cost of 0.02). A go on which nothing could happen is '
         'left out of the fit; a refused answer is a go spent and counts, so a run whose every answer is '
         'refused still ends by the rule. A parent whose steps take seconds to hours stops when no offered '
         "step's forecast is worth its expected seconds and no started work is owed. Where a leaf is given a "
         'list of things to read, it stops also when no item is left; a failed reading leaves its item on '
         'the list, so that is what is left to do, not a count of goes.',
 'seen_in': (('episodes/answer_question/task.py',
              'go and INSTRUCTIONS: the only choices are think and find (read_on while more of a long view '
              'is to come), no step ends the work; a report never handed in is written to the answer file '
              'and judged by code before anything is chosen; a refused answer returns as a go spent'),
             ('episodes/answer_question/yield_estimator.py',
              'bounded_quality(most=1.0, continuation_cost=0.016, uncertainty_alpha=0.05) fitted to the '
              'record; fit holds the stop while unhanded(record), what a written report not yet handed in '
              'could add, is above the cost: the file being written is never the end'),
             ('episodes/answer_question/credit.py',
              "credit: the best report handed in, by its points shown and the stand-in judge's score; this "
              'is what the stop reads, not whether the answer file exists'),
             ('episodes/answer_question/think/yield_estimator.py',
              'finite_target(target=1.0): the run ends on the go every point is accounted for, or short of '
              'it once goes stop adding; no count'),
             ('episodes/answer_question/find/yield_estimator.py',
              'bounded_quality(most=1.0, continuation_cost=0.02): the comment works out how many dry goes '
              'the cost allows, as a consequence of the setting, not a cap'),
             ('yield_estimators/stop_rules.py',
              'observations, spans and the completion fit: every go counted as one go unless the rule is '
              "given the task's time limit, a go marked nothing_done left out, the stop when the band's "
              "upper bound is at or below continuation_cost; open_search's run with nothing gained ends "
              'after about initial_expectation / score_resolution - 1 goes, a length that follows from its '
              'settings and moves with every gain'),
             ('episodes/gene_annotation/task.py',
              "INSTRUCTIONS: 'You cannot end this episode: its controller ends it when no step is worth its "
              "cost'"),
             ('episodes/gene_annotation/yield_estimator.py',
              'the forecast controller: each kind of step forecast on its own against its expected seconds '
              'at a price per second; an unknown forecast does not let it stop; nothing else ends the '
              'Episode'),
             ('yield_estimators/yield_control.py',
              'ForecastYieldController.observe: stop only when no offered row is worth its cost and '
              'must_continue (work started and owed) is false'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'the model never ends the Episode; a search left running is finished before it ends '
              '(resume_action)'),
             ('episodes/gene_annotation/organism_identification/task.py',
              "set_aside takes runs off the offer; when none is left the controller's own rule ends the "
              'Episode, still one stop'),
             ('literature/literature_leaf_list_stop.py',
              'ListBoundCompletionYieldController: the completion rule plus a stop when no item of the input '
              'list is left; an extraction with a refused form leaves its item on the list')),
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'which stop to bind in its place, picked from what credit counts and what one go is: a '
               'completion, a bounded quality, an accumulation or a forecast against seconds'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'the tuned number that rightly sits in a stop: how the cost of going on sets how many goes '
               'that add nothing a run makes, and how to choose it'),
              ('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               "this Episode's stop in full, with the one go a written report is held for so the run never "
               'ends before it is handed in'),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'why the answer file is written and judged by code, so that a file written is a result credit '
               'reads and nothing credit needs waits on a choice'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'how the choices are offered each go so that none of them ends the Episode, and how the stop '
               'rule reads the same offer'))}
