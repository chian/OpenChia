LESSON = {'topic': "generation_schema: an Episode's decision schema in the form a provider's strict structured output "
          'takes',
 'use_when': 'asking a model to choose one action (a tool run, a child Episode, a form to fill) by a JSON '
             "schema, when the model provider's strict structured output takes no const, no optional "
             'property and no composed argument schema',
 'files': ('task.py',),
 'says': "generation_schema(schema) gives the form of an Episode's decision schema that a provider's strict "
         'structured output will take; the model answers in that form and decode_response turns the answer '
         'back into the shape of the original. Every property becomes required, and one the original left '
         "optional is sent as 'it or null'; a const becomes a one-value enum (with type string or integer "
         'added to an enum that has none); uniqueItems, pattern, format, x-source and x-reference-namespace '
         "are dropped; a child Episode's assignment (a branch whose kind is 'episode_child'), and a tool's "
         'arguments whose schema uses composition (allOf, anyOf, oneOf, $ref, if/then/else, '
         'dependentRequired, dependentSchemas or maxProperties), are sent as JSON text with the original '
         "schema written into the field's description; a top-level anyOf is wrapped as {'selection': ...}. A "
         'tool branch that declares x-argument-transport raises ValueError: this transport carries no other '
         'way of sending arguments. Objects are not closed and an open record (an object with no declared '
         "properties) is sent as it is; the library's strict_output_schema is the same translation with "
         'parameters, one of which sends such a record as JSON text.\n'
         '\n'
         'This copy is the one the sequence homology evidence, organism identification and feature calling '
         'Episodes import; the experimental activity evidence copy makes the same translation. The pattern '
         'in each: decide sends generation_schema(selection_schema(...)) with the request; action passes the '
         'answer through the validity fix (valid_answer with the same generated form, and problems that '
         'decode the answer and check it against the original schema with form_problems), then decodes it '
         'with decode_response and turns it into a tool call or a child commission. Nothing here judges the '
         'choice.\n'
         '\n'
         "The fixed order is not a decision of an Episode: in each object 'kind', 'type', 'view', 'tool', "
         "'role' and 'selection' are listed first, and a form that holds terms, source subjects, hypotheses, "
         'assessments and annotation updates lists its fields in the order terms, source subjects, contexts, '
         'observations, hypotheses, assessments, interpretation accounts, annotation updates. The order sets '
         'which fields the model writes first and chooses none of their values.',
 'shows': 'from function_library.model_exchange.sequence_homology_evidence_action_transport import '
          'generation_schema\n'
          '\n'
          "run = {'type': 'object', 'additionalProperties': False, 'required': ['kind', 'tool'], "
          "'properties': {\n"
          "    'tool': {'type': 'string', 'enum': ['blastp']}, 'kind': {'const': 'tool'},\n"
          "    'note': {'type': 'string', 'pattern': '^a'}}}\n"
          "child = {'type': 'object', 'additionalProperties': False, 'required': ['kind', 'slot'], "
          "'properties': {\n"
          "    'kind': {'const': 'episode_child'}, 'slot': {'type': 'string', 'enum': ['search']}}}\n"
          "sent = generation_schema({'anyOf': [run, child]})\n"
          "branch = sent['properties']['selection']['anyOf'][0]\n"
          "assert sent['required'] == ['selection']\n"
          "assert branch['required'] == ['kind', 'tool', 'note']\n"
          "assert branch['properties']['kind'] == {'enum': ['tool'], 'type': 'string'}\n"
          "assert branch['properties']['note'] == {'anyOf': [{'type': 'string'}, {'type': 'null'}]}\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/sequence_homology_evidence_action_transport/decode_response/the_answer_back_in_the_original_shape.py',
               "how the model's answer to this form is turned back into the original shape, branch by branch "
               'in an anyOf, before it is checked'),
              ('model_exchange/lessons/strict_output/strict_output_schema/the_strict_form_of_an_answer_schema.py',
               'the same translation with its differences made two parameters, the one valid_answer and '
               'filled_form send with every form and fix, which does not wrap a top-level union, so an '
               'Episode puts it under a property of its own'),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'how action passes the answer to this form through the validity fix, with a problems function '
               'that decodes it and checks it against the original schema'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the Episode design this transport serves: a form rebuilt each go of only the steps that can '
               'run, every answer that fits run as given, a misshapen one repaired and never judged'))}
