LESSON = {'topic': 'A record is named by the SHA-256 of one fixed JSON text of it, so the same content always has the '
          'same name, keeping it again changes nothing, and a repeat, a retry or a continued run finds what '
          'the first one kept; the copies differ in how strictly they take what goes in, how much of the '
          'digest they keep and how they write non-ASCII text',
 'use_when': 'naming a stored record, a request, an operation or the folder of an attempt of outside work '
             'from what it holds, so that a step that may run twice does not keep the same thing twice under '
             'two names; telling the same input sent again under one key from a different input under that '
             'key; tying a record to the request it was made under without carrying the request; writing a '
             'record so that its bytes can be checked when it is read back',
 'files': ('task.py', 'credit.py', 'yield_estimator.py'),
 'with': ('finite_json_copy',),
 'says': 'The point. A structured value is written as one canonical JSON text (the keys of every dictionary '
         'sorted, no spaces, NaN and infinity refused with ValueError) and named by the SHA-256 of that '
         'text. Equal content gives an equal name whatever order its keys came in; content that differs in '
         'any value gives another name. So the name is computed, never assigned: a store that keeps a record '
         "under its content's name and ignores a second insert of the same name holds it once however often "
         'it is kept, and a step run again after a crash or a retry arrives at the name the first run used '
         'and finds what it kept.\n'
         '\n'
         'Two ways the code uses it, and when each is right.\n'
         "(1) The name is the content's own. Where nothing outside the content identifies the record, the "
         'digest is its key: the record store of the gene annotation state keeps a record under '
         'identity(kind, {origin, record}) with an insert that ignores a key already held (a revisable '
         'record carries its revision, so a changed record is a new reference); the memory of slow jobs '
         "keeps a reading of a resource under 'resource:' and the digest of the reading (the time of the "
         'reading is part of what is hashed, so the same reading kept again is one row and a reading at '
         'another time is another), and pools attempts under the digest of their profile, so the same '
         'profile written in another key order is the same group; a finding is kept under the digest of its '
         'meaning together with the version word of the rules that built it, and since the word is hashed '
         'with the meaning, keys made under other rules differ from these.\n'
         '(2) The key is given, and the digest binds the content to it. Where the caller names the thing (an '
         'operation key, an attempt number), the digest of the content (in the memory of slow jobs, the '
         'canonical text itself) is stored beside the key and compared on a repeat: the same key with the '
         'same content is taken as the same thing again (commit_reasoning returns the result it stored; the '
         'memory keeps nothing new), and the same key with other content is refused (commit_reasoning: '
         "operation_key_reused_with_different_input; the memory's record of an attempt: "
         'physical_attempt_measurement_conflict). The preparation chain of outside jobs goes one step '
         'further and makes the given key itself into a name: the attempt_id is the digest of the operation '
         "key, the attempt's folder is the digest of the run and the Episode over the digest of the "
         "operation key, and the request's digest is stored as requested_job_sha256, so the identity check "
         'refuses an attempt whose id or request digest does not follow from the values it claims, and the '
         'preparation refuses an attempt folder that is not the one computed from them.\n'
         'A record named this way can carry the names of the records it was made under instead of the '
         'records themselves: every intent, receipt and completion proof of a commissioned job carries the '
         'digest of its assignment, a recorded command the digest of its command, directory and environment, '
         'and a finished attempt is kept under a prefix and the digest of its identity.\n'
         '\n'
         'What the canonical text asks of what goes in, in every copy. Lists keep their order, so a group '
         'whose order does not matter is sorted before it is named (the finding builder sorts such a group '
         "by each member's canonical text and drops repeats the same way). 1, 1.0 and True are written 1, "
         '1.0 and true, so they are three names. A read-only mapping is not a dict: the canonical of the '
         'record vocabularies, of the records of commissioned jobs and of the memory of slow jobs cannot '
         "write it at all (TypeError), the strict copy refuses it (ValueError), and only the forms' "
         'execution contracts make the value plain inside their canonical and write it. So what the runtime '
         'hands over as mappings and tuples is made plain first, at the entry of the function that validates '
         'or signs it, once; plain(value) turns every mapping into a dict and every tuple or list into a '
         'list, recursively, shares no container with the original, and leaves every other value as it is '
         'for the later check to refuse.\n'
         '\n'
         'The variation: three adjustments, and when a designer wants each.\n'
         'Strict copy first (native_record_identity; the same function is kept in the BLAST and HMMER '
         'contract files). finite_json_copy accepts by exact type only strings, integers, booleans, none, '
         'finite floats, lists and dictionaries whose keys are all strings, and returns a new copy that '
         "shares nothing with the caller's object; a tuple, a set, an integer key, a subclass of a built-in "
         'or a non-finite float is refused, not converted. The lenient canonical of the other copies writes '
         "a tuple as a list and an integer key 1 as the string '1', so {'k': (1, 2)} and {'k': [1, 2]} share "
         "a name, and so do {1: 'x'} and {'1': 'x'}. The strict copy refuses a coercion rather than make "
         "one, so a tuple and a list, or the keys 1 and '1', never get one name; it checks only the shape of "
         "the data, and field names, required keys and sizes are still the form's own checks after it. The "
         'preparation chain of outside jobs takes every plan, bundle, capture and record it is handed or '
         'reads back through it, on both sides of a comparison. Where a lenient copy names a value, a caller '
         'that must keep a tuple apart from a list, or an integer key apart from a string key, cannot rely '
         'on the name to do it.\n'
         'How much of the digest is kept. The record vocabularies of the five kinds of evidence keep the '
         'kind, an underscore and the first 24 hexadecimal digits (identity(kind, value)): the kind says '
         'what is named, and the REF pattern of their forms (lower-case words, an underscore, 24 to 64 '
         'hexadecimal digits) is that shape, so a reference can be checked by its form alone and a model can '
         'be asked to copy one exactly. The other copies keep all 64 digits, as a value stored in a field or '
         'used as a file or folder name. 24 digits are a practical length of a name; no decision of an '
         'Episode turns on it.\n'
         'How non-ASCII text is written. The record vocabularies, the memory of slow jobs and the batch '
         "scheduler's reader escape it (\\u00e9); native_record_identity, the records of commissioned jobs "
         'and the execution contracts of the forms keep it as itself. For ASCII content the two writings are '
         'the same text and give the same digest; for content with non-ASCII text they give different '
         'digests. A digest is compared only with one made by the same function, so a designer picks one '
         'writing and makes every digest that will be compared with it the same way.\n'
         '\n'
         'Writing the text itself as the stored bytes. native_storage.immutable_json writes the canonical '
         "text of the forms' execution contracts (which makes the value plain inside canonical) and one "
         'newline, and publishes it once, whole and read-only; the records of commissioned jobs are written '
         'as their canonical text and one newline, once (the same bytes written to that file again are '
         'accepted, other bytes are refused: practical_immutable_record_conflict). Then a record read back '
         'can be checked against its own bytes: practical_execution_state refuses a file whose bytes are not '
         'the canonical text of what they decode to (practical_record_bytes_changed), and the native job '
         'files refuse a sealed record whose bytes are not its one fixed encoding (that encoding is '
         'indented, so the stored text need not be the hashed text: it needs only to be one fixed writing of '
         'the value).\n'
         '\n'
         'What a digest is not. A digest of a value is not a digest of a file: the bytes of staged and '
         'produced files are hashed from the file itself, and these functions are for the structured values '
         'around them. A digest names content; it does not show who made it, and it says nothing of what the '
         'content means.\n'
         '\n'
         'Fixed numbers: SHA-256, the sorted compact text and the 24 digits of a reference are what make '
         'equal values have equal names of a practical length; no decision of an Episode turns on them.',
 'shows': 'import types\n'
          'from function_library.records.native_record_identity import finite_json_copy, '
          'native_record_digest\n'
          'from function_library.records.sequence_homology_evidence_domain import canonical, identity\n'
          'from function_library.records.practical_execution_records import digest\n'
          'from function_library.records.experimental_activity_evidence_domain import plain\n'
          '\n'
          "a, b = {'b': [1, 2], 'a': 'x'}, {'a': 'x', 'b': [1, 2]}\n"
          'assert native_record_digest(a) == native_record_digest(b) == digest(a) and len(digest(a)) == 64\n'
          "assert native_record_digest({'b': [2, 1]}) != native_record_digest({'b': [1, 2]})\n"
          'assert len({native_record_digest(v) for v in (1, 1.0, True)}) == 3\n'
          '\n'
          "ref = identity('source', a)\n"
          "assert ref == identity('source', b) and ref == 'source_' + native_record_digest(a)[:24]\n"
          "assert identity('t', {'w': 'caf\\u00e9'})[2:] != native_record_digest({'w': 'caf\\u00e9'})[:24]\n"
          '\n'
          "assert canonical({'k': (1, 2)}) == canonical({'k': [1, 2]}) and canonical({1: 'x'}) == "
          "canonical({'1': 'x'})\n"
          "for bad in ({'k': (1, 2)}, {1: 'x'}, {'k': float('nan')}):\n"
          '    try:\n'
          '        finite_json_copy(bad)\n'
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('the strict copy accepted a value it refuses')\n"
          '\n'
          "handed = types.MappingProxyType({'scope': ('a', 'b')})\n"
          'try:\n'
          '    canonical(handed)\n'
          'except TypeError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a read-only mapping was written')\n"
          'assert canonical(plain(handed)) == \'{"scope":["a","b"]}\'',
 'runs': 'python',
 'seen_in': (('records/native_record_identity.py',
              'the strict form: finite_json_copy refuses by exact type and returns a detached copy, and '
              'native_record_digest hashes the sorted compact text of that copy with non-ASCII kept, all 64 '
              'digits'),
             ('records/*_evidence_domain.py',
              'the lenient canonical (non-ASCII escaped) and identity(kind, value): the kind, an underscore '
              'and 24 digits; the REF pattern of the same file is that shape. The same in all five copies'),
             ('records/experimental_activity_evidence_domain.py',
              'plain: mappings and tuples made into dicts and lists before a value is validated or signed; '
              'the structural homology copy holds the same plain'),
             ('records/practical_execution_records.py',
              'canonical with non-ASCII kept and the full digest; _json reads every record through the '
              'canonical text, so a mapping or tuple becomes plain and a value JSON cannot hold is refused '
              'at the check; a completion proof names the digest of the receipt that ends the work'),
             ('jobs/practical_execution_state.py',
              "a receipt's file is named by its digest, an intent's by its ordinal and digest; records are "
              'written as the canonical text and a newline, and _read refuses a file whose bytes are not '
              'that text'),
             ('records/*_execution_memory.py',
              "the lenient canonical and full digest: 'resource:' and the digest name a reading kept once, "
              'the digest of the profile pools attempts, and the stored text of an attempt is compared with '
              'a repeat under the same attempt id. The same in all three copies'),
             ('records/native_storage.py',
              "immutable_json: the canonical text of the forms' execution contracts and one newline are the "
              'stored bytes, published once and read-only; no file of the library calls it (the alignment '
              "and tree drivers write their manifest's text themselves, with non-ASCII escaped, and publish "
              'it with immutable_bytes)'),
             ('forms/evolutionary_history_evidence_execution_contracts.py',
              'the canonical immutable_json writes: plain inside, non-ASCII kept; digest is its SHA-256'),
             ('gene_annotation_episode/state.py',
              "put: a record's reference is identity(kind, {origin, record}) under an insert that ignores a "
              'held key; commit_reasoning: the signature of a commit is the identity of its payload and '
              'scope, and the same operation key with another signature is refused'),
             ('findings/scientific_findings.py',
              "a finding's key is identity of a version word and its meaning; a group whose order does not "
              'matter is sorted and deduplicated by canonical text'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              "the operation reference of a refused call is identity('operation', {key, name, arguments})"),
             ('jobs/native_hmmer_preparation_local.py',
              "the attempt_id is the digest of the operation key; the attempt's folder is the digest of the "
              'run and the Episode over the digest of the operation key; requested_job_sha256 is the '
              "request's digest"),
             ('jobs/native_w*_files.py',
              'the identity is accepted only if its attempt_id and requested_job_sha256 follow from its '
              "values; every record read back goes through the strict copy, and a sealed record's bytes must "
              'be its one fixed encoding'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              'a finished attempt is kept under a prefix and the digest of its identity; _same compares two '
              'values by digest; _plan refuses an identity whose request digest or attempt_id does not '
              'follow, and _target_plan an attempt folder that is not the computed one'),
             ('forms/native_hmmer_preparation_contracts.py',
              'recorded_operation_matches_compiled takes both sides through the strict copy and compares '
              'their digests'),
             ('forms/native_hmmer_preparation_capture_contracts.py',
              'the capture is taken through the strict copy first'),
             ('tools/native_hmmer_preparation_driver.py',
              'the plan and the bundle are taken through the strict copy when read'),
             ('forms/native_blast_contracts.py',
              'finite_json_copy and native_blast_digest: the same strict copy and digest kept in another '
              "job's contract file, with its own error text"),
             ('forms/native_hmmer_contracts.py', 'finite_json_copy and native_hmmer_digest: the same again')),
 'leads_to': (('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'what a name made from content gives a repeated publication of a fetched or captured result: '
               'the same records named again and nothing changed'),
              ('records/lessons/native_storage/retain_input/an_outside_program_runs_once_in_its_own_directory_on_measured_input_and_leaves_one_record_published_once.py',
               'what happens to the bytes of a record once they are made: published once, whole and '
               'read-only, never replaced'),
              ('jobs/lessons/native_blast_local/local_blast_plan/derive_every_saved_part_of_an_attempt_again_before_relying_on_it.py',
               "how a later step rebuilds an attempt's reservation, request and records from what they must "
               'be and refuses any saved part that does not come out equal'),
              ('findings/lessons/scientific_findings/FindingIdentity/a_finding_is_keyed_by_its_meaning_alone_so_quoting_importing_or_reassessing_it_again_adds_nothing.py',
               'choosing what goes into the named content, so that restating a finding adds nothing while '
               'another finding gets another key'))}
