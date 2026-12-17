LESSON = {'topic': 'Raising Rejection for an answer that cannot be used, and reading what it carries',
 'use_when': "an Episode's own check of a model's answer finds it unusable, or a go must catch a refused "
             'answer and say why',
 'files': ('task.py',),
 'says': 'Rejection(code, where, detail) is a ValueError that says what was wrong with an answer and where: '
         "code is a short name such as 'missing_part', where names the piece, and detail says what the "
         'answer should have been. Raise it from a then= check given to form_and_check, for a rule a kind '
         'cannot say. ask_model fills in rejected, the text the model gave, before it propagates, so a go '
         'that catches it as except Rejection as rejection has rejection.rejected, rejection.code, '
         'rejection.where and rejection.detail to hand to the next go. Nothing asks again on its own; '
         "whether to ask again is the task's choice from the next go's summary. The fuller lesson is that of "
         'ask_model, with form_and_check and Rejection.',
 'shows': 'from function_library.model_asking.model_asking import Rejection\n'
          '\n'
          'try:\n'
          '    raise Rejection("outside", "path", "a path stays inside work/")\n'
          'except Rejection as rejection:\n'
          '    assert (rejection.code, rejection.where) == ("outside", "path")\n'
          '    assert rejection.detail == "a path stays inside work/"\n'
          '    assert rejection.rejected == ""\n'
          '    assert isinstance(rejection, ValueError)',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/model_asking/ask_model/asking_with_a_form_and_a_check.py',
               'how a go catches the Rejection and returns what was refused and why, and how the summary '
               'shows it to the next go'),
              ('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               'whether the go whose answer was refused counts for the stop rule, and why it is not marked '
               'nothing_done'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'what a then= check may refuse: only an answer that cannot run, naming what can, and never a '
               'choice that can run, since a check that refuses such a choice is a gate'))}
