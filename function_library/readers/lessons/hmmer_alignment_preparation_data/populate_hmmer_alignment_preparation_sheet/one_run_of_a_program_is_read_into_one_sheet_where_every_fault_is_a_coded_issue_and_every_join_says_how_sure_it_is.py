LESSON = {'topic': 'Everything one run of an outside program left behind is read from the bytes handed over into one '
          "sheet: every record named by its file and place, the program's printed lines kept as printed, "
          'every fault a coded issue on the sheet, and every join between files saying how sure it is; two '
          'readers built this way for different programs, which join in two different ways',
 'use_when': 'building the reader that turns the files of one run of an outside program (what it took in, '
             'what it wrote, what it printed) into controlled data that later code checks and calculates '
             'from; deciding what such a reader may touch, what it does with a file whose size or digest '
             "disagrees with its record, whether a fault stops the reading, how it keeps the program's "
             'printed tables, and how it joins records of different files when a part may be missing, '
             'repeated or in disagreement',
 'files': ('task.py',),
 'says': 'The point: a run of an outside program is read into ONE sheet from the bytes the caller hands over '
         'and nothing else, and the sheet says everything a later judge needs: which files there were, what '
         'was read from each, what could not be read and why, and how far the records of different files '
         'agree. Nothing is guessed, nothing is dropped, and nothing is raised for a bad file (the alignment '
         'reader raises only for a --informat or --outformat setting that is not text, and an assertion '
         'stops it when what one of its own decoders returned, or the input decoding it made, fails its '
         'contract check); the later code (a calculation, a check, an Episode that reads the issues) decides '
         'what to do with what the sheet says. Two readers here are built this way: '
         'populate_hmmer_alignment_preparation_sheet, for a program that builds a profile model from an '
         'alignment and one that masks an alignment or maps its coordinates, and populate_hmmer_fm_sheet, '
         'for a program that builds a compressed index of sequences and one that searches that index for '
         'exact matches.\n'
         'What both do, in order.\n'
         '1. Only the bytes handed over. Each file arrives as the same pair in both readers: an occurrence '
         '(eight fields: id, direction, role, ordinal, artifact reference, SHA-256, size, completeness) and '
         'its content. The docstrings say what is not done: no file opened, no process run, nothing fetched, '
         "no model asked and nothing credited (the alignment reader's), nothing executed, repaired or "
         "certified (the index reader's). That is what lets the numbers be worked later from a saved sheet "
         'alone.\n'
         '2. A closed operation. The program and mode must be one of a fixed table (MODES here; three '
         'program and mode pairs in the index reader) with an engine version and settings; anything else is '
         'one issue and the sheet comes back with no records.\n'
         '3. Each file is checked as a record before it is read. A payload of the wrong shape, an invalid '
         'occurrence or an id seen before is reported and left out. A file whose size, digest or '
         'completeness disagrees with its occurrence is reported AND still read where its bytes can be read '
         'on their own: they are evidence whose reliability is now stated. The alignment reader reads such a '
         'file only in Stockholm or Pfam, whose reader needs no alphabet; in another grammar the alphabet '
         "would have to come from the mismatched bytes (the code's comment: it never acquires authenticated "
         'decoding facts from mismatched bytes), so the file is not read and its count stays None. With no '
         "--informat set, a file whose text begins '# STOCKHOLM 1.0' is taken as Stockholm: a framing test, "
         "never a guess from the file's extension (the code's comment).\n"
         "4. Every record and row read from a file has a key made of its file's occurrence id and its place "
         "('<occurrence>#alignment/<n>', '#build_summary/<n>', '#mapping/<n>', '#population/0'; "
         "'#segment/<n>', '#query/<n>', '#exactmatch_hit/<n>' in the index reader; a requested range, which "
         "comes from the settings, is 'request#interval/<n>'), and each record and printed row a locator "
         '(byte span, line span, record ordinal), so anything can be found again in the saved bytes. Joins '
         'name records by these keys, never by hashes and never by names.\n'
         "5. The program's printed lines are kept as printed. A line of a printed table becomes a row that "
         "keeps the raw line, its tokens and its locator, and says whether it read well (a 'valid' flag in "
         'the alignment reader, a state in the index reader). A token is a number only when the whole token '
         'is one; otherwise the value is None with the token kept, never zero and never a repaired value. A '
         'bad row is reported and kept. Where the mode changes what a number means, the row says it: a '
         'requested range and a mapping line carry their coordinate system (alignment or model, set by the '
         'mode), and a count line of the search carries its population (raw index intervals when the mode '
         'only counts, emitted locations otherwise).\n'
         '6. What was read is told apart from what was empty. Each alignment file, and the index, gets a '
         'population that says how much was decoded and whether that is all; a file that was not read has a '
         "count of None, never zero, and 'empty' is said only when the reading reached the end of the file. "
         'A file with a fault part way keeps its whole records before the fault (a text with a bad byte '
         'keeps the complete records before the byte; a cut binary keeps its whole blocks and rows). '
         'valid_alignment is the one test of when a read alignment may be used (complete, a valid header, a '
         'positive width, at least one row, every row as wide as the alignment with its geometry, symbols '
         'and identity checks true); the calculations and the preparation driver apply the same function. It '
         "looks at the record's own flags and not at its issues, so code that needs more checks the issues "
         'itself (the map reconstruction refuses a record that carries a weight or syntax issue).\n'
         "7. Every fault is one issue from issue(): a code from the file's closed ISSUE_CODES, the record "
         'key, the field, the stage and the values that were seen (the raw text, the count seen and '
         'expected, the digest supplied and computed). The details are facts and never an instruction. A '
         'code outside the list is a defect of the reader that no file can cause (one reader asserts, the '
         'other raises ValueError), so a new kind of fault is a code added to the list on purpose. The '
         "closed list is what lets another piece check what a reader wrote: the preparation job's failure "
         "report accepts the index reader's codes only if each is in its ISSUE_CODES, sorted and without "
         'repeats.\n'
         '8. A join says how sure it is, and a disagreement never makes a choice. A fact that a join '
         'compares is read only when exactly one place states it: gf_value and model_header give a value '
         'only when exactly one line of that tag is there, annotation only when the annotation passed its '
         'geometry check, finite accepts only a true int or float that is finite (a boolean is refused); '
         "'not stated', 'stated twice' and 'stated badly' all come out as no value. A row's weight is read "
         "the same way (one WT line, a number, not negative; 'present', 'missing' or 'incompatible'), and a "
         "weight on only some rows is 'weight_invalid' on the whole record.\n"
         'The variation: two ways to join, for two kinds of output.\n'
         'Join by position, with named checks (the alignment reader, for the model builder). The program '
         'writes one model per input alignment in order, so the i-th input alignment, the i-th model, the '
         'summary row whose idx is i+1 and the next resaved alignment are joined; with --singlemx and a '
         'one-row alignment that position takes no resaved alignment. A summary row is used only if exactly '
         "one row carries that idx. Each join holds 'qualifications', named checks that are True, False or "
         "None: the alignment is usable, the sequence counts, the alphabet, the model's NAME against -n or "
         "the alignment's ID (with --singlemx, the one row's name), its ACC against the alignment's AC, that "
         "the model's MAP rises within the alignment's width, the summary row's name, counts, lengths, "
         "validity and window, and that neither the input alignment's file nor the model file carries a "
         'digest, size or role fault. None means the fact to compare is not there; it is not a disagreement. '
         "The status is 'conflicting' if any check is False, 'validated' if none is and the alignment, the "
         "model and the summary row are all there, and 'unresolved' otherwise; a status other than validated "
         'puts an issue on the sheet carrying the whole qualifications, and a summary row that no join used '
         'is also reported. The calculation turns the three statuses into a check that passes, fails or is '
         "unknown, and marks its ratios incompatible for a conflicting join. Use this where the program's "
         'records follow its input in order and each side carries facts that can be compared.\n'
         'Join by text, with every candidate kept (the index reader, for the search). The search prints each '
         "query and the hits under it, and refers back to the input only by the query's text and the "
         "target's name. _associate_queries finds every mapping of the printed groups onto the input's query "
         'lines that keeps their order and matches their text, and keeps the whole set of candidates: '
         "'unique' if one, 'ambiguous' if several (two equal query lines make an ambiguity, and the sheet "
         "says so), 'unresolved' if none, with an issue unless unique and with hits. A hit's target name is "
         "looked up among the names of the index's segments the same way; with no decoded segments the "
         'sequence records are matched by name. Joining on the first line with the same text would pick one '
         'of several without saying so. Use this where the output names its source only by a text that may '
         'repeat in the input.\n'
         'What else was adjusted for each program. The model builder: the output must hold one model file '
         "and the caller supplies its extraction, which the reader runs again on the model's bytes and "
         "refuses if it is not equal (the code's comment: identity metadata alone cannot prove that supplied "
         'arrays match the bytes); the summary table is read from the summary file when -o was set or one '
         'was supplied, otherwise from the standard output; its header must be one of two exact forms (with '
         'or without a W column) and idx must count 1, 2, 3. The masking program: only the first alignment '
         "of the input is processed, so the first record's join is 'selected_first_record', each later one "
         "'unprocessed', with the issue 'first_record_only'; the requested ranges ('a-b' or 'a..b', 1 <= a "
         '<= b <= 2**32 - 1) are kept with their raw text; the two mapping modes read their mapping lines '
         'from the standard output, the i-th line set beside the i-th request with what was asked and what '
         'came back kept side by side and not compared there (the calculation compares them), and a '
         'different number of lines and requests is an issue. The index reader: the roles allowed are fixed '
         'for each operation and a role outside them is left out; the two statistics lines the search prints '
         'after it has freed its memory (occ calls, occ/sec) are labelled unsafe_post_free_statistic with '
         'the numerical state incompatible and an issue, so no number from them is used; lines are split on '
         "LF alone and a carriage return stays in the line (the code's comment: LF is the native query "
         'delimiter, and splitlines() would silently remove CR), so a query line with a CR is invalid and '
         'the fault says so, where the alignment reader splits its printed tables on any line end. Split on '
         'the delimiter the program itself reads where a stray character would change what the program did.\n'
         'Two smaller differences a designer copying either should know. A size or digest fault: the '
         "alignment reader's population says only how far decoding went, the fault stays an issue, the input "
         'reader makes no decoding facts from mismatched bytes, and the calculation fails its check of that '
         "file; in the index reader a size or digest fault makes the database's population 'invalid' once "
         'its header has been read and accepted. Issues of the readers called inside: the alignment sheet '
         "adds one only if no equal issue is there yet, while the index sheet adds the database's issues as "
         "they come, so the database's own size or digest fault is on that sheet twice.\n"
         'Fixed numbers: the 100 requested ranges, the 2**32 - 1 bound of a range and the 254 symbols of a '
         'query line decide only whether a row is reported invalid or over capacity; every row is kept as '
         'read and no choice of an Episode turns on them. The pairing by position and the idx counted from 1 '
         'are automatic code.',
 'shows': 'import hashlib\n'
          'from function_library.readers.hmmer_alignment_preparation_data import '
          'populate_hmmer_alignment_preparation_sheet, gf_value\n'
          'from function_library.readers.hmmer_fm_data import populate_hmmer_fm_sheet\n'
          'def item(oid, direction, role, content):\n'
          "    return {'occurrence': {'occurrence_id': oid, 'direction': direction, 'role': role, 'ordinal': "
          "0, 'artifact_ref': 'ref:' + oid,\n"
          "            'sha256': hashlib.sha256(content).hexdigest(), 'size_bytes': len(content), "
          "'completeness': 'complete'}, 'content': content}\n"
          "src = b'# STOCKHOLM 1.0\\nseq1 ACGT\\nseq2 AC-T\\n//\\n'\n"
          "out = b'# STOCKHOLM 1.0\\nseq1 ACGT\\nseq2 AC-T\\n#=GC MM mm..\\n//\\n'\n"
          "op = {'program': 'alimask', 'mode': 'mask_alignment', 'engine_version': '3.4', 'settings': "
          "{'--alirange': '1-2', '--dna': True}}\n"
          "sheet = populate_hmmer_alignment_preparation_sheet(operation=op, inputs={'alignment': "
          "[item('in0', 'input', 'alignment', src)]},\n"
          "    outputs={'masked_alignment': [item('out0', 'output', 'masked_alignment', out)]})\n"
          "print([issue['code'] for issue in sheet['issues']], [row['kind'] for row in "
          "sheet['native_rows']])\n"
          "cut = item('in0', 'input', 'alignment', src)\n"
          "cut['content'] = src + b'x'\n"
          "print([issue['code'] for issue in populate_hmmer_alignment_preparation_sheet(operation=op, "
          "inputs={'alignment': [cut]}, outputs={})['issues']][:2])\n"
          "print(gf_value({'original_events': [{'kind': 'GF', 'tag': 'AC', 'value': 'A1'}, {'kind': 'GF', "
          "'tag': 'AC', 'value': 'A2'}]}, 'AC'))\n"
          "contract = {'format': 'hmmer_fm_3_4', 'engine_version': '3.4', 'byte_order': 'little', "
          "'uint8_bytes': 1,\n"
          "            'uint16_bytes': 2, 'uint32_bytes': 4, 'uint64_bytes': 8, 'int32_bytes': 4}\n"
          "search = {'program': 'hmmerfm-exactmatch', 'mode': 'locations', 'engine_version': '3.4', "
          "'settings': {}}\n"
          'fm = populate_hmmer_fm_sheet(operation=search, producer_contract=contract,\n'
          "    inputs={'queries': [item('q', 'input', 'queries', b'ACGT\\nACGT\\n')], 'fm_database': "
          "[item('d', 'input', 'fm_database', bytes(10))],\n"
          "            'source_sequences': [item('s', 'input', 'source_sequences', b'>a\\nACGT\\n')]},\n"
          "    outputs={'hits': [item('h', 'output', 'hits', b'ACGT\\n   3 f a\\n')], 'stdout': [item('so', "
          "'output', 'stdout', b'')],\n"
          "             'stderr': [item('se', 'output', 'stderr', b'')]})\n"
          "group = fm['associations']['query_groups'][0]\n"
          "print(group['state'], len(group['query_record_keys']), "
          "fm['associations']['hit_targets'][0]['state'])\n",
 'runs': 'python',
 'with': ('issue', 'valid_alignment', 'gf_value', 'model_header', 'annotation', 'finite'),
 'seen_in': (('readers/hmmer_alignment_preparation_data.py',
              'the plainer of the two: populate_hmmer_alignment_preparation_sheet is the whole path, with '
              'the file checks before any reading and the branch on the program; _summary, _requests and '
              '_mapping keep the printed tables as rows; _build_associations is the join by position with '
              'its qualifications; issue, valid_alignment, gf_value, model_header, annotation and finite are '
              'the shared small pieces; _population gives an unread file a count of None'),
             ('readers/hmmer_fm_data.py',
              'the same sheet for a building and a searching program: populate_hmmer_fm_sheet with its fixed '
              'roles per operation; _associate_queries and the hit-target loop at its end are the join by '
              'text with every candidate kept; _lines splits on LF alone; _diagnostics labels the statistics '
              'printed after memory is freed; issue raises ValueError for a code outside the list and its '
              'detail holds facts only'),
             ('readers/hmmer_model_data.py',
              "_occurrence_valid is the check of the eight fields of a file's record that the alignment "
              "reader applies first; extract_hmmer_models is run again on the model's bytes to check the "
              'extraction the caller supplied'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              'the numbers are worked from the saved sheet only: it imports valid_alignment, gf_value, '
              'model_header, annotation and finite, fails its check of a file with a size, digest or role '
              "fault, and turns a join's status into a check that passes, fails or is unknown"),
             ('tools/native_hmmer_preparation_driver.py',
              "the preparation job's preflight does not call the sheet reader: before the masking program "
              'maps alignment to model coordinates it reads the input with read_hmmer_alignment_input and '
              'applies valid_alignment to its first record; for the search it applies the same 254-symbol '
              'cut to each query line, and is stricter than the reader (a final LF, and A, C, G or T in '
              'either case, no U)'),
             ('acquisition/native_hmmer_preparation_acquisition.py',
              "a failure report may carry the index reader's codes only if each is in its ISSUE_CODES, "
              'sorted and without repeats')),
 'leads_to': (('readers/lessons/hmmer_alignment_preparation_data/alimask_map_context_valid/a_fact_the_bytes_in_hand_cannot_settle_is_carried_as_a_closed_operand_and_checked_where_it_is_received_never_found_again.py',
               "The facts this sheet needs from elsewhere (the input's alphabet, the program's identity, the "
               'byte layout, the files an index was built from) and how each is checked where it is '
               'received.'),
              ('readers/lessons/hmmer_fm_data/extract_hmmer_fm_database/a_binary_file_is_read_by_a_declared_layout_bounded_by_its_bytes_and_proved_consistent_before_native_code_trusts_it.py',
               "The binary index inside the index reader's sheet, whose population and issues the sheet "
               'copies.'),
              ('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/a_reader_binds_the_bytes_picks_the_grammar_and_the_alphabet_and_checks_the_decoder_s_envelope_before_use.py',
               'The reading of the input alignment that this sheet hands to the input reader.'),
              ('readers/lessons/hmmer_model_data/extract_hmmer_models/the_model_extraction_is_the_one_envelope_for_three_encodings_and_is_checked_against_its_bytes_before_it_is_used.py',
               "The model extraction the builder's sheet runs again on the model's bytes and compares with "
               'the one supplied.'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/what_a_program_did_is_worked_out_again_from_its_saved_sheet_and_every_agreement_with_what_it_printed_is_a_check_that_may_be_unknown.py',
               'The other side of the sheet: how the saved sheet is read back into numbers and into checks '
               'that pass, fail or are unknown.'))}
