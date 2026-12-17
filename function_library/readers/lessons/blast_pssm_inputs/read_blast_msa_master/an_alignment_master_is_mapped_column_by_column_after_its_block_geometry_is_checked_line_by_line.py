LESSON = {'topic': 'Reading a multiple alignment so that every column is mapped to a position of one master row the '
          "caller chose, gaps of the master given no position and no sequence altered, with the text's block "
          'geometry checked line by line, each fault named and placed, before an existing library parser '
          'reads the rows',
 'use_when': 'a later step must put the positions of one sequence (the query a profile search starts from) '
             'onto the columns of a multiple alignment given as text, trusting that gaps, letter case and '
             'row order were not touched, and an existing library parser does the reading but its own '
             'failures say too little about what is wrong with the file',
 'files': ('task.py',),
 'says': "read_blast_msa_master(contents, format='clustal', artifact_key=..., source_ref=..., "
         'master_record_ordinal=..., ignore_master_for_profile=...) reads one CLUSTAL alignment into a '
         'sheet: the text and the identity of its bytes (sha256 and size), every row (record_ordinal, '
         "identifier, aligned_sequence, and ungapped_sequence with only '-' taken out), the number of "
         'alignment columns, and master_column_map, one entry per alignment column in order: '
         "alignment_column, master_position (None where the master has '-', otherwise 0, 1, 2 ... counting "
         "the master's own letters), the symbol, and uppercase_selected (an upper-case letter A to Z). The "
         "docstring states the contract it keeps: only '-' is a gap, case never changes a coordinate, and "
         'the master is a zero-based row number already resolved by the caller; the reader never looks a '
         'master up by name and never reorders rows. ignore_master_for_profile is kept exactly as given: it '
         'does not remove the master and, as the docstring says, does not emulate any weighting; it is a '
         'statement carried through for the step that builds the profile.\n'
         '\n'
         'The text is checked before the library parser is asked (_clustal_checks, which looks at lines and, '
         "as its docstring says, never assembles a row): the first line begins with 'CLUSTAL' and then white "
         "space or the end of the line (msa_header_invalid); a later line beginning with 'CLUSTAL' is a "
         'second alignment (msa_multiple_alignments, and the check stops); blank lines end a block; a '
         "conservation line (leading white space, only '*', ':', '.' and spaces) is passed over; every other "
         'line is a row of two fields, or three with a running count of digits last, else msa_row_invalid '
         'and the line is left out of the rest of the check; within a block all rows have one width '
         '(msa_inconsistent_widths), and every block has the identifiers of the first, in the same order '
         '(msa_block_membership_invalid); no row at all gives msa_alignment_missing at once, since the '
         "code's comment says the library iterator's loop over an empty header must not be entered. Each of "
         "these carries a span in the text: the line itself, or the block's first row for widths and "
         "membership; msa_alignment_missing has none. Any fault leaves the sheet 'incompatible' with no rows "
         "read and the text still in it. Only when the checks find nothing does Biopython's ClustalIterator "
         'read the rows; what it still cannot read (ValueError, AssertionError, IndexError or StopIteration) '
         'is reported once as msa_invalid_alignment, and not exactly one alignment out of it is '
         'msa_alignment_missing or msa_multiple_alignments; these three carry no span, nor do '
         'unsupported_format and text_encoding_invalid. The pattern: where a library parser exists, use it '
         'for the reading, but first check the properties the sheet depends on and name each fault found, so '
         "the parser's failure is the last resort.\n"
         '\n'
         "After the rows are read: msa_symbol_unsupported for a row holding anything but letters and '-', "
         'msa_duplicate_identifier for each row whose identifier occurs twice, msa_master_out_of_range when '
         'the ordinal is no row (rows kept, no map), msa_master_empty when the master has no letter. These '
         'have no span: the rows come from the library parser, which gives no place in the text. A negative '
         'or non-integer ordinal (a bool is refused) or a flag that is not a bool raises ValueError before '
         'reading, and the shared input check raises on bytes that are not bytes or an empty format, '
         "artifact_key or source_ref: these are the caller's mistakes.\n"
         '\n'
         'How this differs from the master of a saved scoring matrix (extract_blast_pssm_master_metadata), '
         'which a designer binding a query from either source must keep apart. The coordinate: here '
         "master_position counts only the master's letters, so positions after a gap continue from the last "
         "letter; there it is the matrix column's own number and is not renumbered after a gap. The status: "
         "here it is one word for the whole sheet, 'complete' only when no issue at all was found, else "
         "'incompatible' ('unavailable' for a format other than 'clustal' or bytes that are not UTF-8), with "
         "no 'partial'; the rows read are still in the sheet when the master or another row is at fault. "
         "There, each record's master has its own status. The consumer reads trust accordingly: the binder "
         'of searches against profile models (readers/*_evidence_native_blast_database_metadata.py) calls '
         "this reader only once an effective master ordinal is known, takes the master row's "
         'ungapped_sequence as the query candidate, and counts it compatible only when the whole sheet is '
         "'complete', so a duplicate identifier in another row leaves the master listed but unbound; the "
         'binding points back into the sheet at /master_column_map. The issue form and the closed set of '
         "codes are the scoring-matrix reader's. There are no fixed numbers; the two or three fields of a "
         "row are the format's own.",
 'shows': 'from function_library.readers.blast_pssm_inputs import read_blast_msa_master\n'
          'def read(text):\n'
          "    return read_blast_msa_master(text, format='clustal', artifact_key='a1', "
          "source_ref='aln.txt',\n"
          '                                 master_record_ordinal=0, ignore_master_for_profile=False)\n'
          "sheet = read(b'CLUSTAL W\\n\\nq   M-KV\\ns   MAKV\\n')\n"
          "print(sheet['status'], sheet['records'][0]['ungapped_sequence'], [(c['alignment_column'], "
          "c['master_position']) for c in sheet['master_column_map']])\n"
          "sheet = read(b'CLUSTAL W\\n\\nq   M-KV\\ns   MAK\\n')\n"
          "print(sheet['status'], sheet['records'], [(i['code'], i['character_span']) for i in "
          "sheet['issues']])\n"
          "sheet = read(b'CLUSTAL W\\n\\nq   M-KV\\ns   MAKV\\ns   MAKI\\n')\n"
          "print(sheet['status'], len(sheet['master_column_map']), [(i['code'], i['record_ordinal']) for i "
          "in sheet['issues']])\n",
 'runs': 'python',
 'seen_in': (('readers/blast_pssm_inputs.py',
              'read_blast_msa_master and _clustal_checks; the input check (_input), identity, issue form and '
              "ISSUE_CODES are shared with read_blast_pssm, whose status has 'partial' where this one has "
              'none'),
             ('readers/blast_pssm_master_inputs.py',
              'the master of a saved scoring matrix: per-record status, and master_position equal to the '
              'matrix column rather than a count of letters'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              "calls this reader with the effective master ordinal and the job's ignore flag; the master's "
              "ungapped_sequence is a query candidate, compatible only when the sheet's status is "
              "'complete'; the binding points to /master_column_map"),
             ('readers/similarity_search_blast_profile_inputs.py',
              'a search whose query is the master of an alignment or of a matrix is described with axis_kind '
              "'msa_master' or 'pssm_master'")),
 'leads_to': (('readers/lessons/blast_pssm_master_inputs/extract_blast_pssm_master_metadata/later_steps_decode_further_from_one_saved_sheet_and_the_query_is_bound_with_how_far_it_can_be_trusted.py',
               'The master of a saved scoring matrix, which a designer binding a query from either source '
               'must keep apart from this one: another coordinate, a status for each record, and how the '
               'binders read its trust.'),
              ('readers/lessons/blast_pssm_inputs/read_blast_pssm/a_nested_text_is_kept_as_a_located_tree_and_only_the_fields_its_grammar_defines_are_read_with_every_fault_placed.py',
               'The issue form, the closed set of codes and the input check this reader shares with the '
               "scoring-matrix reader of the same module, whose status has 'partial' where this one has "
               'none.'),
              ('readers/lessons/sequence_homology_evidence_native_blast_database_metadata/prepare_native_blast_database_inputs/supplied_facts_about_a_search_enter_through_a_table_of_kinds_and_a_closed_shape_are_lowered_to_captured_bytes_and_each_keeps_a_status.py',
               'How the caller settles the master row this reader is handed: taken from what is supplied '
               'only when exactly one is given and none was selected, more than one named as a conflict with '
               'none chosen, and the profile files parsed first so that their sheets can qualify it.'))}
