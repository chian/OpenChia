LESSON = {'topic': 'The path from saved bytes to checked alignment rows: bind the bytes to their record, pick the '
          'alphabet once, send the bytes to the reader of the declared grammar, check what comes back, and '
          'keep unknown apart from empty',
 'use_when': "building a reader of an outside program's input where several grammars share one downstream "
             "sheet; deciding what a reader may assume (the file's identity, the alphabet), where the check "
             "of a reader's output lives, and what a caller says when the reader could not decide",
 'files': ('task.py',),
 'says': 'This is a path of several parts, and decode_native_fasta_alignment is one step of it: the step for '
         'the two FASTA-like grammars. The steps, in order, as read_hmmer_alignment_input does them:\n'
         '1. Bind. The bytes are checked against the occurrence they claim to be (size and SHA-256 digest, '
         'and whether the capture was complete). If the size or digest does not match, no decoding facts are '
         'made from them (only Stockholm-family text may still be structurally read; no decoding context is '
         'stored).\n'
         "2. Alphabet, once. Either the caller gives it ('amino', 'DNA' or 'RNA') or "
         "infer_hmmer_alignment_alphabet probes the original bytes with the program's own pre-read; the "
         "decoders never infer it (their docstring says so). The probe may answer 'undetermined' or "
         "'source_semantics_unestablished'; then no row is decoded, and the reader's state is 'unavailable' "
         "with the end state 'alphabet_undetermined' or 'source_semantics_unestablished'.\n"
         "3. Grammar. The declared format selects the decoder: decode_native_fasta_alignment for 'afa' and "
         "'a2m', decode_native_phylip_alignment for 'phylip' and 'phylips', decode_native_block_alignment "
         'for the block formats; each takes (content, declared_format=, alphabet=) and returns the same '
         'envelope. Stockholm and Pfam keep the existing parser. Enrichment and everything numerical '
         'afterwards is shared, so a new grammar is a new decoder and nothing else.\n'
         '4. Check. The envelope is checked by native_alignment_batch_valid against the true size and the '
         'true bytes before anything uses it; this is an assertion, a failure is a defect of the decoder and '
         'not something a file can cause.\n'
         '5. Normalize and keep. Each native record becomes a sheet record with the original native record '
         'kept whole beside the normalized rows, and the decoding context (format, alphabet and how it was '
         'chosen, the reader state, the end state) is stored with every record.\n'
         "6. Say what the result is. If there are no records, 'alignment_empty' is said only when the "
         "alphabet is known and the end state is 'eof'; in every other case the issue is "
         "'alignment_decoding_unavailable'. Not knowing is never reported as zero rows.\n"
         'The point for a designer: the identity check, the choice of alphabet, the grammar and the check of '
         'the output are separate steps with one fixed envelope between them; enrichment and the numerical '
         'work after it are shared, so a new grammar is a new decoder.\n'
         "The same alphabet is later handed to the reading of the program's output, so the output's rows are "
         "read with the alphabet the input's rows were read with (see read_hmmer_alignment_output).\n"
         'Fixed numbers: none is set in this path; the probe has its own thresholds (see the alphabet '
         "reader's lessons).",
 'seen_in': (('readers/hmmer_alignment_preparation_data.py',
              'read_hmmer_alignment_input is the whole path; _decoded_alignment_records chooses the decoder '
              'and asserts the envelope; _native_alignment_record keeps the native record and normalizes '
              "rows; _input_reader_state gives 'complete', 'partial', 'unavailable' or 'invalid'; "
              "read_hmmer_alignment_output reuses the input's alphabet"),
             ('readers/hmmer_alignment_input_alphabet.py',
              'infer_hmmer_alignment_alphabet is the probe of step 2'),
             ('readers/hmmer_alignment_input_types.py',
              'the line walker and the diagnostic that every decoder shares'),
             ('readers/hmmer_alignment_input_validation.py',
              'native_alignment_batch_valid is the check of step 4; input_decoding_valid checks the stored '
              'context'),
             ('readers/hmmer_alignment_input_blocks.py',
              'the decoder of the block formats, the same call and envelope'),
             ('readers/hmmer_alignment_input_phylip.py',
              'the decoder of the PHYLIP formats, the same call and envelope')),
 'leads_to': (('readers/lessons/hmmer_alignment_input_alphabet/infer_hmmer_alignment_alphabet/a_fact_the_program_guesses_before_reading_is_given_or_found_by_replaying_its_pre_read_as_a_recorded_scan_that_can_be_audited.py',
               "Step two: how the alphabet is given or found by replaying the program's own look at the "
               'file, and what is said when it cannot be settled.'),
              ('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/one_call_and_one_envelope_for_every_alignment_grammar_and_what_each_grammar_adjusts.py',
               'Step three: the decoders of each grammar, which share one call and one envelope and differ '
               'only in what frames a row or a block.'),
              ('readers/lessons/hmmer_alignment_input_types/alignment_input_diagnostic/what_was_read_is_handed_back_addressed_by_byte_with_one_coded_fault_and_refused_unknown_and_empty_kept_apart.py',
               'The envelope the decoders return, every value and fault addressed by byte, and how '
               "'refused', 'cannot say' and 'nothing there' are kept apart."),
              ('readers/lessons/hmmer_alignment_input_validation/input_decoding_valid/saved_facts_are_checked_by_closed_validators_in_layers_from_the_bytes_up_to_the_whole_sheet_and_newer_facts_stay_optional.py',
               'The closed checks of step four and after, which hold the envelope to the true bytes and the '
               'saved facts to their source, layer by layer.'))}
