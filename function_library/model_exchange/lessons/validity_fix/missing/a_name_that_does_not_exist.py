LESSON = {'topic': 'missing: the row for a value an answer names that does not exist, with the values that do',
 'use_when': 'an answer fits its schema but names a record, candidate, search or resource that is not there, '
             'and the model must be shown what it can name instead',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': "missing(at, value, existing) makes the row {'at': list(at), 'rule': 'names_what_does_not_exist', "
         "'named': value, 'choose_from': sorted(existing)}. Return such rows from the problems function "
         'given to valid_answer or filled_form, for what a form that fits its schema still cannot be made '
         'into a command with: a resource that is not bound, a handoff not held, a search that is not a held '
         'graded search of the query, a candidate not admitted from that search. The model is shown '
         'choose_from and repairs the name within the command it gave. Rows say only that the answer names '
         'what does not exist or cannot be; whether a command that can run is worth taking, is a repeat or '
         "comes in the wrong order is the Episode's own decision and is never a row. existing must be "
         'sortable: all texts or all numbers.',
 'shows': 'from function_library.model_exchange.validity_fix import missing\n'
          '\n'
          'held = ["search_2", "search_1"]\n'
          'assert missing(["search_ref"], "search_9", held) == {\n'
          '    "at": ["search_ref"], "rule": "names_what_does_not_exist", "named": "search_9", '
          '"choose_from": ["search_1", "search_2"]}',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'why a row may only say that a name does not exist or cannot be: a repair of the form, never '
               'a gate on a choice that can run'),
              ('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               'what must never become a row: a check that refuses a choice until something is done, forces '
               'a step or forbids an option, and what is built in its place'),
              ('model_exchange/lessons/validity_fix/form_problems/where_an_answer_does_not_fit_its_schema.py',
               'the schema rows checked before these, which must be empty before the problems function is '
               'asked'))}
