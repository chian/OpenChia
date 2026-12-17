LESSON = {'topic': 'A binary file written by an outside program is decoded under a layout the caller declares, '
          'bounded by the bytes that are really there so that a short file keeps what it held, and then '
          'proved consistent from its decoded data alone, for everything a native reader would trust, before '
          'that reader is called',
 'use_when': 'decoding a binary file of an outside program (an index, a database, a table of offsets) into '
             'controlled data when the byte order and integer widths belong to the machine that wrote it, '
             'when the file may be cut short or carry hostile counts, and when it will afterwards be handed '
             "to native code that follows the file's own numbers as memory positions and is not safe against "
             'a bad file',
 'files': ('task.py',),
 'says': 'The point: extract_hmmer_fm_database reads the whole bytes of one index file into one dict (the '
         'header, every sequence segment with its name strings, every ambiguity range, every block with its '
         "arrays, and a population that says how far the decoding got: 'unsupported', 'invalid', 'partial' "
         "or 'decoded', whether it is complete, how many segments, ranges and blocks were decoded, whether "
         'the body was read to its end), and it proves the decoded index consistent before anything native '
         'touches it. It runs no program, repairs nothing and certifies nothing; every fault is a coded '
         'issue on the result, and a bad file raises nothing (only content that is not bytes raises '
         'TypeError). It is a path of three steps.\n'
         '1. The layout is declared, never guessed. The byte order and every integer width come from '
         'producer_contract, and a contract that is not exactly the declared format and version is refused '
         "before a byte is read; the file's suffix and the reading machine are not used, because the same "
         'bytes mean something else under another byte order. The occurrence (id, role, size, digest, '
         'completeness) is checked against the bytes first: a size or digest that does not match, or a '
         'capture marked partial or of unknown completeness, is reported, and the population can then never '
         'be called complete.\n'
         "2. What is read is bounded by what is there. Every count comes from the file, and the code's "
         'comment says iteration is bounded by successful reads, so hostile counts cannot allocate '
         'count-sized lists or run that many iterations when the bytes are absent: each read fails when its '
         'bytes are not there and the reader stops with one reason (truncated_header, truncated_segment, '
         'truncated_ambiguity, truncated_block, truncated_array). An array decodes as many whole rows as the '
         'bytes hold, and a short last array keeps those rows with complete false and the count it expected; '
         'a file cut in its third block still hands back its segments, its first two blocks and the whole '
         "rows of the third, and its population is 'partial', not empty. Both alphabets of the format are "
         'decoded (nucleotides two bits a symbol, protein one byte a symbol). Header values the format '
         'cannot have (a suffix-array sampling rate or small checkpoint spacing, freq_cnt_b, that is not a '
         'power of two, a small checkpoint spacing outside 32 to 4096, a large one other than 65536, the '
         'wrong symbol count or bit width) give invalid_header and stop. Strings are read by their stated '
         'length and must end in one NUL with none inside; text is decoded as latin1, which loses no byte.\n'
         '3. The decoded index is checked for everything the native reader would trust. When the body was '
         'read to its end, _native_structure_issues rebuilds from the decoded values what a good index must '
         'satisfy and compares: block lengths and that each block holds a sequence (native_index_bounds); '
         'that the forward blocks cover the segments and ranges without gap or overlap '
         '(native_metadata_partition); that each reverse block is the pair of a forward one '
         '(native_block_pair); that segments lie inside their block, follow one another and stay within the '
         'total (native_segment_bounds); that ambiguity ranges lie inside the block and rise '
         '(native_ambiguity_bounds); that the symbols decode and the sentinel is where the header says '
         '(native_bwt_invalid). Then the numbers the native reader uses as memory positions are rebuilt from '
         'the symbols and compared row by row: both checkpoint tables of counts (native_counter_invalid) and '
         "the sampled suffix-array values (native_sa_invalid). The code's comment says why exactly: "
         'checkpoints are memory indices in the native walk, not just scores, and a fabricated row inside '
         'its range can still make the walk loop. So the reader builds the last-to-first mapping from the '
         'symbols and walks it once, and requires that it visits every row exactly once, returns to the '
         'start and spells the stored text, meeting the stored samples at the right steps. Every fault is '
         'collected with the record it is about, so one report names every block that is wrong. The step is '
         'left out for a file cut short or with trailing bytes.\n'
         'Readable here and safe for the native reader are said apart. A protein index is decoded but marked '
         'dna_reader_incompatible, because the native reader is for nucleotide indexes only; a nucleotide '
         'header whose sampling rate is above 10000 or whose small checkpoint spacing is not a multiple of '
         '64 is decoded fully, its metadata says the native reader is not compatible, and '
         "native_reader_header_incompatible is added. The population is 'invalid' for a fault of the "
         'occurrence, size, digest, the header, a string, a block, a symbol, trailing bytes or any fault of '
         "the native structure, 'partial' for a file that is only short, and complete only when the body was "
         'read to its end, the capture was complete and none of those faults is there. The issue codes of '
         'step 3 are kept as their own named set (NATIVE_STRUCTURE_ISSUE_CODES), so the code that decides '
         "'invalid' tests that whole group at once.\n"
         'The circumstance: the native code is a separate program or library that is not safe against a bad '
         'file, and the file comes from a place that was not checked. The preparation job decodes the index '
         'first and refuses to call the native reader when the metadata is not compatible, the population is '
         'not complete or any issue was found, so this check is what stands between a bad file and the '
         'native call. Where the consumer of a file is itself safe against bad input, the bounded decoding '
         'of steps 1 and 2 is the part to copy.\n'
         'Fixed numbers: none takes a decision from an Episode; all are in automatic code. The 34 bytes of '
         'the header, the record layouts, 65536 for the large checkpoint spacing (and the modulus of the '
         'small counters, as the file keeps them) and the range 32 to 4096 of the small checkpoint spacing '
         'are the declared format; a block length below 1 or above 0xFFFFFFFF is invalid_block and stops the '
         'reading, and a block length outside 2 to 0x7FFFFFFF or a target id above 0x7FFFFFFF is a fault of '
         "the native structure; the native reader's two limits (a sampling rate above 10000, a small "
         'checkpoint spacing not a multiple of 64) are what dna_reader_compatibility is set from.',
 'shows': 'import hashlib\n'
          'from function_library.readers.hmmer_fm_data import extract_hmmer_fm_database, '
          'NATIVE_STRUCTURE_ISSUE_CODES, ISSUE_CODES\n'
          'content = bytes(10)\n'
          "occurrence = {'occurrence_id': 'db', 'direction': 'output', 'role': 'fm_database', 'ordinal': 0, "
          "'artifact_ref': 'x', 'sha256': hashlib.sha256(content).hexdigest(), 'size_bytes': 10, "
          "'completeness': 'complete'}\n"
          "contract = {'format': 'hmmer_fm_3_4', 'engine_version': '3.4', 'byte_order': 'little', "
          "'uint8_bytes': 1, 'uint16_bytes': 2, 'uint32_bytes': 4, 'uint64_bytes': 8, 'int32_bytes': 4}\n"
          'r = extract_hmmer_fm_database(content, occurrence=occurrence, producer_contract=contract)\n'
          "print(r['population']['state'], r['population']['complete'], [i['code'] for i in r['issues']])\n"
          'bad = extract_hmmer_fm_database(content, occurrence=occurrence, producer_contract={})\n'
          "print(bad['issues'][-1]['code'], bad['population']['state'], NATIVE_STRUCTURE_ISSUE_CODES <= "
          'ISSUE_CODES)\n',
 'runs': 'python',
 'seen_in': (('readers/hmmer_fm_data.py',
              'extract_hmmer_fm_database with _Reader (take, unpack, and array, which keeps whole rows of a '
              'short tail) and _native_structure_issues, called from finish() only when the body is '
              'complete'),
             ('tools/native_hmmer_preparation_driver.py',
              '_preflight_exactmatch decodes the index and refuses the native reader when the metadata is '
              'not compatible, the population is not complete or any issue was found, putting the sorted '
              'issue codes in the failure it records')),
 'leads_to': [('readers/lessons/hmmer_alignment_preparation_data/populate_hmmer_alignment_preparation_sheet/one_run_of_a_program_is_read_into_one_sheet_where_every_fault_is_a_coded_issue_and_every_join_says_how_sure_it_is.py',
               'The sheet of the whole run that holds this index and copies its issues, makes its population '
               "invalid on a size or digest fault, and joins the search's hits to the index's segments by "
               'name with every candidate kept.'),
              ('readers/lessons/hmmer_alignment_preparation_data/alimask_map_context_valid/a_fact_the_bytes_in_hand_cannot_settle_is_carried_as_a_closed_operand_and_checked_where_it_is_received_never_found_again.py',
               'The declared layout as one case of a fact carried to a reading as a closed record and '
               'checked where it is received, never found again from the bytes or the machine.')]}
