LESSON = {'topic': 'A fact a reading depends on that the bytes in hand cannot settle (the alphabet the input was read '
          'in, the program and settings that produced the data, the byte layout of a binary, the files an '
          'index was built from) is carried to it as a closed operand recorded where the fact was settled, '
          'checked where it is received, and never found again from the bytes, the machine that reads them '
          'or the program installed there',
 'use_when': 'a later reading or calculation is right only if some fact settled earlier still holds (how the '
             'input was decoded, which executable and seed produced a result, the byte order and integer '
             'widths of a binary file, which source files a database came from); designing the record that '
             'carries such a fact between two steps, what is checked when it is received, and what the '
             'reading says when the fact does not check or cannot be established',
 'files': ('task.py',),
 'says': 'The point: when reading one thing needs a fact that was settled somewhere else, the fact is handed '
         'over as a closed record (fixed fields, exact types) that names the bytes it was settled from (an '
         'occurrence id and a digest), and the receiver checks it, first for its shape alone and then for '
         'agreement with what it has in hand. The receiver never settles the fact again by its own means: '
         'not from the bytes it is reading, not from the machine it runs on, not from the program installed '
         'there. When the record does not check, the reading says so in a state or an issue and goes on '
         'without the fact; it does not guess one. Four such records are built in the two readers of runs of '
         'a preparation program.\n'
         "1. The alphabet, from the input's reading to the output's (read_hmmer_alignment_output). Its "
         "docstring: it reads transformed data 'using only the original input's alphabet handoff'. The one "
         "argument that carries a fact from the input is source_decoding, the 'input_decoding' record of the "
         "input's result; one that is not a dict, names an explicit alphabet other than amino, DNA or RNA, "
         'or fails input_decoding_local_valid raises ValueError, and a caller with nothing to hand over '
         "passes None. The alphabet is used only when the output's bytes match their occurrence by size and "
         "digest; every output record then carries 'source_alphabet' (the source occurrence id and digest, "
         'the alphabet, how it was settled). With no alphabet an output in Stockholm or Pfam is still read '
         '(that reader needs none) and an output in any other grammar is not read: '
         "'alignment_decoding_unavailable', never 'alignment_empty'. The fact is read back by one function, "
         "effective_hmmer_alignment_alphabet, whose docstring is 'consume saved input facts, preserving "
         "explicit-only absence': it answers 'present' with the alphabet and its basis ('explicit_flag' or "
         "'native_source_inference'), 'missing' with the code that says which way ('alphabet_missing' when a "
         'record was never scanned and no single flag is set, as selected_alphabet reads exactly one of '
         "--amino, --dna, --rna; 'alphabet_undetermined'; 'alphabet_source_semantics_unestablished'), or "
         "'incompatible' with 'input_decoding_invalid' when the record's own decoding fails its check or the "
         "record is an output record carrying 'source_alphabet'. The calculations read the alphabet through "
         'this function and do not choose one where a decoding record is there: the map reconstruction fails '
         'with the reason it gives, and an input alignment that carries its decoding record is compared with '
         "its output only when there is an alphabet and the output record's 'source_alphabet' is exactly the "
         "input's (same occurrence, digest, alphabet and basis); otherwise that comparison is unknown. An "
         'input record with no decoding record (one read from bytes whose size or digest disagreed, for '
         "example) is settled by the flags alone, and the build calculation then takes the model's alphabet, "
         'or the single flag when there is no model, and makes no alphabet check. The build join compares '
         "the model's alphabet with what this function gives.\n"
         "2. The program and its sampler, from the run's software record to the recalculation "
         '(alimask_map_context_shape and alimask_map_context_valid). The context is exactly the nine fields '
         "of MAP_CONTEXT_FIELDS. The shape check alone ('closed JSON operand shape, separate from its "
         "semantic association') tests the fields and their exact types (a boolean is not an integer), "
         'digests of 64 hexadecimal characters, seeds that are whole numbers from 0 to 2147483647, a '
         'producer that is alimask at engine version 3.4, and a profile and sampler configuration that are '
         'None or have exactly the retained fields; the calculation tests this shape on every saved record '
         "that carries a context. The validity check ('validate retained identities/settings; never resolve "
         "a source or profile') then tests agreement: with the operation, with the source occurrence (the "
         'input alignment at ordinal 0, same id and digest), with the first alignment record '
         "('<occurrence>#alignment/0'), and with the seed (the resolved seed is --seed, or 42 when absent; a "
         'requested seed must equal it; no requested seed is allowed only with 42). With the binding '
         "'unavailable' the profile and configuration must both be None; with 'retained_executable_profile' "
         "the executable's digest must be the retained one, the profile must equal ALIMASK_PROFILE (the "
         "program's source files named with their digests) and the configuration must equal _PB_CONFIG with "
         "'ignore_rf' the opposite of --hand. The code's comment says the profile is 'a retained "
         'implementation association, not a guess from a version banner or the installation on the machine '
         "reading a saved sheet. No file is opened.' The context is made by resolve_alimask_map_context from "
         'the recorded digests (bound only when the actual and the expected digest are both the retained '
         'one); one that is not bound is still valid, with nothing to sample with, and a recalculation that '
         "needs sampling (more than 50000 sequences) then says 'map_context_unavailable' and does not "
         'sample. The sheet attaches the context to the first record of a masking run and puts '
         "'map_context_invalid' on the sheet and on that record when it fails; the recalculation also "
         'refuses a supplied context that differs from the one saved on the record. Both checks answer false '
         'for a context that does not check, and do not raise over it.\n'
         '3. The byte layout of a binary (the producer_contract of extract_hmmer_fm_database and '
         'populate_hmmer_fm_sheet). The byte order and the width of every integer are stated by the caller, '
         'exactly the declared format and version, and a contract that is not is refused with '
         "'invalid_producer_contract' before a byte is read. The docstring: 'the native ABI must be "
         "supplied, never inferred from the host or a suffix'. The preparation job compares the contract's "
         "byte order and widths with the native reader's before it calls that reader.\n"
         '4. The files an index was built from (the source_binding of populate_hmmer_fm_sheet). The binding '
         "names the database's occurrence, the source occurrences and their digests in order, and the "
         "attempt that built them. The sheet marks it 'matched' only if the ids, their order and the digests "
         "computed from the bytes really supplied all agree and every occurrence's digest is its bytes', and "
         "'mismatch' with an issue otherwise; with no binding the state stays 'unknown'. A segment's target "
         'id is taken as the position of its sequence record in the order the records were supplied, and '
         "every segment's link to a source record carries that state as its custody state, beside its basis "
         "('supplied_source_order'): the link is a stated fact with its standing, not an inference.\n"
         'When to build it this way: the fact was settled at an earlier step (the reading of the input, the '
         "job's software record, the build of an index), the bytes in hand cannot settle it again or could "
         'settle it differently (an output has symbols of its own; the same bytes mean something else under '
         'another byte order; the program installed on the reading machine may not be the one that ran), and '
         'later code must be able to trust it from a saved sheet. Where the bytes in hand settle a fact '
         'alone, a plain field is enough.\n'
         'Fixed numbers: the values of _PB_CONFIG (fragment threshold and symbol fraction 0.5, sampling '
         'above 50000 sequences, 10000 samples, at most 5000 fragments, seed 42, the named generator and '
         'sampler) are the configuration of the retained implementation that a saved record must equal '
         'exactly, 42 is the seed when none is given, 2147483647 bounds a seed, and the integer widths 1, 2, '
         '4, 8 and 4 are the declared format. They are not settings an Episode chooses and take no decision '
         'from one.',
 'shows': 'import hashlib\n'
          'from function_library.readers.hmmer_alignment_preparation_data import (alimask_map_context_shape, '
          'alimask_map_context_valid,\n'
          '    MAP_CONTEXT_FIELDS, effective_hmmer_alignment_alphabet, read_hmmer_alignment_output)\n'
          'from function_library.readers.hmmer_fm_data import extract_hmmer_fm_database\n'
          "context = {'version': 'hmmer_alignment_map_context', 'source_occurrence_id': 'in0', "
          "'source_sha256': 'a' * 64,\n"
          "    'producer': {'program': 'alimask', 'engine_version': '3.4', 'executable_sha256': None}, "
          "'profile': None,\n"
          "    'binding': 'unavailable', 'requested_cli_seed': None, 'resolved_cli_seed': 42, "
          "'effective_pb_config': None}\n"
          'print(set(context) == MAP_CONTEXT_FIELDS, alimask_map_context_shape(context), '
          'alimask_map_context_valid(context, settings={}),\n'
          "      alimask_map_context_valid(context, settings={'--seed': 7}))\n"
          "print(effective_hmmer_alignment_alphabet({}, settings={'--dna': True}))\n"
          "print(effective_hmmer_alignment_alphabet({}, settings={})['issue_code'], "
          "effective_hmmer_alignment_alphabet({'source_alphabet': {}}, settings={})['state'])\n"
          'def occurrence(oid, direction, role, content):\n'
          "    return {'occurrence_id': oid, 'direction': direction, 'role': role, 'ordinal': 0, "
          "'artifact_ref': oid,\n"
          "            'sha256': hashlib.sha256(content).hexdigest(), 'size_bytes': len(content), "
          "'completeness': 'complete'}\n"
          "out = b'>a\\nAC\\n>b\\nA-\\n'\n"
          "read = read_hmmer_alignment_output(out, declared_format='afa', occurrence=occurrence('o', "
          "'output', 'masked_alignment', out),\n"
          "    source_decoding=None, engine_version='3.4')\n"
          "print([found['code'] for found in read['issues']], read['population']['decoded_count'])\n"
          "guessed = {'format': 'hmmer_fm_3_4', 'engine_version': '3.4', 'byte_order': 'native', "
          "'uint8_bytes': 1,\n"
          "           'uint16_bytes': 2, 'uint32_bytes': 4, 'uint64_bytes': 8, 'int32_bytes': 4}\n"
          "index = extract_hmmer_fm_database(bytes(40), occurrence=occurrence('d', 'input', 'fm_database', "
          'bytes(40)), producer_contract=guessed)\n'
          "print([found['code'] for found in index['issues']], index['population']['state'])\n",
 'runs': 'python',
 'with': ('alimask_map_context_shape',
          'read_hmmer_alignment_output',
          'effective_hmmer_alignment_alphabet',
          'selected_alphabet'),
 'seen_in': (('readers/hmmer_alignment_preparation_data.py',
              'the plainest record is here: alimask_map_context_shape and alimask_map_context_valid with '
              'MAP_CONTEXT_FIELDS, ALIMASK_PROFILE, ALIMASK_PROFILE_EXECUTABLE_SHA256 and _PB_CONFIG; '
              'read_hmmer_alignment_output receives the alphabet; effective_hmmer_alignment_alphabet reads '
              'it back; populate_hmmer_alignment_preparation_sheet attaches the context to the first record '
              "and passes the input's decoding on only when there is exactly one input result"),
             ('readers/hmmer_fm_data.py',
              'the same idea for a binary and its sources: _valid_producer refuses a layout that is not the '
              'declared one before any byte is read; the source-binding comparison in '
              "populate_hmmer_fm_sheet sets 'matched', 'mismatch' or 'unknown' and copies it onto every "
              "segment's link as its custody state"),
             ('readers/hmmer_alignment_input_validation.py',
              'input_decoding_local_valid is the check the alphabet record must pass where it is received '
              'and where it is read back'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              'resolve_alimask_map_context makes the context from the recorded digests, never from the '
              'installed executable; reconstruct_alimask_model_map refuses a context that fails or differs '
              "from the saved one and says 'map_context_unavailable' when sampling needs a binding it does "
              'not have; the calculations take their alphabet from effective_hmmer_alignment_alphabet (the '
              "build calculation takes the model's for an input record with no decoding record); "
              "_coordinate_correspondence compares an input with its output only when the output's "
              "'source_alphabet' is exactly the input's"),
             ('forms/native_hmmer_preparation_contracts.py',
              "the job's form checks the producer contract and the source binding for their closed fields "
              'before a job is accepted'),
             ('tools/native_hmmer_preparation_driver.py',
              'before the search the preflight compares the producer contract with the byte order and '
              "integer widths observed for the native reader and the binding's digests with those of the "
              "job's source operands; before the masking program maps alignment to model coordinates it "
              'resolves the map context')),
 'leads_to': [('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/what_a_program_did_is_worked_out_again_from_its_saved_sheet_and_every_agreement_with_what_it_printed_is_a_check_that_may_be_unknown.py',
               "Where the program's context is made from the recorded digests and never from the program "
               "installed, and how the calculations take the alphabet from the input's decoding facts and "
               'leave a comparison unknown when the output does not repeat them.'),
              ('readers/lessons/hmmer_alignment_preparation_data/populate_hmmer_alignment_preparation_sheet/one_run_of_a_program_is_read_into_one_sheet_where_every_fault_is_a_coded_issue_and_every_join_says_how_sure_it_is.py',
               'The sheet these records travel into, and what it does with a file whose size or digest '
               'disagrees.'),
              ('readers/lessons/hmmer_alignment_input_alphabet/infer_hmmer_alignment_alphabet/a_fact_the_program_guesses_before_reading_is_given_or_found_by_replaying_its_pre_read_as_a_recorded_scan_that_can_be_audited.py',
               "Where the alphabet is first settled, by a flag or by replaying the program's own look at the "
               'input, with its basis and its scan kept.'),
              ('readers/lessons/hmmer_fm_data/extract_hmmer_fm_database/a_binary_file_is_read_by_a_declared_layout_bounded_by_its_bytes_and_proved_consistent_before_native_code_trusts_it.py',
               'How the declared byte layout is applied when the binary index is read, and refused before a '
               'byte is read when it is not the declared format.')]}
