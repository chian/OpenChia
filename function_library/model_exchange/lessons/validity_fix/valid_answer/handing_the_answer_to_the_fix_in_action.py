LESSON = {'topic': 'How an action hands its answer to valid_answer: decoded first, or checked in the form it was sent',
 'use_when': "writing the action of an Episode whose decision is asked in a provider's strict form, so that "
             'a reply that does not parse, does not fit, or names what does not exist is repaired before it '
             'runs',
 'files': ('task.py',),
 'says': 'Two ways are used. Decoded first: action decodes the reply with decode_strict_output against the '
         'original schema, passes None when that raises ModelOutputError, and calls valid_answer with the '
         'original schema; each fix is then sent in strict form and decoded back by valid_answer itself. '
         'When the first decoding raised, the model is shown None as its first answer; a fix reply whose '
         'JSON text (tool arguments, an assignment, an open record) does not parse raises ModelOutputError '
         'out of valid_answer. Checked in the form sent: action calls valid_answer with the strict form the '
         'decision was asked in, and a problems function that decodes the answer against the original '
         "schema, returns the row {'at': [], 'rule': 'answer_does_not_parse'} when decoding fails, and else "
         'returns form_problems of the decoded answer against the original schema (plus rows of missing for '
         'what it names that does not exist); action decodes the returned answer afterwards. There a reply '
         'that does not parse is a row to repair like any other.\n'
         '\n'
         'A fix request holds the fixed FIX_INSTRUCTIONS and two fields: your_answers, every answer given so '
         "far, the latest last, and invalid, the rows of the latest. It does not show the decision's context "
         "again. The Episode's model answers an identical request once per Episode; since the list of "
         'answers grows with every try, no fix request repeats an earlier one, and a model that gives the '
         'same bad answer twice is still asked anew. valid_answer takes an answer the decision already asked '
         'for; filled_form is the same fix for a form it asks for itself.',
 'leads_to': (('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'why the fix repairs only the form and never reopens the choice, and where a repair ends and '
               'a gate would begin'),
              ('model_exchange/lessons/strict_output/decode_strict_output/the_answer_back_in_the_original_shape.py',
               'how the reply is decoded back into the original shape, a null kept in a required field so '
               'the check finds it'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'what ModelOutputError holds, and why it must be imported from the copy the transport parses '
               "with, since an except clause catches only its own copy's class"),
              ('model_exchange/lessons/validity_fix/missing/a_name_that_does_not_exist.py',
               'the rows the problems function adds for what a fitting answer names that does not exist'))}
