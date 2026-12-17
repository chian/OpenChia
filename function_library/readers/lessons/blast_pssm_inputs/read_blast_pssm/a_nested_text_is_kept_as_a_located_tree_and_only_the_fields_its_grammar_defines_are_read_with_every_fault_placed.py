LESSON = {'topic': "Reading an outside program's nested text output into one sheet that keeps the text, an ordered "
          'tree of every record with the span of every node, and only the fields the grammar defines, '
          'unconverted and without defaults; every fault an issue with a code, a field and a span, and '
          'whatever came before it kept',
 'use_when': 'an outside program writes its result in a nested text grammar (records of named fields, '
             'groups, choices and numbers) and later steps need exact values from it, each with the place in '
             'the text it came from, from a file that may be cut off, malformed, of an unsupported kind, or '
             'hold several records of which only some are damaged',
 'files': ('task.py',),
 'says': "read_blast_pssm(contents, format='scoremat_asn_text', artifact_key=..., source_ref=...) reads the "
         "bytes of a saved scoring matrix (NCBI's scoremat ASN text) that the caller already holds, and "
         'gives back one sheet: the text itself (native_text), the identity of the bytes (sha256 and size), '
         'one row for each record with its ordered syntax tree (native_record), the fields decoded from it '
         '(native_pssm, native_params) and its issues, and a status. It searches, fetches, converts and '
         'builds nothing. The point is that the reading step decides nothing about meaning, so a later step '
         'can decode further from the saved sheet alone, and every value it uses can be traced back to its '
         'place in the text.\n'
         '\n'
         'The tree is kept, and a group is never guessed to be a dictionary. Each node is a group (its items '
         'in order, whether it was closed, its span), a choice (a name and its value) or a scalar that keeps '
         'both its value and the token it was written as; every span is in characters of native_text, '
         "zero-based and half-open. The module's docstring gives the reason: a SEQUENCE OF choices may "
         'legally repeat a name, and a dictionary would silently keep one of them. Only the typed parents '
         'the grammar defines as a SEQUENCE (the matrix, its final and intermediate data, the parameters and '
         'what lies under them) are projected to field dictionaries, by a table of field names and types '
         '(_TYPES); its comment says these are decoding types, not grading rules, and a field it does not '
         'list stays in the tree as written, as does an encoding the reader does not support. The query '
         'sequence is checked against the types of its own parts so that a wrong type is reported, but what '
         "native_pssm holds of it is the native value: a one-entry dictionary such as {'seq': [...]}, whose "
         'groups are ordered lists of one-entry dictionaries, which the master step decodes.\n'
         '\n'
         'Numbers stay as written and no default is filled in. A REAL written as a triple stays a list of '
         "three; a decimal becomes {'real_token': '2.5'}; a hex or bit string becomes {'encoding': 'hex' or "
         "'bits', 'token': ...}. The code's comment puts numerical validation and conversion in the separate "
         'calculator, so the reading step never decides that a number is finite, zero or representable. An '
         'absent isProtein or byRow is absent in native_pssm. Integers become integers, strings lose their '
         'quotes (a doubled quote becomes one), TRUE and FALSE become booleans, NULL becomes None. A record '
         "is found by its head (a name followed by '::='); PssmWithParameters (the matrix under pssm, the "
         "construction parameters under params) and Pssm alone are read; a record's key is the JSON list "
         '[artifact_key, record_ordinal], so it is found again by what it is.\n'
         '\n'
         'What could not be read is said, placed, and costs nothing else. Every fault is an issue {code, '
         'record_ordinal, field, character_span}: the code from a closed set, ISSUE_CODES, shared with every '
         'step that reads the sheet later (an issue with any other code raises ValueError); field a path '
         "such as 'pssm.query.seq.inst' or '$record'. Only the faults of the input as a whole "
         '(unsupported_format, text_encoding_invalid, empty_input) carry no span. Text before the first '
         "record head, or tokens left over after a record's value has closed, give asn_trailing_data with "
         'the span of that text. Each record is read from its own stretch of tokens, from its head to the '
         'next, so one broken record does not spoil another, except an unclosed quote, whose token runs to '
         'the end of the text. A record that breaks off (asn_truncated) or holds a token the grammar has no '
         "place for (asn_syntax_invalid, with the span of that exact token, as the code's comment asks) "
         'keeps the tree built up to the break, each open group marked incomplete, so the fields before the '
         'break are still decoded: a record cut off in its matrix still gives its query. Field faults are '
         'found while projecting: a wrong kind gives asn_field_type_invalid with the native value kept in '
         "place; a repeated name gives asn_duplicate_field and the field holds {'duplicate_fields': [every "
         'value in order]}, so none is chosen; an array left open gives asn_field_truncated. Required fields '
         "are the grammar's own (numRows and numColumns; scores, lambda, kappa and h of finalData; "
         "freqRatios of intermediateData; the envelope's pssm), and a matrix with neither data block gives "
         'asn_data_missing. A record of another type gives asn_type_unsupported and no row, and the next '
         "record is read. A record's issues stay on it and are copied into the sheet's list.\n"
         '\n'
         "The status says how much was read: 'complete' when a record was kept and nothing was reported; "
         "'partial' when a record was kept and any issue exists; 'incompatible' when no record could be kept "
         "or no record head was found; 'unavailable' for a format other than 'scoremat_asn_text', bytes that "
         'are not UTF-8 (native_text is then None), or text with no tokens. Bytes that are not a bytes '
         'object, or an empty format, artifact_key or source_ref, raise TypeError or ValueError before any '
         "reading: they are the caller's mistake, not a finding about the file. The same input check, "
         'identity and issue form serve the CLUSTAL master reader of this module. There are no fixed '
         'numbers.',
 'shows': 'from function_library.readers.blast_pssm_inputs import read_blast_pssm\n'
          "text = (b'Pssm ::= { isProtein TRUE, numRows 28, numColumns 3, query seq { inst { repr raw, mol "
          "aa, length 3, '\n"
          '        b\'seq-data iupacaa "MKV" } }, finalData { scores { 1, 2 }, lambda { 267, 10, -3 }, kappa '
          "{ 41, 10, -3 }, h { 14, 10, -2 } } }')\n"
          "sheet = read_blast_pssm(text, format='scoremat_asn_text', artifact_key='m1', "
          "source_ref='model.asn')\n"
          "row = sheet['pssms'][0]\n"
          "print(sheet['status'], row['native_pssm']['finalData']['lambda'], row['native_pssm']['query'])\n"
          "cut = read_blast_pssm(text[:-40], format='scoremat_asn_text', artifact_key='m1', "
          "source_ref='model.asn')\n"
          "print(cut['status'], [(i['code'], i['field']) for i in cut['issues']])\n"
          "print(cut['pssms'][0]['native_pssm']['query'])\n",
 'runs': 'python',
 'seen_in': (('readers/blast_pssm_inputs.py',
              'read_blast_pssm, _Reader (the partial tree kept on a break), _fields and _typed_value '
              '(projection by _TYPES, duplicates kept, wrong kinds kept), _native_value (untyped groups kept '
              'as ordered lists), ISSUE_CODES and _issue'),
             ('readers/blast_pssm_master_inputs.py',
              "the next step: reads native_pssm and the parser's issues, and finds a node's span again in "
              'native_record (_node_at)'),
             ('calculations/*_evidence_blast_pssm_calculators.py',
              "applies the grammar's defaults (isProtein's through _protein, imported from the master step; "
              "byRow's and scalingFactor's in its own code) and converts the REAL tokens from the same "
              'sheet, saying so in its definitions'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              'calls read_blast_pssm on the captured query_pssm and checkpoint_asn files and keeps every '
              'sheet; a saved parse that a supplied payload points into is accepted only when its schema, '
              'input_identity and native_text agree with the captured bytes (_check_parser_location)'),
             ('readers/*_evidence_native_blast_standard_database_metadata.py',
              'calls read_blast_pssm on the captured query model and keeps the sheet')),
 'leads_to': [('readers/lessons/blast_pssm_master_inputs/extract_blast_pssm_master_metadata/later_steps_decode_further_from_one_saved_sheet_and_the_query_is_bound_with_how_far_it_can_be_trusted.py',
               'What reads this sheet next and what each later step decides, and how a field this reader '
               'marked as faulty blocks only what lies under it.'),
              ('readers/lessons/blast_pssm_inputs/read_blast_msa_master/an_alignment_master_is_mapped_column_by_column_after_its_block_geometry_is_checked_line_by_line.py',
               'The other reader of this module, for when an existing library parser can do the reading: the '
               "file's own block layout is checked line by line first, so that the parser's failure is the "
               'last resort.'),
              ('calculations/lessons/sequence_homology_evidence_blast_pssm_calculators/calculate_blast_pssm_components/a_model_files_numbers_are_decoded_exactly_as_the_file_declares_and_what_cannot_be_held_is_withheld_with_its_reason.py',
               'Where the numbers this reader keeps unconverted are decoded: the real-number triples and '
               "decimal tokens turned into exact values as the file declares, with the grammar's defaults "
               'applied and said.')]}
