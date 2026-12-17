LESSON = {'topic': "Reading each small file a program writes by that file's own layout, into rows that keep where "
          'each thing stood, with what could not be read reported and never filled in',
 'use_when': 'the small text files a program reads or writes (a list of names, a file of key-and-value '
             'directives, a short report of labelled lines, an auxiliary file with no labels) are to become '
             'controlled data that later steps check, join, address or rewrite, and the reader must say '
             'neither more than the file says nor less',
 'files': ('task.py',),
 'with': ('parse_blast_preparation_list', 'parse_blast_seqid_list_info', 'parse_makeprofiledb_aux'),
 'says': 'Each small file gets a reader of its own layout, and all of them give back one kind of document: '
         'the rows read, the native fields or setting observations taken from them (each with its value, its '
         'unit, its line and the literal text it came from), the checks made, and the failures found. The '
         'document keeps what the file states and nothing more: not that the preparation succeeded, not '
         'which sequences a list stands for, not the default a setting would have, not a score. A reader '
         'takes the bytes and the record of the file they came from; it opens no path and runs no program, '
         'and the caller, which keeps the exact bytes, joins what was read to the inputs and files it knows '
         'of.\n'
         '\n'
         'What every reader does the same way. The bytes must be the ones on record (their length and '
         'sha256), or the reader raises, so it never reads something other than what is on record; a file '
         'not captured whole is read all the same, with a failure of the capture stage. Lines are cut at LF, '
         'CRLF and a lone CR only, since other Unicode separators are ordinary text here. A line that is not '
         'valid UTF-8, or holds a control character other than the tab, is not allowed to sink the document: '
         'a failure is kept for that line and the other lines are read. A value that cannot be converted is '
         'kept as no value with its reason and a failure, never filled. A number is read only in its plain '
         'form: a whole number as digits alone (a sign is allowed only for the gap costs of the auxiliary '
         'file), a decimal as plain or exponent notation; a comma-grouped number is not read. A file that '
         'yields nothing at all (no entry, no directive, a report missing its count, its title or its '
         'creation date, an auxiliary file shorter than its header) is a failure of the document. In the two '
         'readers that make native fields (the directive file and the report), the same field read twice is '
         'a repeat, or a conflict when the two values differ, so a file that says two things is not read as '
         'saying one. Last, a syntax check is added: fail when part of the file was invalid, unknown when '
         'the only trouble is a line the reader has no pattern for, pass otherwise; failures of capture or '
         "of repeated fields do not move it. The document then goes through its form's validator, which "
         'refuses a document whose parts disagree.\n'
         '\n'
         'What is adjusted for each layout, and when a designer wants that adjustment:\n'
         '- A list of names (parse_blast_preparation_list): every entry is kept as its literal text with its '
         'line, its place on the line, and the offsets where it begins and ends in the original bytes '
         '(counted in UTF-8 bytes, line ends included, not in characters); nothing is quoted, trimmed '
         "inside, normalised or de-duplicated, and a '#' is an entry, since the program's list grammars have "
         "no comments. The caller chooses the grammar, which is the program's: one trimmed name per "
         'non-empty line, or each run of characters between spaces, tabs and line ends. Want the byte '
         'offsets when a later step must rewrite entries in place or check an entry it was told of: the step '
         'that points a list at files in another place requires the rows to be the entries it was told of, '
         "then cuts the original bytes at each entry's offsets and puts the new name in the gap, so every "
         'other byte stays as it was.\n'
         '- A file of key-and-value directives (parse_blast_alias_document): every directive is a row in '
         'file order (its key, the rest of the line as written, its line number, a row number counted apart '
         'from the lines because blank lines and comment lines, which begin with "#", get no row), whether '
         'the reader knows the key or not, and a key given again is another row; a key of a list of names '
         'given again is also reported as a repeat. Only the title, the sequence count and the residue count '
         'become fields; the five keys that hold lists of names have their value split into tokens, bare '
         'words or names in double quotes that may hold spaces, with no escape expanded; a badly quoted or '
         'empty value is a failure of its line and the row is kept without tokens. Want this when a later '
         'step must point at one directive and one name inside it: the step that authenticates a declared '
         'dependency picks the row by its row number and key, the token by its position, requires the '
         "token's text to be the declared name, and refuses the file if the reader reported any failure.\n"
         '- A short report of labelled lines (parse_blast_seqid_list_info): one table from each known label '
         'to the field, the unit and the conversion is what the reader knows of the labelled lines, so a '
         'change in the report is a change of one row of the table; a header line opens a block whose doubly '
         'indented lines are one field, a list of names. A line the table does not know is a message not '
         'recognised and leaves the syntax unknown, not failed, while the one line that says the file is in '
         'a format the reader does not support is a failure. Dates stay as the text written. Want this when '
         'a report has fixed labels and may gain new lines: what is new is kept apart from what is wrong.\n'
         '- An auxiliary file with no labels (parse_makeprofiledb_aux): meaning is by line position only '
         '(the matrix name on line 1, the gap costs on lines 2 and 3, the scale on line 8, lines 4 to 7 '
         'placeholders that must be zero and give no value, then pairs of a sequence length and a Karlin K '
         'from line 9). Here a blank or unreadable line is not skipped, as it is by the other readers, but '
         'keeps its place: skipping it would move the meaning of every line after it. Each of the four '
         'settings always gets an observation: effective with its value and line, or unknown with no value '
         'and the reason, absent (the line is not there) or invalid (the line is there but is not what its '
         'position needs). A bad pair is a failure of its line and is skipped, and the pairs after it keep '
         'their own numbers, so a failure leaves a gap and not a renumbering. The observations name only '
         'this document as their scope; which volume of a database they belong to is joined later by the '
         "caller. Want this whenever a file has no labels: the positions are the reader's whole knowledge of "
         'the format.\n'
         '\n'
         'No fixed number here takes a decision from an Episode: the keys, labels, grammars, quoting and '
         "line positions are the native formats', and the readers only follow them.",
 'shows': 'import hashlib\n'
          'from function_library.readers.blast_preparation_inputs import (parse_blast_alias_document, '
          'parse_blast_preparation_list,\n'
          '    parse_makeprofiledb_aux)\n'
          '\n'
          'def occurrence(data, role):\n'
          "    return {'occurrence_id': 'occ1', 'direction': 'input' if role in ('database_list', "
          "'profile_list', 'identifier_list') else 'output',\n"
          "            'role': role, 'ordinal': 0, 'artifact_ref': 'a1', 'sha256': "
          'hashlib.sha256(data).hexdigest(),\n'
          "            'size_bytes': len(data), 'native_format': 'text', 'completeness': 'complete', "
          "'native_path': '/work/out.txt'}\n"
          '\n'
          'data = b\'TITLE two words\\nNSEQ 12\\n# comment\\nDBLIST "nt part" other\\nMASKLIST x\\n\'\n'
          "doc = parse_blast_alias_document(data, occurrence=occurrence(data, 'alias_file'))\n"
          "assert [r['native_key'] for r in doc['rows']] == ['TITLE', 'NSEQ', 'DBLIST', 'MASKLIST']\n"
          "assert [t['value'] for t in doc['rows'][2]['tokens']] == ['nt part', 'other']\n"
          "assert [f['value'] for f in doc['native_fields']] == ['two words', 12] and not doc['failures']\n"
          'try:\n'
          "    parse_blast_alias_document(data + b'x', occurrence=occurrence(data, 'alias_file'))\n"
          'except Exception as error:\n'
          "    assert str(error) == 'blast_utility_input_identity_mismatch'\n"
          '\n'
          "data = b'nt\\n  swissprot db \\n\\nnt\\n'\n"
          "doc = parse_blast_preparation_list(data, grammar='blast_database_lines', "
          "occurrence=occurrence(data, 'database_list'))\n"
          "assert [r['original_token'] for r in doc['rows']] == ['nt', 'swissprot db', 'nt']\n"
          "assert all(data[r['start_byte']:r['end_byte']].decode() == r['original_token'] for r in "
          "doc['rows'])\n"
          '\n'
          "data = b'BLOSUM62\\n\\n1\\n0\\n0\\n0\\n0\\n0.267\\nx\\n0.041\\n300\\n0.04\\n'\n"
          "doc = parse_makeprofiledb_aux(data, occurrence=occurrence(data, 'profile_file'))\n"
          "assert [(o['parameter'], o['value'], o['missing_reason']) for o in doc['parameter_observations']] "
          '== [\n'
          "    ('matrix', 'BLOSUM62', None), ('gap_open', None, 'native_field_invalid'), ('gap_extend', 1, "
          "None), ('scale', 0.267, None)]\n"
          "assert [(r['native_profile_ordinal'], r['sequence_length']) for r in doc['rows']] == [(1, 300)]\n"
          "assert doc['checks'][-1]['status'] == 'fail'",
 'runs': 'python',
 'seen_in': [('readers/blast_preparation_inputs.py',
              '_context and _finish: what every reader shares (the identity check, the cutting into lines, '
              'an unreadable line kept as a failure, the syntax check, the validator); _add_field and '
              '_duplicate_fields: a value that cannot be converted is no value with a failure, and a field '
              'read twice is a repeat or a conflict'),
             ('readers/blast_preparation_inputs.py',
              'parse_blast_preparation_list: the two list grammars, entries kept with their byte offsets, a '
              '"#" an entry'),
             ('readers/blast_preparation_inputs.py',
              'parse_blast_alias_document and _alias_tokens: every directive a row, unknown keys and repeats '
              'kept, three keys made fields, list keys split into quoted or bare tokens'),
             ('readers/blast_preparation_inputs.py',
              'parse_blast_seqid_list_info: the table of labels, the block of volume names, unknown lines '
              'apart from the one unsupported-format line'),
             ('readers/blast_preparation_inputs.py',
              'parse_makeprofiledb_aux: meaning by position, blank and unreadable lines kept in place, an '
              'observation for each of the four settings with absent or invalid, bad pairs skipped without '
              'renumbering'),
             ('records/native_blast_utility_materializations.py',
              'realize_selected_list: reads a list with this reader, requires its rows to be the entries it '
              'was told of, and puts the new names in at start_byte and end_byte; it refuses a new name that '
              'holds white space'),
             ('tools/native_blast_vdb_utility_context.py',
              "_lexical_list: for one-name-per-line lists the reader's names must equal what its own "
              'splitter finds (it refuses a lone CR first, which the reader would take as a line end); the '
              'alias-directive dependency: the row by row_ordinal and native_key, the token by its position, '
              'and no failure allowed'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'validate_blast_preparation_document and validate_preparation_document_relationships: the form '
              'each document must satisfy, fields against rows, ordinals, list spans, the fixed lines of the '
              'auxiliary file'),
             ('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'the record of the file the bytes are checked against, and the failure and check forms')],
 'leads_to': (('readers/lessons/blast_preparation_inputs/parse_makeprofiledb_diagnostics/a_log_gives_only_what_it_states.py',
               'The readers of the logs the same programs write, which share these steps and this document '
               'but read each line into a category and never take a quiet log for success.'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               "How the form checks a document's fields against its rows, in order and with the same line "
               'and literal text, and allows a gap in the row numbers only where a failure says a row could '
               'not be read.'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'The form a setting observation takes: absent or invalid with its reason and never a default, '
               'naming the file, the line and the literal text it was read from.'))}
