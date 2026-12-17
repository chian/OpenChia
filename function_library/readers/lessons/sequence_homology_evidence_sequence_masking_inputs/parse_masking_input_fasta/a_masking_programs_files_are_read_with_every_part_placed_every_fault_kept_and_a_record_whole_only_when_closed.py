LESSON = {'topic': "Reading a masking program's files (the sequences it was given and what it wrote) into records "
          "that keep each part's exact text and place, keep every fault beside what could be read, and count "
          'a record whole only when something closes it; one copy of the readers for each kind of evidence, '
          'one copy cut to the checking half',
 'use_when': 'reading the input and the output of an outside program that marks stretches of a sequence, '
             'when later steps must point at the exact line and byte a fact came from, must tell a bad '
             'record from an empty one and a cut-off file from a whole one, and must never rest on a '
             'repaired or guessed value; also when deciding which half of such a reader a design that only '
             'checks saved results needs',
 'files': ('task.py',),
 'with': ('preflight_masking_input_fasta',
          'parse_sequence_masking_output',
          'populate_sequence_masking_sheet'),
 'says': 'The point: every file of the run is read into controlled records in which each part keeps its '
         'exact text and its place in the file, every fault is a named failure kept beside what could be '
         'read, nothing is repaired, guessed or dropped, and a record counts as whole only when something '
         'closes it. A bad file is a value with failures; only a wrong call (content that is not bytes, a '
         'descriptor of the wrong role or direction, bytes that do not match it, a format or molecule '
         "outside the form's tables) raises ContractError.\n"
         '\n'
         'Bytes and their descriptor. No function opens a file. The host captures each file and hands over '
         'its bytes with a descriptor (an occurrence: id, direction, role, ordinal, sha256, size, '
         "completeness); a reader checks that the size and sha256 of the bytes are the descriptor's, and "
         "that is all it settles about them: the module says that who produced the bytes is the host's to "
         'establish.\n'
         '\n'
         'The input sequences (parse_masking_input_fasta). The lines are cut into header blocks before '
         'anything is normalized (_blocks): the header as written, the line a record starts and ends on, the '
         'byte offset of its header. Each record keeps its sequence twice: original_sequence, the letters as '
         'written with blanks and line breaks removed and the case untouched, and normalized_sequence, upper '
         'case. Case is kept because it carries information: a soft-masked input marks its mask in lower '
         "case, and the conversion operation takes its mask from there. A record's key is the occurrence id, "
         "'#/records/' and its ordinal in the file, so two records with the same name stay two and nothing "
         'is matched by header text. Bytes that are not UTF-8 are kept one for one (surrogateescape) and the '
         'record carries the failure input_not_utf8 rather than being decoded to another letter. The reader '
         'makes its own checks first (empty identifier, unreadable bytes, a last record cut off, gap '
         "characters '-' or '.', a symbol outside the molecule's alphabet); a record that fails one keeps "
         'its failures and has length null, never a guessed number, and only a record that passed them and '
         'is not empty is handed to the shared normalizer (parse_sequences). An empty record is kept apart '
         'from a bad one: it has length 0 and the failure empty_sequence, and the two checks input_substrate '
         '(could it be read) and native_nonempty_input (was there anything in it) say which.\n'
         '\n'
         'The same reading before capture (preflight_masking_input_fasta). A file offered from outside is '
         'checked before it is stored and described, by the same substrate reader (_input_observations; the '
         'code says one reader is shared by captured parsing and identity-free preflight). It answers valid, '
         "the number of records and the failures, each with its code, the record's ordinal and the line; it "
         'names no occurrence id and no record key, because neither exists yet and it does not make them up. '
         'valid needs at least one record and no failure, an empty sequence counting as one. Because the '
         'code is the same, a file refused before capture is refused for the same codes the later parse '
         'would keep; nothing is judged twice by two rules. The converse does not hold: the preflight treats '
         'its file as complete, so a file it passes can still give input_record_incomplete on its last '
         'record when it is parsed, because only the occurrence can say the file was cut off.\n'
         '\n'
         'What the program wrote, as interval rows or a rewritten FASTA (parse_sequence_masking_output). '
         'Each output record is placed by its header, byte offset and first and last line; the intervals are '
         'kept as the program wrote them (start, inclusive end, line) and beside them as half-open pairs. A '
         'row that cannot be read is not turned into an interval (malformed_interval_row, reversed_interval, '
         'interval_out_of_bounds); a reversed or out-of-bounds row keeps its written numbers in '
         'native_intervals, a malformed one is not kept there; data before the first header, an absent '
         'output and an empty or unreadable header are failures. Nothing here counts masked positions: the '
         'module populates observations without numerical aggregation, and the counting is left to a later '
         'calculation. What is measured on each row is in the lesson this one leads to.\n'
         '\n'
         'What the program wrote, as maskinfo (parse_blast_maskinfo, in the conversion reader). The file is '
         'read into a tree in which every node keeps the bytes and lines it covers. XML is read with expat, '
         "which gives each element's byte position; an entity declaration is refused as a syntax failure and "
         'an external entity is never resolved; several documents one after another are read as several '
         'roots. ASN.1 value notation is read by a small reader that keeps a field it does not know as a '
         'syntax node instead of dropping it. The binary encoding has no reader, and says so: the parse is '
         'unsupported, the whole file is one unparsed span and the failure is '
         'maskinfo_binary_reader_unimplemented. A plain interval list is the smallest form: one record with '
         'no tree, one interval per line. Whatever could not be understood is listed as an unparsed span and '
         'never filled in, and the parse says how far it got: complete, partial (failures, but something '
         'read), failed (failures and nothing read) or unsupported. Where the encoding does not carry a '
         "value it is recorded as not there rather than missing: the text form never holds the program's "
         'number, so it is not_serialized there, and unreadable only in XML. A mask list whose more flag '
         'says more is a failure (maskinfo_more_unresolved), and more than one root or a root with other '
         'than one mask list is maskinfo_stream_framing_unverified: a file that may not be the whole stream '
         'says so. The saved parse keeps the tree and, beside it, fields worked out from it (algorithm, '
         "program, options, each list's flag and the exact token it was written with, the records); when a "
         'saved sheet is read back the form calls _validate_native_relationships, which works the fields out '
         'again from the kept tree with the same rules (each record must equal what _record_from_node gives '
         'for its node) and refuses the parse at the first difference. It is given no bytes, so it proves '
         'that the fields agree with the tree, not that the tree agrees with the file; and since a kept tree '
         'does not show whether a member was closed in the file, a record is rebuilt as closed unless it '
         'carries maskinfo_syntax_invalid itself. This check is wanted where a saved record holds both the '
         'data and fields derived from it and a later step selects from the fields without reading again; '
         'where only the tree is saved and the fields are worked out on reading, there is nothing to check. '
         'One exception to "a bad file is a value", as the code stands: an XML file cut off inside a closing '
         'tag makes the form refuse the parse with ContractError (sequence_masking_integer_range) instead of '
         'returning it with failures.\n'
         '\n'
         'A record is whole only when something closes it. A FASTA or interval record has no end marker; it '
         'ends at the next header or at the end of the file. _blocks marks every record but the last as '
         'closed by the header after it; the last is whole only when the file as a whole is known to be '
         "closed. For the mask output that is the custody saying the output is complete, the occurrence's "
         'completeness being complete and the return code 0 or not known; otherwise the last row has '
         'output_record_incomplete, is stored as partial and is not measured, and the check '
         'mask_output_custody says unknown (output_not_successfully_closed). A row in the middle of the file '
         'stays whole even when the run failed afterwards, because a header closed it; such a row is not '
         'tied by position (that needs return code 0), so it is measured only if an explicit binding ties '
         'it. The input file follows the same rule (its last record is input_record_incomplete when its '
         'occurrence is not complete), and the preflight, which has no occurrence, treats its file as '
         'complete. A structured maskinfo record is closed by its own end in the tree, so it survives a '
         'later fault in the file and a member never closed is maskinfo_syntax_invalid; the plain interval '
         'list of the conversion has no closing member, so its rows are partial unless the output and its '
         'occurrence are both complete. Completeness is a fact about the file taken from custody and return '
         'code, never a guess from how the last line looks.\n'
         '\n'
         'The combined sheet adds only what belongs to its own level (populate_sequence_masking_sheet). It '
         'validates every part, gathers the checks and failures of the input rows, the parsed output and the '
         "statistics unchanged, and the form refuses a sheet in which any part's check or failure is not "
         'found again. From its own level it adds two things: statistics are expected only of windowmasker, '
         'so for windowmasker with none supplied it adds the check windowmasker_statistics_available unknown '
         'and the failure statistics_unavailable (statistics given for another program are refused by the '
         'form); and how the run ended, as the check native_execution (pass for succeeded, fail for failed, '
         "unknown otherwise) and, when it did not succeed, a failure native_<state> naming the output's "
         'occurrence. The statistics part arrives already read; no function of these files reads a '
         'statistics file. The sheet never infers an option the program really used (the options stay as '
         'requested, null where nothing was requested), does no arithmetic, and does not drop or change a '
         'row because the run failed: each row keeps its own measurement and failures, and the end of the '
         'run is recorded beside them, so a later step can select a row and also see that the run did not '
         'finish. The conversion path ends in the same function, with no statistics.\n'
         '\n'
         'The copies, a variation. One copy of these readers is kept for each kind of evidence (sequence '
         'homology, evolutionary history, gene context), each importing ContractError and the masking forms '
         "of its own kind, so that one kind can be tuned without changing another's results. The sequence "
         'homology and evolutionary history copies are the same code line for line; the one other difference '
         'is that the evolutionary history copy takes parse_sequences from a module of its own '
         "(readers/sequence_input_reader.py), whose function is the same code as the records modules' one. "
         'The gene context copies are cut: its maskinfo reader has no reading of any encoding (no expat, no '
         'text reader, no parse_blast_maskinfo, no populate_mask_conversion) and keeps exactly what its '
         'sheet validator calls, _validate_native_relationships and _conversion_output, with the functions '
         'they need; its masking reader keeps the substrate reader, preflight_masking_input_fasta and '
         'populate_sequence_masking_sheet, and has no parse_masking_input_fasta and no '
         'parse_sequence_masking_output. Where the gene context copies hold a function, it is the same code '
         'as in the others. With that cut a design of the kind can still refuse a saved sheet that disagrees '
         "with itself, but cannot read the program's files; a designer takes the cut where the results "
         "arrive already read and saved and only have to be trusted, and the whole copy where the program's "
         'files are read in the same design.\n'
         '\n'
         'Fixed values: line numbers start at 1, a written interval counts its end, the surrogate range '
         "marks an undecodable byte, '-' and '.' are gaps, the molecule alphabets, the six choice names of "
         "the text reader and the statuses and codes are the formats and the form's vocabulary; return code "
         '0 means success and an unknown code does not contradict the custody. No decision of an Episode '
         'turns on any of them.',
 'shows': 'import hashlib\n'
          'from function_library.readers import sequence_homology_evidence_sequence_masking_inputs as '
          'homology\n'
          'from function_library.readers import gene_context_evidence_sequence_masking_inputs as '
          'gene_context\n'
          'from function_library.readers.sequence_homology_evidence_blast_maskinfo_inputs import '
          'parse_blast_maskinfo\n'
          'def occurrence(name, direction, role, data, completeness="complete"):\n'
          '    return {"occurrence_id": name, "direction": direction, "role": role, "ordinal": 0, '
          '"artifact_ref": name,\n'
          '            "sha256": hashlib.sha256(data).hexdigest(), "size_bytes": len(data), "completeness": '
          'completeness}\n'
          'source = b">one\\nACGTacgtNN\\n>two\\nGG-GCC\\n>three\\n"\n'
          'one, two, three = homology.parse_masking_input_fasta(source, occurrence=occurrence("in", "input", '
          '"sequences", source), molecule="dna")["records"]\n'
          'assert (one["original_sequence"], one["normalized_sequence"], one["record_key"]) == '
          '("ACGTacgtNN", "ACGTACGTNN", "in#/records/0")\n'
          'assert two["length"] is None and [f["code"] for f in two["failures"]] == '
          '["gapped_input_unsupported", "unsupported_sequence_symbol"]\n'
          'assert three["length"] == 0 and [f["code"] for f in three["failures"]] == ["empty_sequence"]\n'
          'before = homology.preflight_masking_input_fasta(source, molecule="dna")\n'
          'assert not before["valid"] and [f["code"] for f in before["failures"]] == '
          '["gapped_input_unsupported", "unsupported_sequence_symbol", "empty_sequence"]\n'
          'assert gene_context.preflight_masking_input_fasta(source, molecule="dna") == before\n'
          'records = homology.parse_masking_input_fasta(b">one\\nACGT\\n>two\\nGGCC\\n", '
          'occurrence=occurrence("in", "input", "sequences", b">one\\nACGT\\n>two\\nGGCC\\n"), '
          'molecule="dna")["records"]\n'
          'operation = {"version": "sequence_masking_operation", "program": "dustmasker", "mode": "mask", '
          '"engine_version": None,\n'
          '             "input_format": "fasta", "output_format": "interval", "masking_style": "interval", '
          '"parse_seqids": False,\n'
          '             "requested_parameters": {"window": None, "level": None, "linker": None}}\n'
          'custody = {"producer_kind": "authenticated_native", "sequence_order": [r["record_key"] for r in '
          'records],\n'
          '           "order_basis": "native_fasta_iteration", "output_complete": False, '
          '"native_returncode": None, "record_bindings": []}\n'
          'out = b">one\\n0 - 1\\n>two\\n"\n'
          'cut = homology.parse_sequence_masking_output(out, format="interval", occurrence=occurrence("out", '
          '"output", "mask", out, "partial"),\n'
          '                                             input_records=records, operation=operation, '
          'custody=custody)\n'
          'assert [r["completeness"] for r in cut["records"] + cut["unassigned_records"]] == ["complete", '
          '"partial"]\n'
          'assert "output_record_incomplete" in [f["code"] for f in cut["failures"]]\n'
          'binary = b"\\x00\\x01"\n'
          'unread = parse_blast_maskinfo(binary, occurrence=occurrence("mask", "output", "mask", binary), '
          'native_format="maskinfo_asn1_bin")\n'
          'assert unread["parse_state"] == "unsupported" and unread["unparsed_spans"][0]["byte_end"] == 2',
 'runs': 'python',
 'seen_in': [('readers/sequence_homology_evidence_sequence_masking_inputs.py',
              'the whole masking reader: _blocks (raw text and places before any normalization), '
              '_input_observations (the one substrate reader of the preflight and the parse), '
              'preflight_masking_input_fasta, parse_masking_input_fasta, parse_sequence_masking_output '
              '(closed_output and the completeness of each row) and populate_sequence_masking_sheet'),
             ('readers/evolutionary_history_evidence_sequence_masking_inputs.py',
              'the same four functions, line for line; parse_sequences comes from '
              'readers/sequence_input_reader.py'),
             ('readers/gene_context_evidence_sequence_masking_inputs.py',
              'the cut copy: the substrate reader, the preflight and the sheet only; no '
              'parse_masking_input_fasta and no parse_sequence_masking_output'),
             ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              'parse_blast_maskinfo with _xml_trees and _TextReader (the located tree, the unparsed spans, '
              'the parse state), _record_from_node (what each list member becomes, and '
              'maskinfo_syntax_invalid for a member never closed), and _validate_native_relationships (the '
              'saved fields worked out again from the kept tree)'),
             ('readers/evolutionary_history_evidence_blast_maskinfo_inputs.py',
              'the same code, importing the records, forms and masking reader of its own kind'),
             ('readers/gene_context_evidence_blast_maskinfo_inputs.py',
              'the checking half only: _validate_native_relationships and _conversion_output with what they '
              'need; no reading of any encoding'),
             ('readers/sequence_input_reader.py',
              "the normalizer the evolutionary history copy calls, the same code as the records modules' "
              'parse_sequences'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              "the forms each reader passes its result through; _sheet requires every part's checks and "
              'failures to be found again in the sheet, that statistics belong to windowmasker only and that '
              "the outcome's return code and completeness equal the custody's; _blast_maskinfo_parse calls "
              '_validate_native_relationships each time a parse is checked'),
             ('forms/gene_context_evidence_sequence_masking_contracts.py',
              'the two calls into the cut maskinfo copy, which are why that copy keeps what it keeps')],
 'leads_to': (('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/populate_sequence_masking_sheet/from_a_masking_programs_files_to_one_checked_sheet_and_what_each_step_needs_of_the_one_before.py',
               'The whole path these readers are steps of: what each step needs of the one before, and how a '
               'fault of one step is carried into the sheet.'),
              ('readers/lessons/sequence_homology_evidence_blast_maskinfo_inputs/populate_mask_conversion/a_mask_is_measured_against_the_input_it_came_from_on_a_row_tied_by_proof_and_no_row_is_no_mask_only_when_all_is_proved.py',
               'What is measured on the output rows read here, how each is tied to its input only by proof, '
               'and when a missing row may count as nothing masked.'),
              ('readers/lessons/sequence_input_reader/parse_sequences/one_normalizer_cleans_a_sequence_names_what_is_odd_beside_it_and_refuses_only_what_cannot_be_a_sequence_and_each_reader_calls_it_on_what_it_has_already_cut_out.py',
               'What the shared normalizer does with a record this reader has passed, and why its refusals '
               "and issues are kept out of the reader's own checks."),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               'The closed records each reader passes its result through, and how the saved sheet works the '
               'intervals out again with the same run extraction the readers use.'))}
