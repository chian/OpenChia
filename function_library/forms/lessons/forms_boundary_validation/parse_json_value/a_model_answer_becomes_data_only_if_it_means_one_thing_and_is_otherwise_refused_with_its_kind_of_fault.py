LESSON = {'topic': "Where a model's text becomes data: it is read only if it means one finite, unambiguous value, and "
          'otherwise refused by one error that keeps the whole text and names the kind of fault; a failed '
          'schema of many alternatives is described in a few bounded rows',
 'use_when': "turning text a model wrote (an answer, a tool's arguments, an assignment or a record carried "
             "as JSON text) into data that code acts on; deciding what a refusal of a model's answer holds "
             'and how the model is told what to repair; describing why an answer failed a schema built from '
             'many tagged alternatives without sending the whole schema back',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'with': ('ModelOutputError', 'parse_json_object', 'schema_failure_diagnostic'),
 'says': "The point: a model's text is turned into data by one strict function that either gives a value "
         'that means exactly one thing or raises one refusal, ModelOutputError, and nothing in between. The '
         'parse is code and the repair is a model call; the refusal repairs how the answer is written and '
         'never judges what was chosen.\n'
         '\n'
         "What is refused, each with its category in the error's diagnostic. parse_json_value(text) gives "
         'the one JSON value the text holds, of any kind (an object, an array, a bare number). It refuses '
         'text that is not a string (non_text_model_output); an object that repeats a key at any depth '
         '(duplicate_json_key, with the key); the tokens NaN, Infinity and -Infinity (nonfinite_json_number, '
         'with the token); a number with a fraction or exponent too large for a finite float, such as 1e999 '
         "(nonfinite_json_number); and text that is not JSON (malformed_json, with the parser's message, "
         "line, column and position, and the parser's error kept as the cause). These are exactly the places "
         "where Python's own json.loads reads quietly: it keeps the last of two repeated keys without a "
         'word, accepts NaN and Infinity, and turns 1e999 into infinity, and code downstream would act on '
         'that reading as if the model had meant it. parse_json_object(text) is the same read that also '
         'insists on an object (non_object_json, with the type received). The first fault found is the one '
         "raised. Not wrapped: a whole number of more than about 4300 digits raises Python's plain "
         'ValueError, and text nested deeply enough raises RecursionError.\n'
         '\n'
         'What the refusal holds. ModelOutputError is a ValueError (code that already catches ValueError '
         "catches it; code that wants only a model's bad text catches ModelOutputError) with raw_response, "
         'the text exactly as received, and diagnostic, a dictionary of the category, the message under why, '
         'and the details as data. Its docstring says the response and the diagnosis are kept available to '
         'the calling audit; the Episodes here catch it to have the answer repaired and take only that the '
         'answer was refused (the path below). Build the same shape for any reader at this boundary: one '
         'error type, a short name for each kind of fault, the input kept whole, details as fields so that '
         'whatever is shown or recorded is built from fields and not by parsing a message.\n'
         '\n'
         'The path through the Episodes. A strict provider form cannot hold a free-shaped object, so a form '
         "asks for such a field (an open record, a tool's arguments, a child's assignment) as JSON text, and "
         "the decoding of the answer (decode_strict_output, or a transport's decode_response) turns it back "
         'with parse_json_object so it can be checked against the original schema. The refusal is handed to '
         "the validity fix in one of two ways. In the experimental activity Episode's action, "
         'ModelOutputError from the decoding makes the answer None and valid_answer asks the model for the '
         'same command in a valid form. Elsewhere (organism identification, feature calling, sequence '
         "homology, the literature Episodes) the task's problems function catches it and returns the row "
         "{'at': [], 'rule': 'answer_does_not_parse'}, which the fix shows the model like any other row; a "
         'message to a child that carries constraints as JSON text checks them the same way (the row names '
         'the field and the rule json_object_text) and, once the form is accepted, parses them again to '
         'build the assignment, where the parse cannot fail. So the model is shown a row, not the '
         'diagnostic. A form that can hold the object directly does not need any of this: carry the field as '
         'an object and let the schema check it.\n'
         '\n'
         'Two copies, two classes. forms_boundary_validation.py and '
         'sequence_homology_evidence_boundary_validation.py hold the same code but each defines its own '
         'ModelOutputError, and an except clause catches only the class of the copy that raised. Each '
         'Episode here imports the error from the copy its transport parses with: the sequence homology '
         'transport and the Episodes on it (organism identification, feature calling, sequence homology) '
         'from the sequence homology copy; strict_output, the experimental activity transport and the '
         "Episodes on them from forms_boundary_validation. A designer keeps one copy in an Episode's support "
         'and imports both the parse and the error from it.\n'
         '\n'
         'A diagnosis small enough to send back. schema_failure_diagnostic(error), given a jsonschema '
         "validation error, returns {'code': 'schema_validation', 'issues': [...], 'more_issues': bool}: "
         'each issue the path and the keyword broken, and for the keywords that state a bound (type, '
         'pattern, format, enum, const, required, the minimum and maximum keywords, the length and '
         'item-count keywords, uniqueItems, additionalProperties) what was expected. Its reason, in its '
         "docstring: jsonschema's own message prints the whole anyOf schema, and for an action catalog that "
         'can be larger than the next model request may be. When the failure is an anyOf or oneOf, the '
         "answer's own tags choose the branch (every property of a branch that is a const, or an enum of one "
         'value, is present in the answer with that value); with exactly one match the issues are the faults '
         'inside that branch, otherwise the issue is the anyOf or oneOf itself. It is for the diagnosis '
         "only: admission is still decided against the whole schema. form_problems, which the Episodes' fix "
         'uses, gives for the same failure only one row with the rule anyOf at the place of the catalog; '
         'schema_failure_diagnostic is the function that says what is wrong inside the alternative the model '
         'chose: a designer takes it where the next model request should be told that, from a catalog too '
         'large to send back whole.\n'
         '\n'
         'Fixed numbers. The parse has none: it decides by what JSON and a finite float are. '
         'schema_failure_diagnostic cuts every string it reports at 160 characters and every list and object '
         'at eight items, reports at most eight issues and lets a ninth only set more_issues. They bound the '
         'size of what is reported; admission still uses the complete schema, so no decision of an Episode '
         'turns on them.',
 'shows': 'from jsonschema import Draft202012Validator\n'
          'from function_library.forms.forms_boundary_validation import (\n'
          '    ModelOutputError, parse_json_object, parse_json_value, schema_failure_diagnostic)\n'
          'from function_library.model_exchange.validity_fix import form_problems\n'
          '\n'
          "assert parse_json_value('[1, 2.5]') == [1, 2.5]\n"
          'assert parse_json_object(\'{"constraints": {"max_hits": 5}}\') == {"constraints": {"max_hits": '
          '5}}\n'
          'for text, category in ((\'{"a": 1, "a": 2}\', \'duplicate_json_key\'), (\'[NaN]\', '
          "'nonfinite_json_number'),\n"
          '                       (\'[1e999]\', \'nonfinite_json_number\'), (\'{"a":\', '
          "'malformed_json'),\n"
          "                       (None, 'non_text_model_output')):\n"
          '    try:\n'
          '        parse_json_value(text)\n'
          '    except ModelOutputError as error:\n'
          '        assert isinstance(error, ValueError) and error.raw_response == text\n'
          "        assert error.diagnostic['category'] == category\n"
          'try:\n'
          "    parse_json_object('[1, 2]')\n"
          'except ModelOutputError as error:\n'
          "    assert error.diagnostic == {'category': 'non_object_json', 'why': 'LLM output must be a JSON "
          "object',\n"
          "                                'received_type': 'list'}\n"
          '\n'
          "catalog = {'anyOf': [\n"
          "    {'type': 'object', 'required': ['kind', 'x'], 'properties': {'kind': {'const': 'a'}, 'x': "
          "{'type': 'integer'}}},\n"
          "    {'type': 'object', 'required': ['kind'], 'properties': {'kind': {'const': 'b'}}}]}\n"
          "answer = {'kind': 'a', 'x': 'text'}\n"
          "assert form_problems(answer, catalog) == [{'at': [], 'rule': 'anyOf'}]\n"
          'assert schema_failure_diagnostic(next(Draft202012Validator(catalog).iter_errors(answer))) == {\n'
          "    'code': 'schema_validation', 'more_issues': False,\n"
          "    'issues': [{'path': ['x'], 'rule': 'type', 'expected': 'integer'}]}",
 'runs': 'python',
 'seen_in': (('forms/forms_boundary_validation.py',
              'the four pieces: parse_json_value, parse_json_object, ModelOutputError and '
              'schema_failure_diagnostic'),
             ('forms/sequence_homology_evidence_boundary_validation.py',
              'the same code with a shorter docstring, and its own ModelOutputError class: an except naming '
              "the other copy's class does not catch what this one raises"),
             ('model_exchange/strict_output.py',
              "decode_strict_output parses an open record, a tool's arguments and an assignment that "
              'travelled as JSON text with parse_json_object'),
             ('model_exchange/experimental_activity_evidence_action_transport.py',
              'the same decoding, parsing with forms_boundary_validation'),
             ('model_exchange/sequence_homology_evidence_action_transport.py',
              'the same decoding, parsing with the sequence homology copy'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'action: ModelOutputError from the decoding makes the answer None, which valid_answer repairs'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              'the constraints text is checked with parse_json_object into the row json_object_text, then '
              'parsed again for the assignment'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/task.py',
              'problems: ModelOutputError becomes the row answer_does_not_parse'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/task.py',
              'the same row, then the check that the named search query is held'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'the same row; the error imported from the sequence homology copy, which its transport uses'),
             ('episodes/gene_annotation/feature_calling/task.py', 'the same row and the same copy'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'the same row and the same copy'),
             ('model_exchange/validity_fix.py',
              'form_problems and valid_answer: the rows the model is shown when it is asked to repair')),
 'leads_to': (('model_exchange/lessons/validity_fix/valid_answer/handing_the_answer_to_the_fix_in_action.py',
               'the two ways an action hands a refused answer to the fix'),
              ('model_exchange/lessons/validity_fix/form_problems/where_an_answer_does_not_fit_its_schema.py',
               'the rows the fix sends back, beside the finer diagnosis here'),
              ('model_exchange/lessons/strict_output/strict_output_schema/json_text_for_what_strict_output_cannot_carry.py',
               'why a field travels as JSON text at all'),
              ('readers/lessons/source_json/parse_json_value/json_from_outside_is_read_with_hooks_where_python_reads_quietly_and_each_hook_refuses_or_keeps.py',
               'the other choice at the same places: for a response kept as evidence, every member and every '
               'number token is kept as written instead of refused, so one value can be pointed at later'),
              ('forms/lessons/sequence_homology_evidence_communication/validate_form/a_report_is_admitted_by_a_closed_grammar_and_refused_with_a_code_and_the_place.py',
               'the other side of the boundary: a whole report admitted against a closed form, refused to '
               'its sender'))}
