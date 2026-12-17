LESSON = {'topic': "strict_output_schema: any answer schema in the form a provider's strict structured output takes, "
          'set by two parameters',
 'use_when': 'asking a model for an answer that must fit a JSON schema (a decision, a message form, a form a '
             'credit or grader reads) through a model provider whose strict structured output requires every '
             'property and takes no const',
 'files': ('task.py', 'messages/msg_to_child.py', 'credit.py'),
 'says': 'strict_output_schema(schema, open_records_as_text=..., argument_transport_error=...) gives the '
         'schema to send with the request; the original is left as it was and stays the schema the answer is '
         'checked against. Strict output requires every property and has no const, so in every object each '
         "property the original left optional is sent as 'it or null' and all properties are listed as "
         'required; a const becomes a one-value enum, and an enum with no type gets type string or integer '
         'when all its values are of that kind. uniqueItems, pattern, format, x-source and '
         'x-reference-namespace are left out of what is sent. They are not lost: the answer is decoded with '
         'decode_strict_output and checked against the original schema (form_problems), so a repeated item '
         'in a uniqueItems list is found there and goes to the validity fix.\n'
         '\n'
         'Use the three together, always with the same original schema and the same two settings: '
         'strict_output_schema to send, decode_strict_output to read back, form_problems to check. '
         'valid_answer and filled_form do all three for every form and every fix they ask for; an Episode '
         'calls strict_output_schema itself in decide, for the schema it sends with its ModelRequest. It is '
         'the same translation as the per-Episode generation_schema copies, with the differences made '
         'parameters; unlike them it does not wrap a schema whose top is an anyOf, so a decision that '
         'chooses among kinds puts its union under one required property itself (the decisions here put it '
         "under 'selection').\n"
         '\n'
         'The order of the fields sent is fixed in code and chooses no value, so no decision of an Episode '
         "turns on it: in each object 'kind', 'type', 'view', 'tool', 'role' and 'selection' are sent first "
         'when present, so a reply opens with what kind of answer it is, and an object that holds terms, '
         'source_subjects, hypotheses, assessments and annotation_updates sends its interpretation fields '
         'first in the order terms, source_subjects, contexts, observations, hypotheses, assessments, '
         'interpretation_accounts, annotation_updates; every other field follows as written. Both keyword '
         'arguments must be given: open_records_as_text a bool (TypeError otherwise) and '
         'argument_transport_error a non-empty text (ValueError otherwise).',
 'shows': 'from function_library.model_exchange.strict_output import decode_strict_output, '
          'strict_output_schema\n'
          'from function_library.model_exchange.validity_fix import form_problems\n'
          '\n'
          'TRANSPORT = {"open_records_as_text": True, "argument_transport_error": '
          '"tool_argument_transport_unsupported"}\n'
          'schema = {"type": "object", "additionalProperties": False, "required": ["kind", "ids"],\n'
          '          "properties": {"note": {"type": "string"}, "kind": {"const": "pick"},\n'
          '                         "ids": {"type": "array", "uniqueItems": True, "items": {"type": '
          '"integer"}}}}\n'
          'sent = strict_output_schema(schema, **TRANSPORT)\n'
          'assert list(sent["properties"]) == ["kind", "note", "ids"] == sent["required"]\n'
          'assert sent["properties"]["kind"] == {"enum": ["pick"], "type": "string"}\n'
          'assert sent["properties"]["note"] == {"anyOf": [{"type": "string"}, {"type": "null"}]}\n'
          'assert "uniqueItems" not in sent["properties"]["ids"]\n'
          'answer = decode_strict_output({"kind": "pick", "ids": [3, 3], "note": None}, schema, '
          '**TRANSPORT)\n'
          'assert answer == {"kind": "pick", "ids": [3, 3]}\n'
          'assert form_problems(answer, schema) == [{"at": ["ids"], "rule": "uniqueItems"}]',
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/strict_output/decode_strict_output/the_answer_back_in_the_original_shape.py',
               'the second of the three: reading the answer back into the original shape, a null kept in a '
               'required field so the check finds it'),
              ('model_exchange/lessons/strict_output/strict_output_schema/json_text_for_what_strict_output_cannot_carry.py',
               'which values are sent as JSON text and what open_records_as_text changes'),
              ('model_exchange/lessons/validity_fix/form_problems/where_an_answer_does_not_fit_its_schema.py',
               'the third of the three: the rows of where the decoded answer breaks the original schema, the '
               'uniqueItems, pattern and format left out of the sent form included'),
              ('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'how an action whose decision was asked in this form hands the reply to the validity fix, '
               'decoded first or checked in the form it was sent'))}
