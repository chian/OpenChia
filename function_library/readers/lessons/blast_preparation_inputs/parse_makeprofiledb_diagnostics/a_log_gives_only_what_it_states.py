LESSON = {'topic': "Reading a program's log line by line into categories, where the log gives only what it states: a "
          'stated count becomes a field, an ignored or changed setting an observation, a printed name a '
          'reference, and a line with no pattern stays unknown',
 'use_when': "a program's warnings and messages are read so that later code can tell what it complained "
             'about, what it set aside, what it counted, which settings it ignored or changed and which '
             'files it made, without the reader deciding what the log means for the whole job or reading '
             'success from a quiet log',
 'files': ('task.py',),
 'with': ('parse_blast_aliastool_diagnostics', 'parse_makembindex_diagnostics'),
 'says': 'Each non-blank line that reads as text becomes one row with its line number, its category and the '
         "program's own words. The category is found by matching the line against the messages the program "
         'is known to write; a line that matches nothing keeps the category unknown and is recorded as a '
         'message not recognised, which leaves the syntax check unknown and not failed: a message the reader '
         'does not know is kept apart from text that is broken, and is categorised once a pattern is added '
         'for it. A line that begins like a native error and matches no more particular message of the '
         "program is a native error, with a failure of the program's own stage, which does not move the "
         'syntax check: a log that reads cleanly and says the program failed is a pass of syntax and a '
         'failure of the program. A log with no line gives a document with no rows and no failure, and '
         'nothing in that document says the program succeeded; the readers of the small files, by contrast, '
         'count a file that yields nothing as a failure of the document. These logs share the document form '
         'and the steps (identity of the bytes, cutting into lines, the syntax check, the validator) of the '
         'small-file readers, which are taught in the lesson on those.\n'
         '\n'
         "Three variants, each adjusted to what its program's log states:\n"
         "- Plain categories (parse_makeprofiledb_diagnostics): the leading 'Warning: ' or 'Error: ' (with "
         "the program's input-error prefixes) is taken off, then a table of message endings is tried in "
         'order, each giving a category and leaving the front of the message as the name of the profile it '
         "is about (matched with the program's own wording, its misspelling included), then whole messages "
         'about conflicting settings or sizes. The name is kept as a reference with no join to an input; '
         'which input it came from is left to the caller. Every recognised category is a failure of the '
         "program's stage except the two that say a profile was set aside (too few observations, invalid): "
         'those two are kept as rows with the profile named and record no failure. Use this when the log is '
         'a list of complaints and dispositions.\n'
         '- Counts (parse_blast_aliastool_diagnostics): two sentence forms state a number, how many '
         'identifiers were converted and how many sequences a created database holds; the number becomes a '
         "native field with its unit, its line, its literal digits and the basis 'native reported', and the "
         'row carries the count beside its category. The same field twice is a repeat, or a conflict when '
         'the numbers differ. Nothing is added: the reader does not open the binary list the program wrote, '
         'so it says how many identifiers the program said it converted, not which; and it keeps no '
         "reference for the database named in the sentence, only the count (the name stays in the row's "
         "text). The count lines record no failure; only a native error is a failure of the program's stage. "
         'Want this when a log states quantities that must be kept apart from anything an Episode computes: '
         'the quantity is then a field with a place and a unit.\n'
         '- Settings and names (parse_makembindex_diagnostics): three warnings say a setting had no effect '
         'for the kind of index made, each an observation with the effect ignored and no value; one says a '
         'setting was too low and was raised to a minimum, an observation with the effect effective and the '
         'number printed (taken only when it is a positive whole number). Each observation names the '
         'document as its scope and carries its line and words; which index volume it applies to is left to '
         "an explicit join by the caller. 'creating NAME...done' is a member made and 'creating "
         "NAME...removed (empty)' one removed for being empty; the name is kept as printed, as a reference "
         'to join to the captured files, and no file is opened to confirm it. These warnings and the member '
         "lines record no failure; only a native error is a failure of the program's stage. No observation "
         'is given for a setting the log does not mention, so no default is supplied: the setting asked for '
         'is not taken as the setting used. Want this when what was asked and what took effect can differ '
         'and the program says so only in its log.\n'
         '\n'
         "No fixed number here takes a decision from an Episode: the patterns are the program's messages, "
         'and the order of the table of endings matters only in that earlier endings are tried first.',
 'shows': 'import hashlib\n'
          'from function_library.readers.blast_preparation_inputs import (parse_blast_aliastool_diagnostics, '
          'parse_makembindex_diagnostics,\n'
          '    parse_makeprofiledb_diagnostics)\n'
          '\n'
          'def occurrence(data, role):\n'
          "    return {'occurrence_id': 'occ1', 'direction': 'input' if role in ('database_list', "
          "'profile_list', 'identifier_list') else 'output',\n"
          "            'role': role, 'ordinal': 0, 'artifact_ref': 'a1', 'sha256': "
          'hashlib.sha256(data).hexdigest(),\n'
          "            'size_bytes': len(data), 'native_format': 'text', 'completeness': 'complete', "
          "'native_path': '/work/out.txt'}\n"
          '\n'
          "data = b'Warning: p1 was excluded: due to too few independent observations\\nScore matrix does "
          "not match\\nsomething new\\n'\n"
          "doc = parse_makeprofiledb_diagnostics(data, occurrence=occurrence(data, 'diagnostics'))\n"
          "assert [(r['category'], r['native_reference']) for r in doc['rows']] == [\n"
          "    ('excluded_low_observations', 'p1'), ('parameter_conflict', None), ('unknown', None)]\n"
          "assert [(f['code'], f['line_number']) for f in doc['failures']] == [\n"
          "    ('preparation_not_successful', 2), ('native_diagnostic_unrecognized', 3)]\n"
          "assert doc['checks'][-1]['status'] == 'unknown'\n"
          '\n'
          "data = b'Converted 40 GIs into binary GI file\\nCreated protein BLAST (alias) database /d/x with "
          "7 sequences\\n'\n"
          "doc = parse_blast_aliastool_diagnostics(data, occurrence=occurrence(data, 'diagnostics'))\n"
          "assert [(f['field_name'], f['value'], f['unit']) for f in doc['native_fields']] == [\n"
          "    ('identifier_list_converted_count', 40, 'identifier_occurrences'), "
          "('database_sequence_count', 7, 'sequences')]\n"
          '\n'
          "data = b'Warning: -ws_hint requested is too low. Setting to the minimum value of 4\\nWarning: "
          "-stride has no effect upon legacy index creation\\ncreating idx_0...done\\n'\n"
          "doc = parse_makembindex_diagnostics(data, occurrence=occurrence(data, 'diagnostics'))\n"
          "assert [(r['parameter_observation'] or {}).get('effect') for r in doc['rows']] == ['effective', "
          "'ignored', None]\n"
          "assert doc['rows'][2]['native_output_reference'] == 'idx_0' and not doc['failures']\n"
          '\n'
          "empty = parse_makeprofiledb_diagnostics(b'', occurrence=occurrence(b'', 'diagnostics'))\n"
          "assert empty['rows'] == [] and empty['failures'] == [] and empty['checks'][-1]['status'] == "
          "'pass'",
 'runs': 'python',
 'seen_in': [('readers/blast_preparation_inputs.py',
              'parse_makeprofiledb_diagnostics with _PROFILE_SUFFIXES, _PROFILE_CONFLICTS and '
              '_PROFILE_SIZES: the plain category log; one message about the numbers of columns names its '
              'profile after it, not before; the two set-aside categories are the only recognised ones that '
              'are not failures'),
             ('readers/blast_preparation_inputs.py',
              'parse_blast_aliastool_diagnostics: the same loop where two sentence forms give counts kept as '
              'fields, with the repeat and conflict check'),
             ('readers/blast_preparation_inputs.py',
              'parse_makembindex_diagnostics: the same loop where warnings give setting observations '
              '(ignored or effective) and member lines give references; only a native error is a failure'),
             ('readers/blast_preparation_inputs.py',
              '_NATIVE_ERROR, _context, _finish and _parameter: the native-error pattern the three logs '
              'share, and the steps and observation shape shared with the small-file readers'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'validate_preparation_document_relationships: a count present exactly for the counting '
              'categories, an observation exactly for the adjusted or ignored ones, a reference exactly for '
              "the member lines, each observation in the document's own scope")],
 'leads_to': (('readers/lessons/blast_preparation_inputs/parse_blast_alias_document/small_files_read_by_their_own_layout.py',
               'The steps and the document these log readers share with the readers of the small files the '
               'same programs read and write: the check of the bytes, the cutting into lines, the syntax '
               'check and the validator.'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'The form of the observation an ignored or changed setting becomes: no value when it was '
               'ignored, the value when it took effect, with the line and literal text it came from.'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'How the form holds each log row to its category: a count exactly for the counting '
               'categories, an observation exactly for the ignored or changed settings, and a reference '
               'exactly for the member lines.'))}
