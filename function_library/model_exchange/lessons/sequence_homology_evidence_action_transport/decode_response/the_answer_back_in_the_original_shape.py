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
         'It undoes the representation only and chooses nothing. In the sequence homology evidence, organism '
         'identification and feature calling Episodes, which import this copy, action checks the decoded '
         'answer against the original schema with form_problems; an answer that does not fit, or whose JSON '
         'text does not parse (ModelOutputError, which those Episodes turn into the row '
         "'answer_does_not_parse'), goes back to the model through the validity fix for the same command in "
         'a valid form.',
 'shows': 'from function_library.model_exchange.sequence_homology_evidence_action_transport import '
          'decode_response\n'
          '\n'
          "run = {'type': 'object', 'required': ['kind', 'tool'], 'properties': {\n"
          "    'kind': {'const': 'tool'}, 'tool': {'type': 'string'}, 'note': {'type': 'string'}}}\n"
          "child = {'type': 'object', 'required': ['kind', 'assignment'], 'properties': {\n"
          "    'kind': {'const': 'episode_child'}, 'assignment': {'type': 'object'}}}\n"
          "schema = {'anyOf': [run, child]}\n"
          "assert decode_response({'selection': {'kind': 'tool', 'tool': 'blastp', 'note': None}}, schema) "
          '== \\\n'
          "    {'kind': 'tool', 'tool': 'blastp'}\n"
          'assert decode_response({\'selection\': {\'kind\': \'episode_child\', \'assignment\': \'{"q": "x", '
          '"r": null}\'}},\n'
          "                       schema) == {'kind': 'episode_child', 'assignment': {'q': 'x', 'r': "
          'None}}\n',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/sequence_homology_evidence_action_transport/generation_schema/the_strict_form_of_a_decision_schema.py',
               "how the strict form this undoes is made: which fields are sent as 'it or null', which travel "
               "as JSON text, and the 'selection' wrapper around a top-level anyOf"),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'how action brings this decoding to the validity fix: the decoding done inside the problems '
               "function, where a reply that does not parse becomes the row 'answer_does_not_parse' the "
               'model is asked to repair, and the answer decoded again once it fits'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'what ModelOutputError keeps when a JSON text does not parse, and why an Episode imports the '
               'error from the same copy its transport parses with'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the Episode design this decoding serves: a form rebuilt each go of only the steps that can '
               'run, every answer that fits run as given, a misshapen one repaired and never judged'))}
