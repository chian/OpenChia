LESSON = {'topic': 'Asking the model once with a form and a check that agree, and what a go does with a refused '
          'answer',
 'use_when': 'a go of the task asks its model for its next step or for a reading of what a step returned',
 'files': ('task.py',),
 'with': ('form_and_check', 'Rejection'),
 'says': 'A task that asks the model uses ask_model, with a form and a check that agree. Write one '
         'description of the answer and get both from form_and_check, called in task.py and not bound in '
         'TOOLS: FORM, admit = form_and_check({...}). A rule no kind says (for example, that an answer of '
         'found comes with the thing found) is a function given as then=. The model service does not hold a '
         "model to the form, and a model answers as it is shown: so the task's words show, for each choice, "
         "one whole answer written out as JSON that the check admits. ask_model returns what the task's "
         'admit function accepted, or raises Rejection, caught in task.py as except Rejection as rejection: '
         'the go then returns what was refused and why, as {"rejected": {"gave": rejection.rejected, "why": '
         'rejection.detail}}, and internal_summary keeps the last "rejected", so the next go shows the model '
         'what was refused and why.',
 'leads_to': (('model_asking/lessons/model_asking/form_and_check/one_description_for_form_and_check.py',
               'the kinds a piece of the description can be, what admit leaves out and refuses, and when '
               'making the pair raises ValueError before anything is asked'),
              ('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               'why the go that returns rejected is not marked nothing_done, so that the stop rule counts it '
               'and a run whose every answer is refused still ends'),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               "which failure ask_model raises for what beside Rejection (a request too long, a firewall's "
               'page, a model out of reach), and the order in which a go catches the refusals and what it '
               'returns for each'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'an example Episode asking this way each go: its form offers think and find, and its check '
               'refuses a goal not shown and lists the goals that are'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the whole path this asking is one step of: the form offers only steps that can run, the '
               'check refuses only what cannot run and never judges a choice, and when a misshapen answer is '
               'repaired inside the go instead of refused as a go spent'))}
