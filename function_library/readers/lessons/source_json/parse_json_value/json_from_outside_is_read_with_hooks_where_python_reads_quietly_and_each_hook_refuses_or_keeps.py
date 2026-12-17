LESSON = {'topic': "JSON from outside is never read with Python's quiet reading: the same reader gets hooks at the "
          'places where it would drop or change something, and there it either refuses a repeated name, NaN, '
          'Infinity and an overflowing number with a named category (for values that must be trusted) or '
          'keeps every member and every number token as written (for a response kept as evidence)',
 'use_when': 'turning JSON text that came from a model, a service or an outside program into data that later '
             'steps act on or keep, when a repeated member name must not silently lose a value, when NaN, '
             'Infinity or a number too large or too small for a double must not enter as an ordinary number, '
             'when what could not be read has to be reported with its kind and not guessed at, and when '
             'deciding between refusing such text and keeping it exactly as it came so that one value of it '
             'can be pointed at later',
 'files': ('task.py',),
 'with': ('ModelOutputError',),
 'says': "Python's json.loads reads leniently where a trusted reading must not: of two members of one name "
         'it keeps the last without a word; it accepts NaN, Infinity and -Infinity, which JSON does not '
         'have; it turns 1e999 into infinity, a nonzero 1e-400 into 0.0, 2.50 into 2.5 and 1e3 into 1000.0. '
         'Both readers here are json.loads itself with its hooks set at those places (object_pairs_hook for '
         'members, parse_constant for NaN and Infinity, parse_float for a number with a point or an '
         'exponent, and in native_json parse_int as well), so nothing is parsed by hand. They differ in what '
         'the hook does there, and that is the choice a designer makes.\n'
         'Adjustment one, refuse (parse_json_value in readers/source_json.py). It takes text, reads one JSON '
         'value of any kind (it asks for no envelope; a caller that needs an object checks that itself) and '
         'gives back the plain Python value, or raises ModelOutputError. Each refusal has its own category '
         "in the error's diagnostic, beside the reason in words and where it is: duplicate_json_key (with "
         'the name, at any depth), nonfinite_json_number (NaN, Infinity, -Infinity, or a number with a point '
         'or an exponent whose double is infinite, with the token), malformed_json for text that is not JSON '
         "or is cut (with the parser's message, line, column and position), non_text_model_output for a "
         'value that is not text. ModelOutputError is a ValueError, so a caller that already catches '
         'ValueError catches it, and it carries raw_response, the whole text given, never cut or repaired; '
         'its docstring says why: the original response and the diagnosis are available to the calling '
         'audit. So a caller can tell the kinds apart by a field, not by reading a message, and nothing it '
         'was given is lost by refusing. This reader is for where the values are what matter and a lost or '
         'made-up value must not happen; it keeps no number text (2.50 becomes 2.5, -0 becomes 0, and a '
         'nonzero number whose double is zero becomes 0.0 without a refusal).\n'
         'Three things pass through it that a caller of outside text closes itself, as '
         'acquisition/string_acquisition.py does: a string holding a lone surrogate (an escape such as '
         '\\ud800) is returned as it is; text nested too deep raises RecursionError, and an integer of more '
         'than about 4300 digits a plain ValueError, neither a ModelOutputError. That caller decodes the '
         'bytes itself (invalid_native_utf8 when they are not UTF-8), reads the same text a second time with '
         'hooks that only check, to refuse a nonzero number that became zero (its comment: the shared strict '
         'parser rejects overflow but float() can silently turn a nonzero token into zero), walks the value '
         'with _plain, which writes every string as UTF-8 and refuses a value of any other Python type, and '
         'catches ModelOutputError together with ValueError, TypeError, UnicodeError, OverflowError and '
         'RecursionError, turning any of them into the state decode_failed with invalid_native_json while '
         'the response itself stays kept.\n'
         'Adjustment two, keep (readers/native_json.py). The hooks do not judge: every number becomes a '
         'token holding its text, and every object a list of name and value in the order written, so a name '
         'given twice is two members. Only NaN and Infinity are still refused, since they are not JSON. Then '
         '_analyse walks the tree once and gives back the plain value, a document, the issues, and whether '
         'the plain value falls short (its docstring: one reversible native representation, with exact token '
         "locations). _parse(raw) takes the bytes of a response and gives a state: 'json' with the plain "
         "value when it loses nothing, 'json_document' with the document (and no plain value) when it would. "
         "The document's nodes are object (members), array (items), number (its token), string, boolean and "
         "null, and every place has a locator: '/native_document', then '/members/<index>/value' and "
         "'/items/<index>', by position, so a repeated name is still reachable. What the refusing reader "
         'would refuse or change becomes a fact kept beside the response, not a refusal: '
         "native_duplicate_member at the later member's place, native_number_token_required at a number that "
         'does not come back to the same text. A number is held plainly only when writing it back gives its '
         'token: an integer of at most 16 characters without its sign, at most 9007199254740991 in size, '
         'that writes back unchanged (so -0 does not), or a finite float that json.dumps writes back as the '
         'token (so 2.50, 1e3, 1e999 and 1e-400 are kept as tokens, and 1.5 is plain). A longer integer '
         'token is never converted, so a very long one is kept as a token and raises nothing. The reason for '
         'the integer bound is in the comment of the same code in acquisition/ucsc_acquisition.py: larger '
         "integers remain exact tokens rather than relying on a consumer's floating-point integer precision, "
         'which changes the representation and never what data is kept. What it cannot read is a state and '
         'not a raised error: bytes that are not UTF-8 give decode_failed with invalid_native_utf8; text '
         'that is not JSON, is cut, holds NaN or Infinity, or nests so deep that the reading overflows gives '
         'invalid_native_json; a lone surrogate, or a nesting that reads but overflows the walk, gives '
         'invalid_native_unicode. In each case the tree, the plain value, the document and the issues are '
         'all empty: nothing half-read is handed on, and the text survives because the caller keeps the '
         'bytes (acquisition/ncbi_entrez_acquisition.py keeps native_text and the artifact of the bytes '
         'beside the document).\n'
         'Values that another parser already turned into Python (records of a text format read by a library) '
         'get the same document through _analyse(_from_plain(value)), so records of either kind are pointed '
         'at by one kind of locator and checked against one schema of nodes. _from_plain turns any dict, a '
         'dict subclass included, into members as they stand (its comment: without invoking a default '
         'factory or leaving an opaque mapping in the tree), a list into a list, and an int or float into a '
         'number whose token is what Python writes (2.5, 1e-07): a faithful picture of the parsed value, not '
         'of any outside text. A tuple, a set or an object of another type is left for _analyse to refuse '
         'with ValueError, and a NaN or infinite float raises ValueError from the writing of its token; the '
         'caller reports these as a response not parsed. The same pair builds a document for a JSON response '
         'when _parse gave a plain value but the caller wants a document always; when _parse gave the '
         'document, the issues it found are moved under the place where the document is kept.\n'
         'When to take which. Refuse where a value will be trusted and acted on and the refusal can be acted '
         'on in turn: model text that can be asked for again in a valid form, or a service response whose '
         'bad reading becomes a decode_failed state kept beside its bytes. Keep where the response is '
         'evidence that later steps point into and compare token for token, or rebuild to check a kept '
         'record: there a refusal would throw away a response that was in fact received, and a value changed '
         'on reading would no longer be what the service said. A design that only needs a few values and '
         'does not care whether 2.50 became 2.5 may refuse.\n'
         'Fixed numbers: parse_json_value has none; its checks decide by what JSON and a double are. In '
         'native_json the largest integer a double holds exactly (9007199254740991) and the 16-character '
         "cut, which is that value's digit count and lets a longer token be passed over before it is "
         'converted, are properties of the number format inside automatic code; no decision of an Episode '
         'turns on them.',
 'shows': 'from function_library.readers.source_json import ModelOutputError, parse_json_value\n'
          'from function_library.readers.native_json import _parse, _analyse, _from_plain\n'
          'for text in (\'{"id": 1, "id": 2}\', \'[NaN]\', \'[1e999]\', \'{"a": \'):\n'
          '    try:\n'
          '        parse_json_value(text)\n'
          '    except ModelOutputError as error:\n'
          "        print(error.diagnostic['category'], repr(error.raw_response))\n"
          'print(parse_json_value(\'{"a": 2.50, "b": 1e-400}\'))\n'
          'for raw in (b\'{"a": 2.5}\', b\'{"id": 1, "id": 2}\', b\'{"a": 2.50}\', b\'[NaN]\'):\n'
          '    print(_parse(raw)[1:])\n'
          "plain, document, issues, needed = _analyse(_from_plain({'organism': 'x', 'length': 120}))\n"
          'print(document, needed)\n',
 'runs': 'python',
 'seen_in': [('readers/source_json.py',
              'the refusing variant: parse_json_value sets three hooks that raise through one inner reject, '
              'and its except clause turns a syntax error into malformed_json; ModelOutputError keeps the '
              'whole text and the diagnostic, for every refusal alike'),
             ('readers/native_json.py',
              'the keeping variant: _parse sets hooks that hold every number as _NumberToken and every '
              'object as _Members; _number_value is the test of whether a number is held plainly; _analyse '
              'gives the plain value, the document, the issues with their locators, and whether the document '
              'is needed; _from_plain gives the same document for values another parser made'),
             ('acquisition/string_acquisition.py',
              "_native_json and _provider_content: the refusing reader on a provider's response, with the "
              'second read for a number that became zero, _plain, and the one except that turns any refusal '
              'into decode_failed while the response is kept'),
             ('acquisition/ncbi_entrez_acquisition.py',
              '_native_entrez_result: the keeping reader on a JSON response, a document built with '
              '_analyse(_from_plain(plain)) when _parse gave none, its issues moved under '
              '/native_document/value; a text record format parsed by a library put into the same document; '
              "and the schema's JsonNode, which is the same node form"),
             ('acquisition/ucsc_acquisition.py',
              'a copy of the keeping reader inside the acquisition, with the comment that gives the reason '
              'for the integer bound, and _from_document, which reads a kept document back into the tree so '
              'that a kept record can be rebuilt and compared'),
             ('forms/forms_boundary_validation.py',
              "a copy of the refusing reader for a model's text, with parse_json_object on top that refuses "
              'a root that is not an object (non_object_json)'),
             ('forms/sequence_homology_evidence_boundary_validation.py',
              'the same copy of the refusing reader as in forms/forms_boundary_validation.py')],
 'leads_to': (('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               "What happens to a refusal of a model's text: one error class per copy, and how an Episode "
               'turns the refusal into a row the validity fix shows the model so it answers again in a valid '
               'form.'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               "How a service's reply is kept as it came beside coded issues, and which of the three ways of "
               'holding a repeated name each kind of service takes.'),
              ('acquisition/lessons/ncbi_entrez_acquisition/validate_entrez_result/a_kept_record_is_trusted_as_far_as_it_can_be_derived_again_from_what_it_holds.py',
               'What a kept document is for afterwards: a record of a reply is accepted only when rebuilding '
               'it from the text or parsed reply it holds gives the same record.'))}
