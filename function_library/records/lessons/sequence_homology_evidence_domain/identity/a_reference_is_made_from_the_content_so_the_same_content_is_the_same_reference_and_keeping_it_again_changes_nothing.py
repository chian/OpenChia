LESSON = {'topic': "A record's reference is made from its content, so the same content is always the same reference "
          'and keeping it again changes nothing',
 'use_when': 'giving a name to a stored record, a request or an operation so that a repeated step finds what '
             'the first one kept, or so that the same input under one key can be told from a different input '
             'under the same key',
 'files': ('task.py',),
 'says': 'identity(kind, value) returns the kind, an underscore and the first 24 hex digits of the sha-256 '
         'of canonical(value). canonical writes the value as JSON with keys sorted, no spaces and NaN or '
         'Infinity refused (a ValueError). So the reference is a function of the content: the same body '
         'gives the same reference whatever the order of its keys, and a different body gives a different '
         'one. The kind in front says what is named, and the REF pattern of the forms (lower-case words, an '
         'underscore, 24 to 64 hex digits) is exactly this shape, so a reference can be checked by its form '
         'alone.\n'
         'What it is for. Where a step may run twice (a repeat, a retry, a continued run), a reference made '
         'from content lets the second run find what the first kept: keeping the same source again gives the '
         'same reference and the store holds it once (the lesson on publishing a fetched result says what '
         'that does for a result that fell short). Three uses of it are in the code: the reference of a '
         'stored record is identity(kind, {origin, record}), the content with the origin it was stored under '
         '(a revisable record carries its revision, so a changed record is a new reference); the reference '
         "of an operation is identity('operation', {key, name, arguments}), which an Episode's outcome of an "
         "invalid call carries; and a commit of a model's rows is signed with identity of its payload and "
         'scope, so that the same operation key sent again with the same input returns the stored result and '
         'the same key with different input is refused (operation_key_reused_with_different_input).\n'
         'What it asks of what goes in. Only plain JSON is canonical: a mapping that is not a dict, or a '
         'tuple tree, is made plain first (plain, in the experimental-activity copy). Lists keep their '
         'order, so a set of things whose order does not matter is sorted by the caller before it is named. '
         'The number 1 and the number 1.0 are written differently, so they give different references. '
         'Non-ASCII text is written as escapes.\n'
         'Fixed number: 24 hex digits (96 bits) of the digest. It is a practical length of a name; no '
         'decision of an Episode turns on it, and the REF pattern accepts up to 64, so a longer reference '
         'would still pass the forms. A reference proves nothing about what the content means: it names the '
         'content.',
 'shows': 'from function_library.records.sequence_homology_evidence_domain import identity, canonical\n'
          "a = identity('source', {'provider': 'x', 'version': None, 'refs': ['a', 'b']})\n"
          "b = identity('source', {'refs': ['a', 'b'], 'version': None, 'provider': 'x'})\n"
          "assert a == b and a.startswith('source_') and len(a) == len('source_') + 24\n"
          "assert identity('source', {'refs': ['b', 'a']}) != identity('source', {'refs': ['a', 'b']})\n"
          'assert canonical({\'b\': 1, \'a\': 2}) == \'{"a":2,"b":1}\'',
 'runs': 'python',
 'with': ('canonical',),
 'seen_in': (('records/*_evidence_domain.py', 'canonical and identity are the same in all five copies'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              "invalid(): the operation reference is identity('operation', {key, name, arguments}) of a "
              'refused call'),
             ('gene_annotation_episode/state.py',
              "commit_reasoning: the signature of a commit is identity('acquisition', payload and scope); "
              'the stored result is returned for the same key and input, and the same key with another input '
              'is refused'),
             ('findings/scientific_findings.py',
              "a finding's identity is built with canonical and identity from the same module, over typed "
              'meaning and not over quotation or registration')),
 'leads_to': (('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'what a reference made from content gives a repeated publication of a fetched result, and a '
               'result that fell short'),
              ('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               'the other copies of naming by content and how they differ: a strict copy that refuses a '
               'tuple or an integer key, the whole digest kept, non-ASCII text kept as itself'))}
