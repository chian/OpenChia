LESSON = {'topic': 'A reader of a file an outside program will read hands back what it read, every value and fault '
          'addressed by the bytes it stands on, stops at the first fault with one diagnostic from a closed '
          "list, and keeps 'refused', 'cannot say' and 'nothing there' apart",
 'use_when': "writing any reader that turns an outside program's input or output into controlled data that "
             'later steps will trust or cite; deciding whether a bad file raises or is reported, what '
             "survives a failed read, how a fault is written so a caller can route on it, and how 'the file "
             "is wrong', 'the reader cannot say what the program would do' and 'there was nothing to read' "
             'are told apart so that unknown is never counted as zero',
 'files': ('task.py',),
 'says': "The point: a reader of a file never raises for a bad file. It hands back one envelope: 'records' "
         "(what it read, with its rows), the faults, 'end_state' (how the read ended), 'next_byte_offset' "
         "(where it stopped) and 'trailing_range' (the bytes it did not consume, None when it consumed the "
         'file whole). Everything in it is addressed by byte in the original file and every fault is one '
         'diagnostic in one closed form, so the caller goes on with the part that is good, knows exactly '
         'what was not read and why, and a later check can find every value and every fault again in the '
         'bytes. Only misuse of the call raises ValueError with a fixed text: content that is not bytes, a '
         "format the reader does not read, an alphabet other than 'amino', 'DNA' or 'RNA', a diagnostic "
         "built wrongly. That is the caller's code at fault, not the file. The three alignment decoders "
         '(FASTA-like, block, PHYLIP) and the alphabet probe are all built this way.\n'
         'One address, the byte, from the first step to the check:\n'
         '1. Lines. iter_native_alignment_lines splits the bytes into physical lines and decodes nothing: '
         'each line has its number (from 1), its start, the end of its content, its end with the terminator, '
         'and its content bytes. A line ends at LF or CRLF only; a bare CR, a vertical tab or a form feed '
         "stays in the line as a byte. The lines tile the file with no gap (one line's end is the next one's "
         'start), a final terminator makes no extra line, a blank line in the middle is a line with no data, '
         'and an empty file has no lines. Text is made afterwards, by the reader that needs it, with '
         "surrogate escapes, so a byte that is not text is kept; a row's name also keeps its hex "
         "('name_bytes_hex'). A format whose line rule differs (a bare CR ending a line) needs its own "
         'splitter.\n'
         '2. Events. Every line a reader consumes becomes an event: its kind (header, sequence, blank, '
         'consensus, annotation, comment, dimensions, or invalid for a line a fault stopped on), its row, '
         "its raw bytes, its line number and byte span. A record's events follow one another with no gap "
         "from the record's start to its end.\n"
         "3. Segments. Beside 'aligned_sequence' each row keeps the stretches it was made of: the event, the "
         'byte span, the column span in that line, the span in the aligned row, an operation and a basis, '
         "the text as read and as it stands. The operations are four: 'copy' (the byte kept), 'ignore' (a "
         "format byte that takes no column, such as padding or the name), 'symbol_alias' (a byte that stands "
         "for another character, such as a NUL read as X for amino acids and N otherwise) and 'native_gap' "
         "(a column the format makes, with no bytes, filled with '-'). The basis says whether a stretch "
         "rests on the input ('input_symbol', 'input_ignored') or on the format's rule ('a2m_insert_slot', "
         "'selex_physical_columns'). The aligned sequence is exactly the decoded texts joined, so nothing in "
         'the result lacks a reason that can be looked up, and what the format added is told apart from what '
         'the file held. Each decoder gathers spans while reading and makes the aligned text once at the end '
         '(the FASTA and PHYLIP readers grow one segment while the same operation runs on one line); the '
         "FASTA reader's comment gives the reason: no growing join at each byte.\n"
         '4. The fault. alignment_input_diagnostic is the one constructor every decoder and the alphabet '
         'probe use: a code, three ordinals (which record, row and event; each may be absent), a byte start '
         'and end, and details (what was expected, what was found, and for a stray byte or token its hex). '
         'Its span is the line of its event unless the reader narrows it to the byte or token; a fault with '
         'no line to stand on (the file ended) has the zero-width span of where the reader stood (in the '
         'PHYLIP and block readers; the FASTA reader always has a line). It is filed in the record and, when '
         "it belongs to a row, in that row too, and the record's state is set at the same moment. The "
         "probe's diagnostics carry no ordinals. The list of codes is closed and falls into kinds: the shape "
         'of rows and columns (row_count_mismatch, row_order_mismatch, column_count_mismatch, '
         'block_geometry_mismatch, a2m_consensus_count_mismatch, phylip_dimension_invalid, '
         'annotation_order_mismatch, annotation_cardinality_mismatch, missing_consensus_line, '
         'psiblast_case_conflict), bytes that are not allowed (invalid_header, missing_name, '
         'invalid_name_byte, invalid_sequence_byte), nothing there (empty_alignment, empty_sequence), and '
         'native_source_semantics_unestablished. A code outside the list, a position that is not a true '
         'non-negative int, an end before its start, an expected or found value that is neither an int nor a '
         'text, or a token that is not even-length lower-case hex raises; no malformed fault is ever built. '
         'Because the checker rebuilds every diagnostic through this constructor and demands equality, a '
         'caller can route on the code.\n'
         '5. The check. native_alignment_batch_valid splits the original bytes again with the same splitter '
         "and demands that each event equals the line at its start, that each segment's source text is those "
         'very bytes, and that each fault lies inside the event it names; it repeats no reading (see the '
         'lesson on the validators).\n'
         'The reader stops at the first fault. It does not skip a bad line, repair, or put a placeholder for '
         'a bad byte: the valid text before the bad byte stays in the row (in every grammar but A2M, below) '
         'and the byte is reported.\n'
         'The outcomes, told apart:\n'
         "- read to the end: record 'complete', native status 0;\n"
         "- refused as the program would refuse it: 'parse_error', the record 'partial' if rows were begun "
         "and 'invalid' if none, native status 7;\n"
         "- the reader cannot say what the program would do: 'source_semantics_unestablished' in the record "
         'and the end state, and no native status; a caller treats it as unavailable, never as wrong;\n'
         "- nothing there: no record, end state 'eof', and one 'empty_alignment' spanning the whole file "
         'with actual 0;\n'
         "- accepted by the program but unusable downstream: status 0 with the record 'invalid' and a "
         'diagnostic (an A2M file of zero columns, a block file read to its end with no column or no row, a '
         'PHYLIP alignment the program closes at a width other than the declared one while more text '
         "follows, or whose last sequential row ends the file at another width). The FASTA reader's comment "
         'says why: the program accepts it, numerical steps cannot use it.\n'
         'Calling an unknown case malformed would claim the file is wrong when only the reading is unknown; '
         "calling it empty would count unknown as zero. The caller keeps the same line: the input's reader "
         "state becomes 'complete', 'partial', 'unavailable' (no usable record and the end state "
         "'alphabet_undetermined' or 'source_semantics_unestablished') or 'invalid', and an input with no "
         "record is 'alignment_empty' only when the alphabet is known and the end state is 'eof', else "
         "'alignment_decoding_unavailable'.\n"
         "Where 'cannot say' falls. A byte of 128 or more is 'unestablished' exactly where the program hands "
         'it to a C character-class test, whose result for such a byte its source does not fix: the white '
         'space before a FASTA line, the structural pass over an A2M row, the name and token scans of '
         "PSI-BLAST and Clustal lines and PSI-BLAST's case test, the scan for a SELEX line's right edge, the "
         'numbers of a PHYLIP header and its names, and the alphabet probe. Where the program only looks the '
         'byte up in its table of symbols (inside an AFA row, a PHYLIP sequence, the data of a SELEX line) '
         "the same byte is an illegal symbol and is refused as 'invalid_sequence_byte'. The other 'cannot "
         "say' cases are of the same kind, behaviour the program's source does not establish: a NUL or a "
         "lower-case 'o' in an A2M row; a lower-case insertion beyond the room a first A2M row with no "
         "consensus column allotted; a block with more rows than the program's row storage holds; a SELEX "
         'block with no sequence row, with no data after the name on its first line, or with a negative data '
         "width; a PHYLIP row or column count of zero or less; a letter count past the program's integer. "
         'SELEX annotation text holding a NUL or a byte of 128 or more does not stop the read: the '
         'annotation is marked not valid and a diagnostic is added beside it.\n'
         'What survives a failed read differs by reader, and a caller reads it from the record:\n'
         '- AFA: rows keep their aligned text and segments up to the fault; rows finished before it stay '
         'valid in geometry, only the faulting row is marked not valid.\n'
         '- A2M: its columns are known only when every row has been read, so a failed read has no aligned '
         'row (aligned_sequence None) and no segment.\n'
         '- The block formats: the rows read so far are kept, but every row and every annotation is marked '
         "not valid in geometry; after a 'cannot say' stop a row with nothing read has aligned_sequence None "
         "and not ''.\n"
         '- PHYLIP: a file may hold several alignments; a later bad one ends the read but does not erase an '
         'earlier complete one, and a row is valid in geometry only when its symbols are valid and its '
         'length is the declared width and the width read.\n'
         "- The FASTA reader copies its record's diagnostics into the batch's list; the block and PHYLIP "
         "readers keep them in the records only (the batch's list holds only 'empty_alignment'). Read faults "
         'from the records to treat all readers alike.\n'
         '- After some SELEX faults (a bad symbol, annotation order or count, a row name that does not '
         "match) 'next_byte_offset' is set back to the end of the faulting line's content, before its line "
         'ending, as the program does, so it says where a continuing reader would be.\n'
         'Circumstance: a file whose partial read is still worth keeping, read for later steps that must not '
         'act on a guess. Raising is right only for misuse of the call.\n'
         'Fixed numbers: the native statuses 0 and 7, the byte 128, the row storage of 16 doubled as rows '
         "come, and the codes are the outside program's own behaviour recorded; LF and CR are the line rule. "
         'None takes a decision from an Episode.',
 'shows': 'from function_library.readers.hmmer_alignment_input_types import alignment_input_diagnostic, '
          'iter_native_alignment_lines\n'
          'from function_library.readers.hmmer_alignment_input_fasta import decode_native_fasta_alignment\n'
          'from function_library.readers.hmmer_alignment_input_blocks import decode_native_block_alignment\n'
          'from function_library.readers.hmmer_alignment_input_phylip import decode_native_phylip_alignment\n'
          '\n'
          'assert [(l.byte_start, l.content_end, l.byte_end) for l in '
          "iter_native_alignment_lines(b'a\\r\\nb\\x0bc\\n')] == [(0, 1, 3), (3, 6, 7)]\n"
          "short = decode_native_fasta_alignment(b'>a\\nAC-GT\\n>b\\nACG\\n', declared_format='afa', "
          "alphabet='DNA')\n"
          "record, fault = short['records'][0], short['diagnostics'][0]\n"
          "assert (short['end_state'], record['reader_state'], record['native_status_equivalent'], "
          "fault['code']) == ('parse_error', 'partial', 7, 'column_count_mismatch')\n"
          "assert record['events'][fault['event_ordinal']]['locator']['byte_start'] == fault['byte_start']\n"
          "assert [row['aligned_sequence'] for row in record['rows']] == ['AC-GT', 'ACG']\n"
          "unknown = decode_native_fasta_alignment(b'>a\\nAC\\x00GT\\n', declared_format='a2m', "
          "alphabet='DNA')\n"
          "assert (unknown['end_state'], unknown['records'][0]['native_status_equivalent']) == "
          "('source_semantics_unestablished', None)\n"
          "refused = decode_native_fasta_alignment(b'>a\\nAC\\xc3GT\\n', declared_format='afa', "
          "alphabet='DNA')\n"
          "assert refused['diagnostics'][0]['code'] == 'invalid_sequence_byte'\n"
          "bad = decode_native_block_alignment(b'a  ACD\\nb  AC#\\n', declared_format='psiblast', "
          "alphabet='amino')\n"
          "assert bad['records'][0]['rows'][1]['aligned_sequence'] == 'AC' and bad['diagnostics'] == []\n"
          "assert not any(row['geometry_valid'] for row in bad['records'][0]['rows'])\n"
          "empty = decode_native_phylip_alignment(b'\\n\\n', declared_format='phylip', alphabet='DNA')\n"
          "assert (empty['end_state'], empty['records'], empty['diagnostics'][0]['code']) == ('eof', [], "
          "'empty_alignment')\n"
          'try:\n'
          "    alignment_input_diagnostic('looks_wrong')\n"
          "    raise SystemExit('an unknown code was accepted')\n"
          'except ValueError:\n'
          '    pass\n'
          "print(fault['byte_start'], fault['byte_end'], short['next_byte_offset'])\n",
 'runs': 'python',
 'with': ('iter_native_alignment_lines', 'NativeAlignmentLine'),
 'seen_in': (('readers/hmmer_alignment_input_types.py',
              'the same for every reader: iter_native_alignment_lines gives the byte address, '
              'alignment_input_diagnostic is the one closed form of a fault and refuses misuse'),
             ('readers/hmmer_alignment_input_fasta.py',
              "event() fixes each line's locator; stop() defaults the fault's span to its event, files it in "
              "record and row, and sets 'parse_error' with status 7 or 'unestablished' with none; "
              '_append_source_segment merges stretches and _finish_segments makes the text once; particular: '
              "the batch repeats the record's diagnostics, AFA keeps earlier rows valid, A2M keeps no "
              "aligned row on failure, a zero-column A2M record is 'invalid'"),
             ('readers/hmmer_alignment_input_blocks.py',
              'take() keeps each line as an event; stop() records the one diagnostic and raises '
              '_DecodeStopped to end the read; particular: result() marks every row and annotation not valid '
              'after a stop and leaves None for a row with nothing read, the SELEX reset of the offset, the '
              "row storage of 16 doubling, a SELEX annotation's bad byte only marks it not valid"),
             ('readers/hmmer_alignment_input_phylip.py',
              'event(), diagnostic() and fail() do the same; particular: a fault with no event takes the '
              "cursor as its span, several records per file, finish_rows sets a row's geometry from the "
              'declared width'),
             ('readers/hmmer_alignment_input_alphabet.py',
              "the probe's faults are the same form with no ordinals: an unreadable byte (expected "
              "'ascii_ctype', the byte, its hex) and a count past the program's integer"),
             ('readers/hmmer_alignment_input_validation.py',
              '_events compares each event with the original line, _diagnostic_shape rebuilds a fault '
              'through the constructor, _diagnostic checks its span, ordinals and token, '
              'native_alignment_batch_valid checks the empty case and that the end state agrees with the '
              'last record'),
             ('readers/hmmer_alignment_preparation_data.py',
              "_input_reader_state turns the end state and the records into 'complete', 'partial', "
              "'unavailable' or 'invalid'; read_hmmer_alignment_input says 'alignment_empty' only for a "
              "known alphabet and 'eof'; _native_alignment_record keeps the decoder's rows, events and "
              'faults whole')),
 'leads_to': [('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/a_reader_binds_the_bytes_picks_the_grammar_and_the_alphabet_and_checks_the_decoder_s_envelope_before_use.py',
               'The whole path this envelope is the middle step of.'),
              ('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/one_call_and_one_envelope_for_every_alignment_grammar_and_what_each_grammar_adjusts.py',
               'What each grammar frames and derives, and where its own faults come from.'),
              ('readers/lessons/hmmer_alignment_input_validation/input_decoding_valid/saved_facts_are_checked_by_closed_validators_in_layers_from_the_bytes_up_to_the_whole_sheet_and_newer_facts_stay_optional.py',
               'How the envelope is checked against the true bytes before anyone uses it.'),
              ('readers/lessons/hmmer_alignment_preparation_data/populate_hmmer_alignment_preparation_sheet/one_run_of_a_program_is_read_into_one_sheet_where_every_fault_is_a_coded_issue_and_every_join_says_how_sure_it_is.py',
               'The same rule one level up, for a whole run of a program: nothing is raised for a bad file, '
               'and every fault is one issue with a code from a closed list on one sheet.')]}
