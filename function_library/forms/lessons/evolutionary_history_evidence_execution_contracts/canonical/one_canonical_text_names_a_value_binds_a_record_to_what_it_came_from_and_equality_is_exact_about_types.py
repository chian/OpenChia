LESSON = {'topic': 'A structured value has one canonical JSON text and is named by the SHA-256 of it, so a record is '
          'bound to what it was made from by a digest that anyone can recompute; two records that must be '
          'one are compared by that text or by an equality exact about types; the copies differ in what they '
          'accept before writing, how they write non-ASCII text, and whether they give back the text or only '
          'the digest',
 'use_when': 'a result, a plan, a handoff or a stored record must say that it was made from exactly this '
             'request or this input, so that a later step can check by code that the two belong together '
             'without carrying the input; naming a calculation, a folder or a schema by what it is; checking '
             'that the rows of a form hold no repeat when the rows are mappings built in any key order; '
             'checking that a value copied from one record into another, or a record rebuilt from its '
             'source, is the same record and not one whose count became a float or whose flag became a '
             'number',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('digest',),
 'says': 'The point. Every canonical writing here (all but same, which writes nothing) writes a value as one '
         "JSON text: the keys of every dictionary sorted, the separators ',' and ':' with no spaces, NaN and "
         'infinity refused rather than written, the text encoded as UTF-8. The SHA-256 of that text, 64 '
         "lowercase hexadecimal characters, is the value's name. The order in which keys were built does not "
         'change the name; the order of a list does; 1, 1.0 and True are written 1, 1.0 and true and so have '
         'three names. A changed value never keeps its name, and the same value always gets it back, so a '
         'record binds itself to what it was made from by storing the digest of that thing, and the step '
         'that reads the record recomputes the digest from the thing in hand and refuses the record if the '
         'two differ. Equality of the canonical texts (or of the digests) is equality of the values as JSON '
         'holds them, exact about numbers and booleans and blind to key order.\n'
         '\n'
         'What a designer chooses each time is what goes into the digested value. The code shows four '
         "choices. Leave out the field that will hold the digest: a population's key is the digest of the "
         'population without its key, and is checked the same way. Leave out what says where a record came '
         'from when only its content is to be bound: a binding of supplied metadata holds the digest of the '
         "record without its provenance. Digest only the parts that define the thing: a command's digest is "
         'of its command line, its directory and its environment, not of the whole call. Put in everything '
         'that would make the result different: the preparation of a graded result is named by the digest of '
         "the bundle, the bundle's reference, the artifacts, the policy and the selector together, so a "
         'directory that already holds a preparation is reused when that digest is the same, refused when it '
         'differs, and refused when the preparation in it is unfinished. A name built from several digests '
         'places a thing by what it is: the folder of an attempt is the digest of the run and the Episode '
         'over the digest of the operation key, and a check refuses an attempt whose folder or id does not '
         "follow from the values it claims. A calculation's id is a prefix and the digest of its input's "
         "digest and its parameters; a schema's identifier ends in the digest of the schema; a kept run's "
         'accession is a prefix and the digest of its identity. A list whose order does not matter is '
         'compared by sorting the canonical texts of its items, and a list is free of repeats when its '
         'canonical texts are unique.\n'
         '\n'
         'A digest of a value is not a digest of a file: the bytes of staged inputs, of an executable and of '
         'captured outputs carry their own sha256 fields, hashed from the file, and these functions are for '
         'the structured values around them. A digest shows that the content is the same; it does not show '
         'that a record was received and held: the fetched-data form leaves that to the host, which marks it '
         'in a qualification record of its own.\n'
         '\n'
         'The variation: what was adjusted in each member, and when a designer wants it.\n'
         'Lenient, with the text given back (canonical and digest here, and the same code in the execution '
         'contracts of the other kinds of evidence). plain(value) first turns every mapping into a dict and '
         'every tuple or list into a list, so a value built of read-only mappings and tuples can be written; '
         "json then writes an integer key as a string. So {'k': (1, 2)} and {'k': [1, 2]} share a text, and "
         "so do {1: 'x'} and {'1': 'x'}. canonical gives back the text itself, which is what lets it be the "
         'stored form of the value: the storage writes a JSON record as this text and a newline, and the '
         'profile scan keeps the requested job as this text before it runs. Want it where the text itself is '
         'to be kept as the record.\n'
         'Strict copy first, digest only (json_digest of the fetched-data form; native_blast_digest and '
         'native_hmmer_digest of the job forms). The value goes through a copy that accepts by exact type '
         'only strings, integers, booleans, none, finite floats, lists and dictionaries with string keys, '
         'and refuses a tuple, a set, an integer key, a read-only mapping or a subclass of dict rather than '
         "converting it (the HMMER copy's docstring: 'Reject coercions (tuples, nonstring keys, NaN) as well "
         "as non-JSON types'). json_digest's copy also refuses a value that contains itself and says which "
         'fault it found (a non-finite number, a key that is not a string, a value that is not JSON); the '
         "job forms' copies raise one code each. Want it where a digest is compared across steps on values "
         'read back from disk or handed in, so that two values that only print alike are not taken for one. '
         "The fetched-data form's docstring keeps json_digest for its own value digests and leaves the "
         'identity functions the host already has (sources, assignments, selectors, admissions) as they '
         'are.\n'
         'These four write the same text: for any value all of them accept, digest, json_digest, '
         'native_blast_digest and native_hmmer_digest give the same 64 characters.\n'
         'ASCII-escaped bytes, no digest (canonical of the fluorescence event form). Lenient as json is (a '
         'tuple is a list, an integer key a string, a read-only mapping refused with TypeError), but every '
         'non-ASCII character is escaped (\\u00e9), and bytes are given back. It is used only to compare: a '
         "selection's requests and each parameter list must be unique by it, a report row given twice under "
         'one key must be the same text both times, and field locators must be unique by it. The control '
         "records of the same job are written in a UTF-8 text of their own (the execution common module's "
         'canonical), and its docstring keeps the two apart. For ASCII content the two texts are the same '
         'bytes; with non-ASCII text they differ. So a designer picks one writing for each thing that will '
         'be compared and makes every text or digest compared with it the same way.\n'
         'Type-exact equality of two values in hand (same of the protein structure form). same(left, right) '
         'is true only when both have exactly the same type, and dicts have the same keys with values that '
         "are same, lists the same length with items that are same, and anything else is ==. Python's == "
         'says 1 equals 1.0 and True equals 1; same says they differ, and also that a tuple is not a list '
         'and a subclass of dict is not a dict, where the lenient canonical text would call them one. Its '
         "docstring: 'Type-sensitive equality, including integer versus floating observations'. It needs no "
         'JSON and gives no name to store, so it is the choice when both values are in hand: the selection '
         'repeated in each record of a side, a residue identity copied into a correspondence row, a sheet '
         "rebuilt from its native result against the sheet handed in, a fit's transform against the declared "
         'one, a request against the compilation of its own job. It is the counterpart of strict number '
         'types in the schema: the schema refuses a count written 2.0, and same refuses to call 2.0 the copy '
         'of 2. The digest is the choice when one side is not carried and only its name is stored.\n'
         '\n'
         'Fixed numbers: SHA-256 and the sorted compact text are what make equal values have equal names; no '
         'decision of an Episode turns on them.',
 'shows': 'from function_library.forms.evolutionary_history_evidence_execution_contracts import canonical, '
          'digest\n'
          'from function_library.forms.bvbrc_data_schema import json_digest\n'
          'from function_library.forms.native_blast_contracts import native_blast_digest\n'
          'from function_library.forms.native_hmmer_contracts import native_hmmer_digest\n'
          'from function_library.forms.fluorescence_event_contracts import canonical as ascii_canonical\n'
          'from function_library.forms.evolutionary_history_evidence_protein_structure_contracts import '
          'same\n'
          '\n'
          "a, b = {'b': [1, 2], 'a': 'é'}, {'a': 'é', 'b': [1, 2]}\n"
          'assert canonical(a) == canonical(b) == \'{"a":"é","b":[1,2]}\'\n'
          'assert digest(a) == json_digest(b) == native_blast_digest(a) == native_hmmer_digest(b)\n'
          "assert digest({'b': [2, 1]}) != digest({'b': [1, 2]})\n"
          'assert len({digest(v) for v in (1, 1.0, True)}) == 3\n'
          '\n'
          'assert ascii_canonical(a) == b\'{"a":"\\\\u00e9","b":[1,2]}\'\n'
          "assert ascii_canonical({'a': 'e'}) == canonical({'a': 'e'}).encode('utf-8')\n"
          '\n'
          "assert canonical({'k': (1, 2)}) == canonical({'k': [1, 2]})\n"
          'for strict in (json_digest, native_blast_digest, native_hmmer_digest):\n'
          '    try:\n'
          "        strict({'k': (1, 2)})\n"
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('the strict copy accepted a tuple')\n"
          '\n'
          'assert same(a, b) and not same(1, 1.0) and not same(True, 1)\n'
          "assert not same({'k': (1, 2)}, {'k': [1, 2]})\n",
 'runs': 'python',
 'seen_in': (('forms/evolutionary_history_evidence_execution_contracts.py',
              'canonical and digest: plain inside, non-ASCII kept, the text given back; the same code is in '
              'forms/*_evidence_execution_contracts.py'),
             ('forms/bvbrc_data_schema.py',
              'json_digest: the strict copy _finite_copy (exact types, a value that holds itself refused, '
              'three error codes) before the text; an encoding fault becomes bvbrc_invalid_digest_value; '
              "only the digest is given back; its docstring limits it to this form's value digests"),
             ('forms/native_blast_contracts.py',
              'native_blast_digest over finite_json_copy, one error code; the same digest as the others'),
             ('forms/native_hmmer_contracts.py',
              'native_hmmer_digest over finite_json_copy: the BLAST pair with its own error code and nothing '
              'else changed'),
             ('forms/fluorescence_event_contracts.py',
              'canonical: no copy, non-ASCII escaped, bytes; used only to compare rows'),
             ('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'same, the type-exact equality, and its uses in the validators; _unique by canonical text; a '
              "calculation's id from the digest of its inputs and parameters (_check_components); the "
              'rebuilt sheet compared by same (_check_snapshot)'),
             ('forms/native_protein_structure_contracts.py',
              "a schema's identifier from digest(schema); unordered lists compared by sorted canonical "
              'texts; attempt id and folder checked against digests of the operation key and of run and '
              'Episode; a request compared with its own compilation by same'),
             ('findings/*_terminal_scientific_evidence.py',
              "the plan's assignment_sha256 and the requested_job_sha256 compared with digests recomputed "
              'from the assignment; command_sha256 of only cmd, workdir and env; file snapshots hashed from '
              'bytes'),
             ('records/native_storage.py',
              'immutable_json: the lenient canonical text and a newline are the stored bytes'),
             ('tools/hmmer_profile_scan.py', 'the requested job kept as its canonical text before it runs'),
             ('readers/bvbrc_data_readers.py',
              "a population's key checked against the digest of the population without its key; a sheet's "
              'custody holds the digest of the prepared query'),
             ('readers/bvbrc_data_views.py',
              "the prepared query's digest recomputed and compared; metadata bindings by the digest of each "
              'record without its provenance; the admission key of received values is the digest of run, '
              "receiving Episode, schema, field, fact source and facts; the selector is bound by the host's "
              'lenient digest of the execution contracts, beside json_digest for the prepared query, and the '
              'two agree on any value both accept'),
             ('records/bvbrc_data_publication.py',
              'two records are the same, and a list is made free of repeats, by json_digest; a metadata '
              'record bound without its provenance'),
             ('jobs/native_blast_local.py',
              "attempt_id is the digest of the operation key; requested_job_sha256 the request's digest; the "
              'folder is the digest of run and Episode over the digest of the operation key'),
             ('forms/native_blast_utility_contracts.py',
              "another job form binds the same copy and digest: a staged input's path is named by the digest "
              "of its input key, and a bundle's failure rows are refused when two have the same digest"),
             ('tools/native_blast_driver.py',
              "the plan is refused when its requested_job_sha256 is not the request's digest"),
             ('acquisition/native_blast_acquisition.py',
              "a kept run's accession is a prefix and the digest of its identity; the retained bundle "
              'compared with the one in hand by digest'),
             ('records/native_blast_result_publication.py',
              'the grading preparation named by the digest of its whole request, reused when the same, '
              "refused when different or unfinished; the grading keeps the bundle's digest"),
             ('records/native_hmmer_result_publication.py',
              'the same preparation and bundle digest for HMMER results'),
             ('readers/native_blast_hsp_views.py',
              "the bundle's digest kept by the grading and the accession checked against the bundle in hand"),
             ('forms/fluorescence_result_contracts.py',
              'requests and parameter rows unique by the ASCII-escaped text'),
             ('forms/native_fluorescence_contracts.py', 'parameter rows unique by the ASCII-escaped text'),
             ('forms/fluorescence_native_report_contracts.py',
              'a row given twice under one key must be the same text; field locators unique by it'),
             ('jobs/fluorescence_execution_common.py',
              'the UTF-8 text for control records, kept apart from the ASCII-escaped one; its same is '
              'equality of those texts'),
             ('readers/protein_structure_result_views.py',
              '_same: a private copy of the type-exact equality, recursing only into an exact dict or list; '
              "a schema's identifier from its digest")),
 'leads_to': (('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               "the record side: a store keyed by the content's name, a given key bound to its content, how "
               'much of the digest a reference keeps'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the strict copy the stricter digests are made from, and the closed form with exact number '
               'types that refuses a count written 2.0, the counterpart of the type-exact equality'),
              ('jobs/lessons/fluorescence_execution_common/same/records_are_compared_and_fingerprinted_by_one_byte_form.py',
               'the other equality: two records compared by their canonical bytes, with repeats dropped the '
               'same way'),
              ('records/lessons/native_storage/immutable_json/a_json_record_is_kept_as_one_canonical_text.py',
               'how a record in that text is published once, whole and read-only, and why a file written '
               'with every non-ASCII character escaped does not hash to the digest of the value'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/validate_target/commissioned_work_is_a_closed_assignment_and_comes_back_as_a_handoff_that_names_its_run_its_episode_and_its_request.py',
               'the path of an execution: an assignment, its digest, and a handoff that carries both'),
              ('forms/lessons/native_blast_utility_contracts/validate_native_blast_utility_job/one_job_is_declared_once_and_every_record_after_it_is_held_to_its_compilation_never_to_its_own_account.py',
               "the path where the request's digest ties a plan to the request it was made for"))}
