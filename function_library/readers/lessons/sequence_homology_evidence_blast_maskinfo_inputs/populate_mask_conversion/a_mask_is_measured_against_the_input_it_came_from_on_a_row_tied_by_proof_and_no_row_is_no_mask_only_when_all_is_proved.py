LESSON = {'topic': 'A mask is measured by setting what the program wrote beside the input it came from, only on a row '
          'tied to that input by proof and free of every fault, and an input with no row counts as "nothing '
          'masked" only when the whole run is proved; the masking run and the conversion run are the two '
          'variants',
 'use_when': 'reading the output of a program that marks stretches of a sequence, or converts one marking of '
             'it into another form, where each output row must be tied to the input it belongs to, checked '
             'against that input, and given a measurement a later step may rely on; and where the output may '
             'hold rows only for some inputs, so an input without a row must be told apart from one whose '
             'row was lost',
 'files': ('task.py',),
 'says': 'The point: a row of the output is measured only by comparing it with the input it came from, so it '
         'must first be tied to that input, and that tie is made only on stated proof (who produced the '
         'output, on what basis the order is trusted, whether the run and the file are complete). A row is '
         'given a measurement only when it is tied, whole and has no failure of any stage; otherwise its '
         'measurement is unavailable, its check mask_measurement says unknown (never fail) with the first '
         "failure's code as the reason, and its failures say why. A missing row is evidence that nothing was "
         'masked only when everything about the run is proved. No row is invented, none is dropped: a row '
         'that cannot be tied is kept in unassigned_records with no input key and the failure '
         'output_record_unassociated. Nothing here counts positions; the measured intervals are handed to a '
         'later calculation.\n'
         '\n'
         'What the input is the reference for differs between the two runs, and so the comparison differs.\n'
         '\n'
         'The masking run (parse_sequence_masking_output: a masking program decides the mask). The input '
         'holds the sequence, so it is the reference for the length and the letters, and the mask itself is '
         "the program's. Interval output: each row 'start - end' counts from 0 with the end included and is "
         'kept as the half-open pair [start, end + 1]; it must lie inside the input '
         '(interval_out_of_bounds); nothing else of the input is compared with it, and a header with no rows '
         'and no failure is exact_mask with no intervals, nothing masked. FASTA output, soft style: the '
         'upper-cased output must equal the input exactly (output_sequence_symbol_change), since a soft mask '
         'may change only case, and the intervals are the runs of lower-case letters of the output. Hard '
         'style: a position may change only to N (hard_mask_non_n_substitution) and the intervals are the '
         'runs of positions that turned into N; a position that was already N in the input cannot be seen as '
         'masked, because nothing differs there, so when the input holds any N the measurement is named '
         'hard_mask_ambiguous instead of exact_mask, and the intervals found are kept with a name that says '
         "they may be incomplete. Both need the output to have the input's length "
         "(output_sequence_length_mismatch) and the operation's molecule. Every input is expected to have a "
         'row: rows are tied by position (authenticated_native_order) only when the output is closed with '
         'return code 0, the producer is authenticated_native, the order basis is native_fasta_iteration, '
         'there are as many output records as inputs, there is no data before the first header and every '
         'input has a known length above zero; an explicit binding ties its row on its own basis '
         '(native_fasta_iteration gives authenticated_native_order, any other basis caller_declared). A '
         'caller-declared row is still measured, and the one check mask_association_provenance says unknown. '
         "Of the input's own faults only a null length reaches the row (input_substrate_unavailable): an "
         'empty input (length 0) keeps the rows from being tied by position, but a row an explicit binding '
         'ties to it carries no failure for it and is measured. An input with no row is always the failure '
         'input_mask_record_absent: the reader expects one output record for each input '
         '(mask_output_population fails, output_population_mismatch, when the counts differ) and never reads '
         'a missing record as nothing masked.\n'
         '\n'
         'The conversion run (populate_mask_conversion with _conversion_output: a program converts a mask '
         'the input already carries). The input holds the mask itself, in its lower-case letters, so the '
         "converted output must say exactly that. Each row's intervals (counted from 0, end included, out of "
         "bounds as maskinfo_interval_out_of_bounds) must equal, as half-open pairs in the file's order, the "
         "maximal runs of lower-case letters of the input's original sequence (_mask_runs); a list that "
         'covers the same positions but splits or joins runs differently is maskinfo_source_mask_conflict. '
         'For a structured output each interval also names its sequence, and that name must be the one the '
         "input's header gives (_source_relationship, _expected_id): identifiers are compared by a signature "
         'that keeps what makes two names differ (a local 1 is not a local "1"; other is an accession with '
         'version, name and release and nothing else; general is a database and a tag); without parsed '
         "sequence identifiers the expected name is the local integer that is the input's position counted "
         "from 1, and with them it is read from the header's first word (lcl|, ref|, gnl|, or a word with no "
         '|). Where no expected name can be had the row is maskinfo_location_unsupported, never a guessed '
         'join. The input must also have a known length above zero and no failure of its own, an empty input '
         'included (input_substrate_unavailable).\n'
         "Rows exist only for the inputs that carry a mask, in their order, so a row's position is its "
         'position among the masked inputs. They are tied by that order (authenticated_native_masked_order) '
         'only when all of this holds: every input has a known length above zero, no failure, the '
         "operation's molecule and a complete occurrence, and the inputs of each file are numbered 0, 1, 2 "
         '... without a gap, so a caller cannot make a population complete by dropping a row; the producer '
         "is authenticated_native; the outcome is return code 0, succeeded, output complete; the output's "
         'occurrence and the parse are complete and nothing has failed so far, a recorded algorithm option '
         'that differs from the one requested included (that difference is kept as '
         'maskinfo_metadata_invalid, not refused, and it blocks the proof); the output is structured; the '
         'order basis is native_masked_input_iteration; there are as many rows as masked inputs, and each '
         'row agrees with its input as above. If everything holds but the rows disagree, the parse is marked '
         'maskinfo_population_conflict with each disagreement listed. An explicit binding is honoured by its '
         'basis: native_single_input only for a plain interval output of one input and one row '
         '(authenticated_single_input); native_masked_input_iteration only when the order proof holds and it '
         'names the input that stands there; caller_declared for a structured output or a single input, with '
         "the row's mask_association_provenance unknown. A plain interval stream names no sequence, so with "
         'several inputs no row can be tied and each also carries '
         'maskinfo_bare_interval_multirecord_unresolved; with one input it is tied only by an explicit '
         'binding (native_single_input, or caller_declared), never by order.\n'
         'Omission: an input with no row is given a known-zero record (evidence '
         'authenticated_complete_conversion_omission, check known_zero_mask pass) only when the run is '
         'complete with no failure at all and either the order proof holds or the output is a plain interval '
         'stream of a single input that has no mask, no row and the order basis native_single_input. '
         'Otherwise the input has input_mask_record_absent; an unresolved or conflicting row prevents any '
         "inference from omission, as the code's comment says. mask_output_custody is pass only when the run "
         'is complete. _conversion_output is the one constructor of this association: when a saved sheet is '
         'read back, its form calls it again on the saved parts and refuses the sheet if the saved parsed '
         'output differs, so saved rows or omissions cannot get around the proof.\n'
         '\n'
         'When a designer wants which. Take the masking variant where the program decides the mark and '
         'writes one record for every input: the input checks only what the output may not change, and a '
         'missing record is a loss. Take the conversion variant where the output is a re-encoding of '
         'something the input already holds: the input is then the full reference, the output must equal it, '
         'and since rows exist only for some inputs, the absence of a row is evidence only under the full '
         'proof. Where nothing in the input says what the output should be, only the form of the output and '
         'its bounds can be checked.\n'
         '\n'
         'The copies. The evolutionary history copies are the same code as the sequence homology ones. The '
         'gene context maskinfo copy keeps _conversion_output, _source_relationship, _signature and '
         '_expected_id, the same code, because its sheet validator calls _conversion_output on saved '
         'conversion sheets; it has no populate_mask_conversion, and its masking reader has no '
         'parse_sequence_masking_output, though its forms validate the same parsed output.\n'
         '\n'
         "The caller's mistakes are refused with ContractError: in the masking run, input keys that are not "
         "exactly the custody's, a format or mode that is not the operation's, an occurrence whose role is "
         'not mask; in the conversion run, a mode other than convert_mask or an output format other than the '
         "parse's, input keys that repeat or are not in the custody's order, an outcome whose return code or "
         "completeness differ from the custody's, and the order basis native_fasta_iteration (a conversion's "
         'order is that of the masked inputs).\n'
         '\n'
         'Fixed values: the + 1 turns an inclusive end into a half-open one, N is what a hard mask writes '
         'and lower case what a soft mask writes, positions count from 0 as the formats define, return code '
         '0 means success. The conditions of proof are conditions, not numbers an Episode chooses.',
 'shows': 'import hashlib\n'
          'from function_library.readers.sequence_homology_evidence_sequence_masking_inputs import '
          'parse_masking_input_fasta, parse_sequence_masking_output\n'
          'from function_library.readers.sequence_homology_evidence_blast_maskinfo_inputs import '
          'parse_blast_maskinfo, populate_mask_conversion\n'
          'def occurrence(name, direction, role, data):\n'
          '    return {"occurrence_id": name, "direction": direction, "role": role, "ordinal": 0, '
          '"artifact_ref": name,\n'
          '            "sha256": hashlib.sha256(data).hexdigest(), "size_bytes": len(data), "completeness": '
          '"complete"}\n'
          'def inputs(fasta):\n'
          '    return parse_masking_input_fasta(fasta, occurrence=occurrence("in", "input", "sequences", '
          'fasta), molecule="dna")["records"]\n'
          'def custody(records, basis, bindings=()):\n'
          '    return {"producer_kind": "authenticated_native", "sequence_order": [r["record_key"] for r in '
          'records], "order_basis": basis,\n'
          '            "output_complete": True, "native_returncode": 0, "record_bindings": list(bindings)}\n'
          'records = inputs(b">one\\nACGTacgtNN\\n>two\\nGGGGCCCCAA\\n")\n'
          'masking = {"version": "sequence_masking_operation", "program": "dustmasker", "mode": "mask", '
          '"engine_version": None,\n'
          '           "input_format": "fasta", "output_format": "fasta", "masking_style": "hard", '
          '"parse_seqids": False,\n'
          '           "requested_parameters": {"window": None, "level": None, "linker": None}}\n'
          'out = b">one\\nNNNTACGTNN\\n>two\\nGGGGCCCCAA\\n"\n'
          'hard = parse_sequence_masking_output(out, format="fasta", occurrence=occurrence("out", "output", '
          '"mask", out), input_records=records,\n'
          '                                     operation=masking, custody=custody(records, '
          '"native_fasta_iteration"))\n'
          'assert [(r["measurement"], r["intervals_half_open"]) for r in hard["records"]] == '
          '[("hard_mask_ambiguous", [[0, 3]]), ("exact_mask", [])]\n'
          'conversion = {"version": "sequence_masking_operation", "program": "convert2blastmask", "mode": '
          '"convert_mask", "engine_version": None,\n'
          '              "input_format": "fasta", "output_format": "interval", "masking_style": "interval", '
          '"parse_seqids": False,\n'
          '              "input_mask_basis": "lowercase_input", "molecule": "dna",\n'
          '              "requested_parameters": {"masking_algorithm": "dust", "masking_options": '
          '"level=20"}}\n'
          'def convert(fasta, written, bindings):\n'
          '    source = inputs(fasta)\n'
          '    parsed = parse_blast_maskinfo(written, occurrence=occurrence("out", "output", "mask", '
          'written), native_format="interval")\n'
          '    return populate_mask_conversion(operation=conversion, input_records=source, '
          'parsed_maskinfo=parsed,\n'
          '                                    custody=custody(source, "native_single_input", bindings),\n'
          '                                    native_outcome={"returncode": 0, "state": "succeeded", '
          '"output_complete": True})["parsed_output"]\n'
          'bound = [{"output_record_ordinal": 0, "input_record_key": "in#/records/0", "basis": '
          '"native_single_input"}]\n'
          'same = convert(b">a\\nACgtAC\\n", b"2 - 3\\n", bound)\n'
          'assert (same["records"][0]["association"], same["records"][0]["measurement"]) == '
          '("authenticated_single_input", "exact_mask")\n'
          'conflict = convert(b">a\\nACgtAC\\n", b"1 - 3\\n", bound)\n'
          'assert conflict["records"][0]["measurement"] == "unavailable" and [f["code"] for f in '
          'conflict["failures"]] == ["maskinfo_source_mask_conflict"]\n'
          'nothing = convert(b">a\\nACGTAC\\n", b"", [])\n'
          'assert nothing["known_zero_records"][0]["evidence_kind"] == '
          '"authenticated_complete_conversion_omission"',
 'runs': 'python',
 'seen_in': [('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              'the conversion variant: _conversion_output (the order proof, the bindings by basis, '
              'completeness of a row, the known-zero records), _source_relationship (the equality with the '
              "input's lower-case runs and the identifier check), _signature and _expected_id, and "
              'populate_mask_conversion, which hands the result to the sheet'),
             ('readers/sequence_homology_evidence_sequence_masking_inputs.py',
              'the masking variant: parse_sequence_masking_output, native_order (the proof of tying by '
              'position), the soft and hard comparisons and hard_mask_ambiguous; parse_masking_input_fasta '
              "keeps the input's case the conversion is compared with"),
             ('readers/evolutionary_history_evidence_blast_maskinfo_inputs.py',
              "the same conversion code, importing its own kind's records, forms and masking reader"),
             ('readers/evolutionary_history_evidence_sequence_masking_inputs.py',
              'the same masking code; only the import of the normalizer differs'),
             ('readers/gene_context_evidence_blast_maskinfo_inputs.py',
              '_conversion_output and the three functions it needs, the same code, kept for the sheet '
              'validator; no populate_mask_conversion'),
             ('readers/gene_context_evidence_sequence_masking_inputs.py',
              'no parse_sequence_masking_output: this kind measures no mask output itself'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              '_mask_runs, the one extraction of runs shared by the readers and the form; _mask_record and '
              '_parsed, which derive the intervals and the measurement again on a saved sheet; '
              '_conversion_sheet_relationships, which calls _conversion_output again')],
 'leads_to': (('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/parse_masking_input_fasta/a_masking_programs_files_are_read_with_every_part_placed_every_fault_kept_and_a_record_whole_only_when_closed.py',
               'How the input rows and output records compared here were read, keeping case and every fault, '
               'and when a record counts as whole because something closed it.'),
              ('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/populate_sequence_masking_sheet/from_a_masking_programs_files_to_one_checked_sheet_and_what_each_step_needs_of_the_one_before.py',
               "The whole path from the masking program's files to one checked sheet, of which tying and "
               'measuring the output rows is one step, and how a fault of one step reaches the sheet.'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               'The closed records of one masking run, and how the saved sheet works the intervals out again '
               "with the same run extraction and rebuilds a conversion's output with the reader's one "
               'constructor, so saved rows cannot get around this proof.'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               'The same rule beyond masking: a link, a choice or a read value held with the word that says '
               'how it is known, as applied to a file and the run that made it, a requested scope, and the '
               'choices a structure file leaves open.'))}
