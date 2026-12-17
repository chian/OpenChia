LESSON = {'topic': "generation_schema: a decision schema or a form to fill, in the form a provider's strict "
          'structured output takes',
 'use_when': 'asking a model to choose one action, or to fill a form, by a JSON schema, when the model '
             "provider's strict structured output takes no const, no optional property and no composed "
             'argument schema',
 'files': ('task.py', 'credit.py'),
 'says': "generation_schema(schema) gives the form of a schema that a provider's strict structured output "
         'will take; the model answers in that form and decode_response turns the answer back into the shape '
         'of the original. Every property becomes required, and one the original left optional is sent as '
         "'it or null'; a const becomes a one-value enum (with type string or integer added to an enum that "
         'has none); uniqueItems, pattern, format, x-source and x-reference-namespace are dropped; a child '
         "Episode's assignment (a branch whose kind is 'episode_child'), and a tool's arguments whose schema "
         'uses composition (allOf, anyOf, oneOf, $ref, if/then/else, dependentRequired, dependentSchemas or '
         "maxProperties), are sent as JSON text with the original schema written into the field's "
         "description; a top-level anyOf is wrapped as {'selection': ...}. A tool branch that declares "
         'x-argument-transport raises ValueError. Objects are not closed and an open record (an object with '
         "no declared properties) is sent as it is; the library's strict_output_schema is the same "
         'translation with parameters, one of which sends such a record as JSON text.\n'
         '\n'
         'This copy is the one the literature Episodes of experimental activity evidence import (the '
         "literature, strategy, web search, page, table and chunk Episodes), and the leaf extraction's "
         'request that names the methods a text reports; the sequence homology evidence copy makes the same '
         'translation. It serves two uses there. A decision: decide sends '
         'generation_schema(selection_schema(...)), and action passes the answer through the validity fix '
         "(valid_answer) and decodes it with decode_response. A form to fill: the chunk Episode's credit.py "
         "has the model fill a method's scoring form through filled_form with "
         "generation_schema(answer_schema(...)), and the chunk's action sends the method naming's form "
         'through valid_answer. Nothing here judges what is chosen or written.\n'
         '\n'
         "The fixed order is not a decision of an Episode: in each object 'kind', 'type', 'view', 'tool', "
         "'role' and 'selection' are listed first, and a form that holds terms, source subjects, hypotheses, "
         'assessments and annotation updates lists its fields in the order terms, source subjects, contexts, '
         'observations, hypotheses, assessments, interpretation accounts, annotation updates. The order sets '
         'which fields the model writes first and chooses none of their values.',
 'shows': 'from function_library.model_exchange.experimental_activity_evidence_action_transport import '
          'generation_schema\n'
          '\n'
          "method = {'type': 'object', 'additionalProperties': False, 'required': ['methods'], 'properties': "
          '{\n'
          "    'methods': {'type': 'array', 'uniqueItems': True, 'items': {'type': 'string', 'enum': "
          "['assay']}},\n"
          "    'quote': {'type': 'string', 'format': 'quote'}}}\n"
          'sent = generation_schema(method)\n'
          "assert sent['required'] == ['methods', 'quote']\n"
          "assert 'uniqueItems' not in sent['properties']['methods']\n"
          "assert sent['properties']['quote'] == {'anyOf': [{'type': 'string'}, {'type': 'null'}]}\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/experimental_activity_evidence_action_transport/decode_response/the_answer_back_in_the_original_shape.py',
               "how the model's answer to this form is turned back into the original shape, branch by branch "
               'in an anyOf, before it is checked'),
              ('model_exchange/lessons/strict_output/strict_output_schema/the_strict_form_of_an_answer_schema.py',
               'the same translation with its differences made two parameters, the one valid_answer and '
               'filled_form send with every form and fix, which does not wrap a top-level union, so an '
               'Episode puts it under a property of its own'),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'the decision use step by step: how action hands the answer to this form to the validity fix '
               'before it becomes a tool call or a child commission'),
              ('model_exchange/lessons/validity_fix/filled_form/a_model_fills_a_form_that_code_reads.py',
               "the form-to-fill use: how filled_form asks the Episode's model for a form, checks it and "
               'asks again until it fits, so code only reads it'))}
