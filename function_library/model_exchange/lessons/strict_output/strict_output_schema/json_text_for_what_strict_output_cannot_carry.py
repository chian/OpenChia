LESSON = {'topic': "What strict_output_schema sends as JSON text: composed tool arguments, a child's assignment, and "
          'open records',
 'use_when': 'a model must hand over an object whose schema strict structured output cannot carry as it is: '
             "tool arguments with alternatives or conditions, a commission's assignment, or a record with no "
             'fixed fields',
 'files': ('task.py',),
 'says': 'Three kinds of value are sent as a string that the model fills with JSON, each with a description '
         'that holds the original schema the decoded object is checked against: the arguments of a tool '
         "branch (an object whose 'kind' is const 'tool') when their schema anywhere uses allOf, anyOf, "
         'oneOf, a $ref, if/then/else, dependentRequired, dependentSchemas or maxProperties; the assignment '
         "of a branch whose 'kind' is const 'episode_child', when it is an object or composed; and, with "
         'open_records_as_text=True, an open record: an object that declares no properties, is not closed by '
         'additionalProperties false and is not composed. Tool arguments made only of plain fields are not '
         "sent as text; they are translated like any other object, optional fields as 'it or null'.\n"
         '\n'
         "The text keeps an omitted field and an explicit null apart, which the 'it or null' members cannot: "
         'the descriptions ask the model to preserve both, and decode_strict_output keeps every value of '
         'decoded arguments and assignments as given, nulls included. With open_records_as_text=False an '
         'open record is sent as an object with no properties; valid_answer and filled_form send open '
         'records as text. A tool branch that declares x-argument-transport raises '
         'ValueError(argument_transport_error): this transport carries arguments no other way, and each '
         'caller names its own error text.',
 'shows': 'import json\n'
          '\n'
          'from function_library.model_exchange.strict_output import decode_strict_output, '
          'strict_output_schema\n'
          '\n'
          'TRANSPORT = {"open_records_as_text": True, "argument_transport_error": '
          '"tool_argument_transport_unsupported"}\n'
          'arguments = {"type": "object", "additionalProperties": False, "required": ["query"],\n'
          '             "properties": {"query": {"type": "string"}, "limit": {"anyOf": [{"type": "integer"}, '
          '{"type": "null"}]}}}\n'
          'tool = {"type": "object", "additionalProperties": False, "required": ["kind", "tool", '
          '"arguments"],\n'
          '        "properties": {"kind": {"const": "tool"}, "tool": {"const": "search"}, "arguments": '
          'arguments}}\n'
          'child = {"type": "object", "additionalProperties": False, "required": ["kind", "slot"],\n'
          '         "properties": {"kind": {"const": "child"}, "slot": {"const": "reader"}, "extra": '
          '{"type": "object"}}}\n'
          'schema = {"type": "object", "additionalProperties": False, "required": ["selection"],\n'
          '          "properties": {"selection": {"anyOf": [tool, child]}}}\n'
          'sent_tool, sent_child = strict_output_schema(schema, '
          '**TRANSPORT)["properties"]["selection"]["anyOf"]\n'
          'assert sent_tool["properties"]["arguments"]["type"] == "string"\n'
          'assert sent_child["properties"]["extra"]["anyOf"][0]["type"] == "string"\n'
          'reply = {"selection": {"kind": "tool", "tool": "search", "arguments": json.dumps({"query": "x", '
          '"limit": None})}}\n'
          'assert decode_strict_output(reply, schema, **TRANSPORT)["selection"]["arguments"] == {"query": '
          '"x", "limit": None}\n'
          'try:\n'
          '    strict_output_schema({**tool, "x-argument-transport": "file"}, **TRANSPORT)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "tool_argument_transport_unsupported"\n'
          'else:\n'
          '    raise AssertionError("refused")',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/strict_output/strict_output_schema/the_strict_form_of_an_answer_schema.py',
               "the rest of the translation: optional fields as 'it or null', a const as a one-value enum, "
               'the fixed order of fields, and the two settings that must always be given'),
              ('model_exchange/lessons/strict_output/decode_strict_output/the_answer_back_in_the_original_shape.py',
               'how each text is read back into an object with every value kept, nulls included, and what is '
               'raised when it is not a JSON object'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'the strict read that turns such a text into data, refusing a repeated key or an infinite '
               'number, and what its refusal keeps'))}
