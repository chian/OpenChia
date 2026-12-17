LESSON = {'topic': 'What a reader saves is checked by closed validators in layers: the decoded batch against the '
          'original bytes, a saved fact alone, the same fact with its source and its records, and the whole '
          'saved sheet, where newer facts are optional; each answers only True or False, recomputes what it '
          'is told, and each caller decides what a False means',
 'use_when': 'writing the checks between saved records (read back from a file, handed over by another '
             'Episode, edited by a person) and the code that calculates from them; deciding what a validator '
             'recomputes instead of accepting, what a check made without the source file may say, whether a '
             'check raises, repairs or answers, and how new optional facts are admitted without making older '
             'saved sheets invalid',
 'files': ('task.py',),
 'says': 'The point: a check of saved facts answers True or False and does nothing else. It does not decode, '
         "fetch, calculate or repair (the module's docstring says so), it never changes what it was given, "
         'and it trusts none of the claims it is given: what can be recomputed is recomputed and compared. '
         'It is built in layers, each checking only what it can see, so that a check made where the source '
         'is not at hand never looks as if it had it.\n'
         'The habits every layer shares, which a designer copies:\n'
         '- Closed. Each public check is wrapped so that a wrong type, a missing key, a bad index, a missing '
         'attribute, text that will not encode, an overflowing number or a structure nested too deep all '
         'come back as False. A record must have exactly its keys, so an added field is as wrong as a '
         'missing one. A whole number is a true int (a bool or a float is not) within its range; a span is '
         'two of them with the end not before the start and not past the file when its size is known; a '
         'digest is 64 lower-case hex characters.\n'
         '- One constructor. A saved diagnostic passes only if it equals what alignment_input_diagnostic '
         'builds from its own fields, its span lies inside the event it names, and the token it names is '
         'found in those bytes (a name fault may locate a whole line, which is allowed). Text that stands '
         'for bytes is turned back into bytes by one function with surrogate escapes, so every position is '
         'counted in bytes of what was read.\n'
         'The layers, from the bytes up:\n'
         "1. The batch a decoder returns: native_alignment_batch_valid, given the file's true size and, when "
         "held, the bytes. It recomputes the trailing range from the cursor and the size ('eof' needs the "
         'cursor at the end); allows several records only for PHYLIP, in order, without overlap, every one '
         'but the last accepted by the program (status 0); demands that the events of a record tile it line '
         "by line, and, given the bytes, that every event equals the line found at its start; that a row's "
         'segments tile its aligned text, each source text being exactly the bytes it names and each '
         'operation and basis among those its grammar admits (which symbols may be copied, which bytes are '
         "aliases, which formats may make a 'native_gap'); that annotations carry only the tags their format "
         "admits; and that every state follows from its evidence ('complete' needs status 0, a valid header, "
         "a column and a row, and every row valid; 'source_semantics_unestablished' has no status; the end "
         "state agrees with the last record; no record is valid only as 'eof' with one 'empty_alignment' "
         'over the whole file). It does not ask whether the rows are right in a scientific sense, only '
         'whether every claim about the bytes can be seen in the bytes, so a decoder that is wrong shows as '
         'a False at the first place it disagrees and not as a wrong number later. The reader asserts it on '
         "every decode ('native alignment decoder contract').\n"
         '2. The recorded scan of the alphabet: alphabet_probe_valid, which recomputes every answer with the '
         'one classifier (see the lesson on the scan).\n'
         '3. A saved decoding context alone: input_decoding_local_valid, given the context, at most one '
         'record and the flags passed to the program. It invents no occurrence, file size or custody (the '
         "module's docstring). It holds the format to '--informat' (Stockholm when none was given), allows "
         "at most one alphabet flag, and lets the basis decide: 'explicit_flag' needs exactly that flag, "
         "equal to the effective alphabet, and no scan; 'native_source_inference' needs no flag and a scan "
         'that passes layer 2 and whose alphabet is the effective one, and a scan that settled nothing '
         "allows only no record, the state 'unavailable' and the matching end state. With a record, the "
         'record must hold this very context, and its retained native copies must agree row for row, type '
         'for type, with the rows it presents.\n'
         '4. The same context with its source and all its records: input_decoding_valid. The occurrence must '
         "be the input alignment with a valid digest and size, and the context's id, digest and format must "
         'be its; the scan is checked again with the real size; each record passes layer 3, has the identity '
         'the source gives it and does not overlap the one before; all records of a native grammar carry one '
         "envelope, whose end state is the context's, and the batch rebuilt from their retained copies "
         'passes layer 1 against the real size. Last, the reader state is recomputed from the records and '
         "the end state by the validator's own copy of the rule and must equal the stored one: a stored "
         'state the records do not support is refused, not trusted. Layer 3 cannot see that; this one can.\n'
         "5. The whole saved sheet: saved_alignment_decoding_valid, run after the sheet's ordinary admission "
         'and adding only what the new facts need. A sheet that carries none of the newer facts '
         "('input_decoding', 'source_alphabet', 'native_input', 'native_decoding', 'alphabet_probe') is True "
         'as it is: absent facts stay absent and nothing is made up to fill them, so sheets saved before the '
         'facts existed stay valid. A sheet that carries some must tie them together: each fact only where '
         "it belongs (an input record may hold 'input_decoding' and never 'source_alphabet', an output "
         "record the reverse, the scan only inside the context); every input's context passes layer 4; an "
         "input with no record says 'alignment_empty' (count 0) only when the reader was complete and the "
         "file ended at 'eof', else 'alignment_decoding_unavailable' (count unknown), with one population "
         "row that agrees; an output's 'source_alphabet' must equal the alphabet, basis, occurrence id and "
         "digest of the one input alignment's context, and with no input alignment or with two there is "
         'nothing to compare with, so a binding is refused; an output with no binding is valid only with no '
         'record and an input that had no alphabet to give; a join that names an output carrying a binding '
         "must name the input record the binding was made from. One exception the code's comment states: a "
         'Stockholm or Pfam input with a known alphabet attempted a known population even when it failed '
         'before its first record, so its count is zero.\n'
         'Who answers a False, and how: the same check, answered according to who gave the fact. Where the '
         "reader has just built the facts, a False is a defect of the reader and is an assertion ('input "
         "alignment decoding contract'). A context handed in from outside is refused by name "
         "('hmmer_alignment_source_decoding_invalid' when reading the output; "
         "'alimask_input_decoding_contract' in the preparation driver). A saved alignment asked for its "
         "alphabet answers the state 'incompatible' with 'input_decoding_invalid'. A saved sheet that fails "
         'layer 5 is not recalculated.\n'
         'Circumstance: facts saved by one step and used by another, sometimes where the source bytes, their '
         'size or the other records are not carried along. The other design, one check that always demands '
         'the source, would make every consumer carry the file or invent an occurrence to pass it, which is '
         'the claim the local check declines to make. Make each saved fact point at what it was made from '
         "(the occurrence, its digest, the input's alphabet) so that a join is a comparison and not a trust; "
         'say unknown as unknown.\n'
         "Fixed numbers: 26 letters, the program's 32- and 64-bit integer ranges and the lowest declared "
         "count of -2147483648, the reader's profile name, the ten formats, the roles and the closed lists "
         "of keys and issue codes are the program's ranges and the sheet's own structure; none takes a "
         'decision from an Episode.',
 'shows': 'import hashlib\n'
          'from copy import deepcopy\n'
          'from function_library.readers.hmmer_alignment_input_fasta import decode_native_fasta_alignment\n'
          'from function_library.readers.hmmer_alignment_preparation_data import read_hmmer_alignment_input\n'
          'from function_library.readers.hmmer_alignment_input_validation import (\n'
          '    input_decoding_local_valid, input_decoding_valid, native_alignment_batch_valid, '
          'saved_alignment_decoding_valid)\n'
          '\n'
          "content = b'>a\\nAC-GT\\n>b\\nACCGT\\n'\n"
          "batch = decode_native_fasta_alignment(content, declared_format='afa', alphabet='DNA')\n"
          'assert native_alignment_batch_valid(batch, source_size_bytes=len(content), content=content)\n'
          'assert not native_alignment_batch_valid(batch, source_size_bytes=len(content), '
          "content=content.replace(b'ACCGT', b'ACCGA'))\n"
          'assert native_alignment_batch_valid(None, source_size_bytes=0) is False\n'
          "occurrence = {'occurrence_id': 'in0', 'direction': 'input', 'role': 'alignment', 'ordinal': 0, "
          "'artifact_ref': 'a.afa',\n"
          "              'sha256': hashlib.sha256(content).hexdigest(), 'size_bytes': len(content), "
          "'completeness': 'complete'}\n"
          "read = read_hmmer_alignment_input(content, declared_format='afa', occurrence=occurrence, "
          "explicit_alphabet='DNA', engine_version='v')\n"
          "context, records, settings = read['input_decoding'], read['records'], {'--informat': 'afa', "
          "'--dna': True}\n"
          "assert input_decoding_valid(context, source_occurrence=occurrence, declared_format='afa', "
          'settings=settings, records=records)\n'
          "claimed = {**deepcopy(context), 'reader_state': 'partial'}\n"
          'assert input_decoding_local_valid(claimed, alignment=None, settings=settings)\n'
          "assert not input_decoding_valid(claimed, source_occurrence=occurrence, declared_format='afa', "
          'settings=settings, records=records)\n'
          "older = {key: [] for key in ('artifact_occurrences', 'input_records', 'output_records', "
          "'native_rows', 'associations', 'issues')}\n"
          'assert saved_alignment_decoding_valid(older)\n'
          "assert not saved_alignment_decoding_valid({**older, 'input_decoding': context})\n"
          "print('the local check cannot see a wrong state; the check with the records can; an older sheet "
          "stays valid')\n",
 'runs': 'python',
 'with': ('input_decoding_local_valid',
          'native_alignment_batch_valid',
          'saved_alignment_decoding_valid',
          'alphabet_probe_valid'),
 'seen_in': (('readers/hmmer_alignment_input_validation.py',
              '_boolean closes every public check; _object, _integer, _span, _hex and _bytes are the habits; '
              '_envelope, _events, _segments, _annotations and _native_record are layer 1; '
              'input_decoding_local_valid, input_decoding_valid (with _reader_state, its own copy of the '
              'rule) and saved_alignment_decoding_valid are layers 3 to 5'),
             ('readers/hmmer_alignment_input_types.py',
              'alignment_input_diagnostic is the constructor a saved diagnostic must equal; '
              'iter_native_alignment_lines splits the bytes again for layer 1'),
             ('readers/hmmer_alignment_input_fasta.py',
              "what the FASTA-like batch keeps (events, segments, the A2M 'native_gap') is what layer 1 "
              "reads; its batch repeats the record's diagnostics, which layer 1 requires"),
             ('readers/hmmer_alignment_input_blocks.py',
              "the block batch: SELEX's ragged-column gaps, its annotation tags, and the one place the "
              'cursor may fall inside the last record'),
             ('readers/hmmer_alignment_input_phylip.py',
              'the only batch with several records, and the only one whose declared counts layer 1 allows '
              'and holds a complete record to'),
             ('readers/hmmer_alignment_input_alphabet.py',
              'the scan stored in the context, which layer 2 checks'),
             ('readers/hmmer_alignment_preparation_data.py',
              'the answers to a False: _decoded_alignment_records and read_hmmer_alignment_input assert, '
              'read_hmmer_alignment_output refuses a handed-in context by name, '
              "effective_hmmer_alignment_alphabet answers 'incompatible'"),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              '_saved_sheet_shape ends with layer 5, so a sheet is recalculated only when its decoding facts '
              'hold together'),
             ('tools/native_hmmer_preparation_driver.py',
              "refuses a decoding that fails layer 3 with 'alimask_input_decoding_contract'")),
 'leads_to': (('readers/lessons/hmmer_alignment_input_types/alignment_input_diagnostic/what_was_read_is_handed_back_addressed_by_byte_with_one_coded_fault_and_refused_unknown_and_empty_kept_apart.py',
               'What the decoders keep (events, segments and faults addressed by byte) that the first layer '
               'recomputes against the bytes.'),
              ('readers/lessons/hmmer_alignment_input_alphabet/infer_hmmer_alignment_alphabet/a_fact_the_program_guesses_before_reading_is_given_or_found_by_replaying_its_pre_read_as_a_recorded_scan_that_can_be_audited.py',
               'The scan the second layer audits and the basis the third layer holds a saved decoding to.'),
              ('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/a_reader_binds_the_bytes_picks_the_grammar_and_the_alphabet_and_checks_the_decoder_s_envelope_before_use.py',
               'The path whose step of checking these layers are, where a False is a defect of the reader '
               'and is asserted.'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/what_a_program_did_is_worked_out_again_from_its_saved_sheet_and_every_agreement_with_what_it_printed_is_a_check_that_may_be_unknown.py',
               'The calculation that runs the last layer before it works out any number from a saved '
               'sheet.'))}
