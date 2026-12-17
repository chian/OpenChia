LESSON = {'topic': 'A parent that only decides: each go its model picks one commission, by number, from a list code '
          'rebuilds at every decision',
 'use_when': 'a parent chooses each go between children of very different kinds and costs, some commissioned '
             'on one item of a list that grows during the run, and the parent does no work itself with tools',
 'files': ('task.py',),
 'says': 'The parent only decides: it has no tools, and each go its model answers with one number from '
         '`choices`, which `action` turns into one commission. Every child that could still improve things '
         'is an option at every decision; nothing is forced, gated or offered once, and which step comes '
         'first is left to the credit and the forecasts (the model is told the choices are options, not '
         'stages). The list is rebuilt at every decision in a fixed order only so that a number names the '
         "same step in `decide` and in `action`. Which item to work on is the model's choice, so each item "
         'shows what that choice turns on: its type (what to do next), positions (gaps where something may '
         'be missing), score (how sure the type is) and strongest database hit (how likely an easy '
         'annotation is, fastest points first). An answer that does not fit the form is asked again for a '
         'valid form (`valid_answer`); what was chosen is never judged. No choice ends the Episode.',
 'leads_to': (('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               'the whole path of why every child stays offered: the order of the work comes from credit, '
               'and only steps that cannot run are left off'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'everything else the deciding model is shown beside the list of choices: counts for the many, '
               'every line a choice names, and what was already sent'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'how an answer that does not fit the form is repaired without reopening the choice'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'the other shape of a parent that only decides: two kinds of child whose options are open '
               'text, where code refuses only an answer it cannot carry out'),
              ('episodes/lessons/answer_question/never_ended_by_a_done_choice_a_count_of_goes_or_a_file_that_exists.py',
               'why no choice on the list ends this parent and what ends it instead: its own estimator '
               'fitted to the record of credit, never a choice that says done, a count of goes or a file '
               'that exists'))}
