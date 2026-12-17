LESSON = {'topic': 'decode_strict_output: a strict-output answer turned back into the shape of the original schema, '
          'checking nothing',
 'use_when': "reading a model's structured answer that was asked in a provider's strict form, before "
             "checking it against the Episode's own schema and making it into a command or reading a "
             "message's fields",
 'files': ('task.py',),
 'says': 'decode_strict_output(value, schema, open_records_as_text=..., argument_transport_error=...) takes '
         "the model's answer to strict_output_schema(schema, ...) and gives it back in the shape of the "
         'original schema; give it the same original schema and the same two settings. It removes a null '
         'only where the original made that property optional; a null in a required property stays, so the '
         'check that follows finds it. Text sent for tool arguments, an assignment or an open record is read '
         'back as a JSON object, keeping every value given there, nulls included; a text that is not a JSON '
         'object raises ModelOutputError. In an anyOf it decodes by the one branch whose one-value fields (a '
         "const or a one-value enum, such as 'kind' and 'tool') the answer carries; when no single branch is "
         'picked so, by the first branch the decoded answer fits; when none fits, it gives the answer back '
         'as it came, for the check to report.\n'
         '\n'
         'It undoes the representation only: it neither checks the answer nor chooses anything. Follow it '
         'with form_problems against the original schema, or hand the decoded answer to valid_answer, which '
         'checks it and asks for a valid form while it does not fit. valid_answer and filled_form call it on '
         'every reply they ask for.',
 'shows': 'from function_library.model_exchange.strict_output import decode_strict_output\n'
          '\n'
          'TRANSPORT = {"open_records_as_text": True, "argument_transport_error": '
          '"tool_argument_transport_unsupported"}\n'
          'search = {"type": "object", "additionalProperties": False, "required": ["kind", "query"],\n'
          '          "properties": {"kind": {"const": "search"}, "query": {"type": "string"}, "year": '
          '{"type": "integer"}}}\n'
          'page = {"type": "object", "additionalProperties": False, "required": ["kind", "result_id"],\n'
          '        "properties": {"kind": {"const": "page"}, "result_id": {"type": "string"}}}\n'
          'schema = {"type": "object", "additionalProperties": False, "required": ["selection"],\n'
          '          "properties": {"selection": {"anyOf": [search, page]}}}\n'
          'assert decode_strict_output({"selection": {"kind": "search", "query": "ParB", "year": None}}, '
          'schema, **TRANSPORT) == \\\n'
          '    {"selection": {"kind": "search", "query": "ParB"}}\n'
          'assert decode_strict_output({"selection": {"kind": "page", "result_id": None}}, schema, '
          '**TRANSPORT) == \\\n'
          '    {"selection": {"kind": "page", "result_id": None}}',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/strict_output/strict_output_schema/the_strict_form_of_an_answer_schema.py',
               'how the form this reads back is made, and why both must be given the same original schema '
               'and the same two settings'),
              ('model_exchange/lessons/strict_output/strict_output_schema/json_text_for_what_strict_output_cannot_carry.py',
               'which fields come back as JSON text, and why that text keeps an omitted field apart from an '
               'explicit null'),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'the two ways an action uses this decoding before the validity fix: decoded first with None '
               'after a failed parse, or decoded inside the problems function'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               'the strict read a JSON text goes through here, and what its refusal ModelOutputError keeps '
               'of the text and the fault'))}
