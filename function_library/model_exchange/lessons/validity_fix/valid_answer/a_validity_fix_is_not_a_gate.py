LESSON = {'topic': 'valid_answer: repair a decision answer that cannot be made into a command, and never judge the '
          'choice',
 'use_when': "an Episode's decision answer may come back misshapen or naming what does not exist, and must "
             'still become a command without reopening what the model chose',
 'files': ('task.py',),
 'says': "valid_answer(use, answer, schema, problems) returns the model's decision answer in a valid form. "
         'While the answer does not fit schema (form_problems) or, once it fits, problems(answer) gives '
         "rows, the Episode's own model is asked, under the routing name use ('decide' in every decision "
         'here), for the SAME command in a valid form: it is shown the answers it gave so far and the rows '
         'of what is invalid, and told to repair only what those rows name and not to choose a different '
         "action. The first answer that fits and has no rows is returned. Call it in task.py's action, "
         "between the model's answer and the ToolCall or ChildCall made from it; every Episode here whose "
         'task.py has an action function calls it there, down to a decision that chooses one number from an '
         'enum. The fix is made inside action because an action is a ToolCall or a ChildCall and nothing '
         'else, and an answer that becomes neither fails the run; an Episode whose go may come back with '
         'nothing run instead ends that go with the refused answer, a go spent that its stop rule counts '
         "(model_asking's Rejection).\n"
         '\n'
         'A fix for a bad answer is different from a decision gate. A validity fix is a fixing model call '
         'for an answer that cannot be a command at all: it does not fit the schema it was asked in, or it '
         'names what does not exist. It belongs in task.py, which should have a model call that makes sure '
         'commands are valid. A gate judges a choice that can run: whether it is worth its cost, a repeat, '
         "or in the wrong order. That is the model's decision and is never looked at here; an Episode's "
         'behaviour is changed through its credit, never by a gate. So problems returns only rows for what '
         'does not exist or cannot be (missing makes them), and the schema offers only what can run.\n'
         '\n'
         'It holds no fixed number: there is no limit on the number of fix requests, and it asks until the '
         'answer fits.',
 'leads_to': (('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               'the other design, for a go that may come back with nothing run: the refused answer ends the '
               'go and the stop rule counts it'),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               "how action hands the reply to valid_answer when the decision was asked in a provider's "
               'strict form, and what each fix request shows the model'),
              ('model_exchange/lessons/validity_fix/missing/a_name_that_does_not_exist.py',
               'how to write the rows problems returns for a name that does not exist, with the names the '
               'model can choose from instead'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the whole path this fix is one step of: an offer built each go of only the steps that can '
               'run, every fitting answer run as given, and the same offer priced for the stop rule'))}
