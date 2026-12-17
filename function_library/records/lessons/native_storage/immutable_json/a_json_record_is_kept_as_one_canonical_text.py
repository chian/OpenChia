LESSON = {'topic': 'A JSON record is kept in one canonical text, so that one value always gives the same bytes',
 'use_when': 'publishing a record that will be hashed or compared byte for byte, where the same value '
             'written twice must be the same file',
 'files': ('task.py',),
 'says': "immutable_json(path, value) turns the value into the module's canonical text (tuples become lists, "
         'keys are sorted, separators are compact, non-ASCII characters are kept as they are, and NaN and '
         'infinity are refused with ValueError), adds one newline, encodes it as UTF-8 and publishes the '
         'bytes through immutable_bytes: once, whole, read-only, never replacing. The canonical text is the '
         'same one the forms module hashes to make a digest of a value, so a record kept this way can be '
         'matched to a digest taken of the value.\n'
         '\n'
         "The two drivers do not call it: they build the manifest's text themselves with the same sorted "
         'keys, compact separators and refusal of NaN, but with every non-ASCII character escaped, and '
         'publish it with immutable_bytes. Their file is therefore pure ASCII, while the canonical text '
         'keeps non-ASCII characters and is the text the digest hashes.\n'
         '\n'
         'Fixed numbers: none.',
 'shows': 'import tempfile\n'
          'from function_library.records.native_storage import immutable_json, read_bytes\n'
          '\n'
          'with tempfile.TemporaryDirectory() as root:\n'
          "    immutable_json(root + '/a.json', {'b': (1, 2), 'a': 'x'})\n"
          '    assert read_bytes(root + \'/a.json\') == b\'{"a":"x","b":[1,2]}\\n\'\n'
          '    try:\n'
          "        immutable_json(root + '/b.json', {'a': float('nan')})\n"
          '    except ValueError:\n'
          '        pass\n'
          '    else:\n'
          "        raise AssertionError('NaN was written')",
 'runs': 'python',
 'seen_in': (('tools/muscle_alignment_driver.py',
              'main builds the manifest text itself (ensure_ascii on) and publishes it with immutable_bytes'),
             ('tools/iqtree_phylogeny_driver.py', 'the same'),
             ('forms/evolutionary_history_evidence_execution_contracts.py',
              'canonical is the text, and digest is its sha256')),
 'leads_to': (('records/lessons/native_storage/retain_input/an_outside_program_runs_once_in_its_own_directory_on_measured_input_and_leaves_one_record_published_once.py',
               'how immutable_bytes publishes these bytes once, whole and read-only, and the replace-whole '
               'write for a file that is meant to change'),
              ('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               'the canonical text written here and the digest taken of it, and the other copies that write '
               'non-ASCII text differently and so give other digests'))}
