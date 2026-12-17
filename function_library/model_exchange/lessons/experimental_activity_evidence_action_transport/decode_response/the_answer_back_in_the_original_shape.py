LESSON = {'topic': "decode_response: the model's strict-output answer turned back into the shape of the original "
          'schema',
 'use_when': "reading a model's structured answer that was asked in a provider's strict form, before "
             "checking it against the Episode's own schema and making it into a command",
 'files': ('task.py',),
 'says': "decode_response(value, schema) takes the model's answer to the form generation_schema(schema) made "
         "and gives it back in the shape of the original schema: it unwraps 'selection' when the original "
         'was a top-level anyOf, removes a null only where the original made the field optional (a null in a '
         'required field stays, so the check afterwards finds it), and parses the JSON text of a child '
         "Episode's assignment or a tool's composed arguments, keeping every value given there, nulls "
         'included. In an anyOf it decodes by the one branch whose one-value fields (a const or a one-value '
         'enum, such as kind) the answer matches; when no single branch matches so, by the first branch the '
         'decoded answer fits; and when none fits, it gives the answer back as it came, for the check to '
         'report.\n'
         '\n'
         'It undoes the representation only and chooses nothing. This copy is the one the literature '
         'Episodes of experimental activity evidence import (literature, strategy, web search, page and '
         "table) and the leaf extraction, which decodes the model's naming of the methods a text reports. "
         "The literature, strategy, web search, page and table Episodes' action checks the decoded answer "
         'against the original schema with form_problems; an answer that does not fit, or whose JSON text '
         'does not parse (ModelOutputError, a ValueError, which the literature, strategy, web search and '
         "page Episodes turn into the row 'answer_does_not_parse'), goes back to the model through the "
         "validity fix for the same command in a valid form. The chunk's action checks the method naming "
         'only against the generated form, and the leaf extraction decodes it without a further check.',
 'shows': 'from function_library.model_exchange.experimental_activity_evidence_action_transport import '
          'decode_response\n'
          '\n'
          "search = {'type': 'object', 'required': ['kind', 'query'], 'properties': {\n"
          "    'kind': {'const': 'search'}, 'query': {'type': 'string'}, 'year': {'type': 'integer'}}}\n"
          "page = {'type': 'object', 'required': ['kind', 'result_id'], 'properties': {\n"
          "    'kind': {'const': 'page'}, 'result_id': {'type': 'string'}}}\n"
          "schema = {'anyOf': [search, page]}\n"
          "assert decode_response({'selection': {'kind': 'search', 'query': 'ParB', 'year': None}}, schema) "
          '== \\\n'
          "    {'kind': 'search', 'query': 'ParB'}\n"
          "assert decode_response({'selection': {'kind': 'page', 'result_id': 'r1'}}, schema) == \\\n"
          "    {'kind': 'page', 'result_id': 'r1'}\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/experimental_activity_evidence_action_transport/generation_schema/the_strict_form_of_a_decision_or_scoring_form.py',
               "how the strict form this undoes is made: which fields are sent as 'it or null', which travel "
               "as JSON text, and the 'selection' wrapper around a top-level anyOf"),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'how action brings this decoding to the validity fix: the decoding done inside the problems '
               "function, where a reply that does not parse becomes the row 'answer_does_not_parse' the "
               'model is asked to repair, and the answer decoded again once it fits'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'what ModelOutputError keeps when a JSON text does not parse, and why an Episode imports the '
               'error from the same copy its transport parses with'))}
