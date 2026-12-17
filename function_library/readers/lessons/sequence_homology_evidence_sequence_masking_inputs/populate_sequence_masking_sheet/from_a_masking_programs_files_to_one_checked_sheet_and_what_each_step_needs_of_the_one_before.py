LESSON = {'topic': 'From the files a masking program read and wrote to one checked sheet that later steps select '
          'from: what each step needs of the one before and how a fault travels',
 'use_when': 'building the chain that turns the files of an outside program (the sequences it was given, '
             'what it wrote, its statistics, how the run ended) into one saved record that later code '
             'selects facts from, where every step must work from controlled data and no step may lose a '
             'fault of an earlier one',
 'files': ('task.py',),
 'says': 'The path has five steps. No step opens a file: the host captures each file and supplies its bytes '
         "with a descriptor (an 'occurrence': id, direction, role, ordinal, sha256, size, completeness), and "
         'the functions that read a captured file (steps 2 and 3) check its bytes against the descriptor; '
         "who produced the bytes is the host's to settle.\n"
         '1. preflight_masking_input_fasta looks at the input bytes before capture and gives valid or the '
         'failures.\n'
         '2. parse_masking_input_fasta reads the captured input into one row for each record. What the next '
         'step needs of a row: its record_key, its molecule, its length (null when the record cannot be '
         'used), its normalized sequence, and its original case.\n'
         '3. parse_sequence_masking_output reads the mask output, in interval or FASTA form, against those '
         'rows and the custody (who produced the output, the keys of the inputs in the order given, on what '
         'basis the order is trusted, whether the output is complete, the return code, any explicit bindings '
         'of output ordinals to input keys). The keys of the rows must be exactly the keys the custody '
         'lists. It hands on, for each output record: its association (or none, and then it is kept apart as '
         'unassigned), its completeness, its intervals and a measurement, and the failures that stopped any '
         'of that.\n'
         '4. populate_sequence_masking_sheet joins the input rows, the parsed output, the statistics '
         '(windowmasker only) and the outcome of the run into the sheet, adding only the absent statistics '
         "and the way the run ended. The outcome's return code and completeness must be those of the "
         'custody.\n'
         '5. The result view selects from the saved sheet (and from the components and statistics, when '
         'calculated): the module says it does pure selection without numerical work, copies exact saved '
         'values and keeps an unavailable selection as a typed fact. The counts and the masked fraction it '
         'hands on come from a calculation that is not among these files; the form of that calculation (a '
         'count or a fraction is a number or the reason it is missing) is in the forms module.\n'
         '\n'
         'How a fault travels. Steps 2 to 4 each pass their result through validate_sequence_masking_record '
         'before it is returned, so the step after them never sees a part that is not well formed: a wrong '
         'call is refused with a stable word, and a fault of the data is kept in the part as a check or '
         'failure with a stage (input, parse, association, native, statistics, calculation, custody). Each '
         "part's checks and failures are joined into the sheet, and the form refuses a sheet that lost any. "
         "A step that cannot measure says 'unknown' or 'unavailable' with a reason, and the step after it "
         'carries the reason on; none of them replaces a missing number with zero.\n'
         '\n'
         'The conversion operation (convert2blastmask) takes the same path with a different third step: '
         "parse_blast_maskinfo reads the program's maskinfo output and populate_mask_conversion builds the "
         'parsed output and calls the same step four.\n'
         '\n'
         'Use this chain where the facts of a run are needed later by code that must not re-open the files, '
         "and where the program is outside and may fail. Fixed values are the form's vocabularies (stages, "
         'statuses, roles), which are the shape of the record and decide nothing for an Episode.',
 'seen_in': (('readers/evolutionary_history_evidence_sequence_masking_inputs.py',
              'steps 1 to 4 for evolutionary history evidence; the sequence reader it calls is the private '
              'copy in readers/sequence_input_reader.py'),
             ('readers/gene_context_evidence_sequence_masking_inputs.py',
              'steps 1 and 4 only: this copy holds the preflight and the sheet; it has no step 2 or 3'),
             ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              'the conversion variant: its third step, and populate_mask_conversion which calls step 4'),
             ('readers/evolutionary_history_evidence_blast_maskinfo_inputs.py',
              'the same conversion variant for evolutionary history evidence'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              'the forms of every part and the validator each step passes its result through'),
             ('forms/gene_context_evidence_sequence_masking_contracts.py',
              'the same forms for gene context evidence'),
             ('forms/evolutionary_history_evidence_sequence_masking_contracts.py',
              'the same forms for evolutionary history evidence'),
             ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
              'step 5: selects from the saved sheet, components and statistics'),
             ('readers/gene_context_evidence_sequence_masking_result_views.py',
              'step 5 for gene context evidence'),
             ('readers/evolutionary_history_evidence_sequence_masking_result_views.py',
              'step 5 for evolutionary history evidence')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/parse_masking_input_fasta/a_masking_programs_files_are_read_with_every_part_placed_every_fault_kept_and_a_record_whole_only_when_closed.py',
               'Steps 2 and 3 in full: each part kept with its exact text and place, every fault kept, and a '
               'record counted whole only when something closes it.'),
              ('readers/lessons/sequence_homology_evidence_blast_maskinfo_inputs/populate_mask_conversion/a_mask_is_measured_against_the_input_it_came_from_on_a_row_tied_by_proof_and_no_row_is_no_mask_only_when_all_is_proved.py',
               'Step 3 in full: how each output row is tied to its input by proof and measured against it, '
               'and the conversion variant of the same step.'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               "The forms every step passes its result through, and how the sheet is refused when a part's "
               'checks or failures were lost.'),
              ('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'Step 5: how the result view copies saved values, turns each unfilled selection into a typed '
               'failure, and treats an absence the saved record already names as expected.'))}
