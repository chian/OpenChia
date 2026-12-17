LESSON = {'topic': 'form_problems: the rows of where an answer does not fit its JSON schema, empty when it fits',
 'use_when': "checking a model's decoded answer, message form or filled form against the schema it was asked "
             'with, to say exactly what must be repaired',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': 'form_problems(answer, schema) checks answer against schema (JSON Schema draft 2020-12) and returns '
         "one row per fault, {'at': the path in the answer as texts, 'rule': the schema keyword it breaks}, "
         'sorted by path and then keyword, so the same answer always gives the same rows; an empty list when '
         "it fits. A row names the place and the keyword only, not the validator's message. It is the form "
         "half of the validity fix: valid_answer and filled_form call it first and ask the task's own "
         "problems function only once the form fits. An action that sends the fix the provider's strict form "
         'calls it inside its own problems function, on the answer decoded against the original schema, so '
         'that what the strict form left out (uniqueItems, pattern, format) is checked too.',
 'shows': 'from function_library.model_exchange.validity_fix import form_problems\n'
          '\n'
          'schema = {"type": "object", "additionalProperties": False, "required": ["tool"],\n'
          '          "properties": {"tool": {"const": "search"}, "ids": {"type": "array", "uniqueItems": '
          'True}}}\n'
          'assert form_problems({"tool": "search", "ids": [1, 2]}, schema) == []\n'
          'assert form_problems({"tool": "fetch", "ids": [1, 1], "extra": 0}, schema) == [\n'
          '    {"at": [], "rule": "additionalProperties"}, {"at": ["ids"], "rule": "uniqueItems"}, {"at": '
          '["tool"], "rule": "const"}]',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/validity_fix/missing/a_name_that_does_not_exist.py',
               "the task's own rows, asked for only once the form fits: a name that does not exist, with "
               'what can be named instead'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'what the rows are for: the model asked for the same command in a valid form until none are '
               'left, and never a judgement of the choice'),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'where an action calls this inside its own problems function, on the answer decoded against '
               'the original schema'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'schema_failure_diagnostic, which says what is wrong inside the alternative the model chose '
               'where this check gives one anyOf row at the place of the union'))}
