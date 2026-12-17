LESSON = {
    'topic': 'The forms of one run of a sequence-masking program: a closed record for each thing the run touches (the '
             'request, each file, the input rows, the parsed output and who vouches for its order, the native parse, '
             'the statistics, how the run ended, the joined sheet, the numbers worked out from it), each tied by checks '
             'to the records it rests on, with a conversion run as a variant named by a field',
    'use_when': 'designing the forms for one run of an outside program whose output must be matched back to the '
                'inputs it was given and measured: what records to split the run into, what each must hold, how each '
                'is tied to the ones before it, and how a second kind of run that writes nearly the same records is '
                'fitted into the same family; also choosing how a request an Episode fills is checked against the '
                'program it names',
    'files': ('task.py',),
    'with': ('sequence_masking_molecule', 'sequence_masking_operation_schema'),
    'says': (
        'The point. A run of a masking program is kept as a small family of closed records, one for each thing the '
        'run touches, all checked through one entry, validate_sequence_masking_record(kind, value): a table maps '
        'each kind name to its validator, an unknown kind is refused, every refusal is one ContractError '
        'whose text is "sequence_masking_" and a stable word, and what comes back is a deep copy nothing else holds. '
        'Each record is checked first for its exact keys and closed values and then against the records it rests '
        'on, so the joined sheet, once it passes, can be read back and trusted by code that never opens the files '
        'again. A wrong shape is the caller\'s error and is refused; a fault in the program\'s own data (a record '
        'that could not be read, an output that could not be matched) is valid as long as the record says so in a '
        'check or a failure. The module states its own limits: it chooses no default for the program, '
        'authenticates no producer, and scores nothing.\n\n'
        'The records, in the order a run makes them, and what ties each to the others:\n'
        '1. The request (Operation). Each program and mode has a row in one table, PARAMETERS: dustmasker, '
        'segmasker and windowmasker mask; windowmasker create_counts (making the statistics a later windowmasker '
        'run reads); convert2blastmask convert_mask. Every parameter of the row must be named; null means the '
        'Episode did not set it, and the module chooses no default for it. sequence_masking_operation_schema(program=, '
        'mode=) builds from the same row the closed schema an Episode fills, so the schema and the validator hold a '
        'request to the same parameters and bounds: bounds become minimum and maximum, a text parameter may hold no NUL character, '
        'program and mode are constants, nothing extra is allowed. The format and style a mode allows are written '
        'in both: interval output with interval style, or FASTA with soft masking, or with hard masking for '
        'dustmasker only; create_counts writes the statistics text, with style not_applicable and parse_seqids '
        'false. The molecule a run needs belongs to the request and is never read from the sequences: '
        'sequence_masking_molecule gives protein for segmasker, dna for dustmasker and windowmasker, and for a '
        'conversion the molecule the request declares. The readers mark an input of another molecule with the '
        'failure incompatible_input_molecule, and the sheet requires the match for every measured record.\n'
        '2. Each file (Occurrence): its id, direction, role, ordinal, sha256 (64 lowercase hex characters), size '
        'and completeness, with the role held to its direction (sequences and reference sequences are inputs; the '
        'mask, stdout and stderr are outputs; statistics may be either, read by a masking run or written by a '
        'counts run). Every record that points into a file is held inside it: a byte offset must be below the '
        'file\'s size.\n'
        '3. The input rows (InputRecord, gathered in an InputParse whose rows all share its one file and have '
        'distinct keys). A row\'s key is its file\'s id, "#/records/" and its ordinal, so it names one place. The '
        'original sequence is kept with no whitespace, beside its upper-case form. A row whose length is null could '
        'not be used and must carry at least one failure saying why; a row with a length must have that of its '
        'upper-case sequence, only symbols of its molecule (ALPHABETS), a non-blank header, and no failure but '
        'empty_sequence at length 0. A row\'s checks and failures carry its own key, and its failures its file and '
        'the stage input.\n'
        '4. The parsed output (ParsedMaskOutput) with its custody: who produced the file, the input keys in the '
        'order given, on what basis that order is trusted, whether the output is complete, the return code, and '
        'any explicit binding of an output record to an input. Each mask record names its association; a record '
        'carries a measurement other than unavailable only with an input key and a complete record, and exact_mask '
        'only with no failure. Records that could not be matched are kept in unassigned_records with a null key. '
        'A mask record keeps its place in the output (byte offset, first and last line), each native interval row '
        'the line it was on, inside those lines, and the half-open pairs with start below end. A FASTA output '
        'record holds the written sequence and no interval rows; an interval or conversion record holds no '
        'sequence.\n'
        '5. The native parse of a converted mask (BlastMaskInfoParse), only in a conversion: the program\'s output '
        'read into a tree whose every node keeps the bytes and lines it covers; it may say complete only when '
        'nothing was left unread, and the binary encoding is declared unsupported in the form itself (no records, '
        'and the failure maskinfo_binary_reader_unimplemented), so it is said and not guessed. The relationships '
        'the reader derives from the tree are checked by the reader\'s own _validate_native_relationships, which '
        'the form calls. A native record called complete has no failure and every interval with a start and an end, '
        '0 <= start <= end; only a record that is not complete may leave a coordinate null. Its failures name no '
        'input record, since native records are numbered in their own namespace (native_failure_input_namespace), '
        'and each is found again in the parse\'s own failures (lost_native_diagnostics).\n'
        '6. The statistics (WindowMaskerStatistics), with role statistics. Each value read from the text keeps its '
        'text beside it and must agree with it: a unit\'s hex code must parse to its number, a percentage\'s '
        'lexeme to its value. Its reference_binding, when given, must name this file, and a StatisticsBinding '
        'marks a file generated (with the references it was counted from and the attempt that made it) or '
        'supplied; authenticated_generation is allowed only on a generated one.\n'
        '7. How the run ended (NativeOutcome): succeeded only with return code 0, failed only with a non-zero or '
        'unknown code, incomplete only with the output not complete.\n'
        '8. The sheet (SequenceMaskingSheet), for a masking or a conversion run only (a counts run makes '
        'statistics, not a sheet). It joins the parts and holds them to each other: the inputs are exactly the '
        'keys the custody lists; the parsed format is the request\'s output format; statistics only for '
        'windowmasker; the return code and output-complete flag of the outcome equal the custody\'s; every check '
        'and failure of every part is found again in the sheet. For each measured record it works out again what '
        'the output says, and refuses a sheet whose stated intervals differ: the input row is of the request\'s '
        'molecule with a known length; an interval or converted record\'s half-open pairs are its native inclusive '
        'intervals with one added to the end, inside the input; a FASTA record\'s sequence has the input\'s '
        'length; a soft mask changes only case and its intervals are exactly the runs of lowercase letters; a hard '
        'mask changes a position only to N and its intervals are exactly the runs turned into N, named '
        'hard_mask_ambiguous when the input already held an N (such a position is the same before and after, so '
        'whether it was masked cannot be read off the output) '
        'and exact_mask otherwise. The runs are extracted by the one function _mask_runs, which the readers use '
        'too, so builder and check cannot drift. A conversion sheet\'s parsed output must equal what the reader\'s '
        'one constructor, _conversion_output, builds again from the same inputs, request, native parse, custody '
        'and outcome: the code\'s comment gives the reason, that saved rows or omissions must not get around the '
        'original source and outcome proof.\n'
        '9. The numbers worked out from a sheet (SequenceMaskingComponents, one RecordComponents per input key). '
        'Each Count is a value or a machine-word reason it is missing, never both and never neither, in a stated '
        'unit (nt or aa for positions, intervals for interval counts); the masked fraction has as numerator the '
        'masked positions and as denominator the input length of the same record, a value only with a numerator '
        'not above a non-zero denominator, from 0 to 1. So "nothing was masked" (0) is told apart from "could not '
        'be measured" (a reason). The counting itself is done by a calculation outside this module; the form only '
        'holds the numbers to each other.\n\n'
        'The variation: a conversion run in the same family. A second kind of run, converting the lowercase '
        'masking already in the input into the program\'s mask format, writes nearly the same records and is read '
        'by the same sheet, views and calculator, so it is not a family of its own. Each record names its variant '
        'itself, and the validator tests it once at the top and then requires exactly that variant\'s keys: an '
        'Operation is a conversion when its program is convert2blastmask (it adds input_mask_basis and a declared '
        'molecule, every parameter must be a present string and the masking algorithm not blank, the native mask '
        'formats are allowed beside interval, and the style is interval only); a mask record when it holds '
        'native_record_ref (its coordinates may be null, and it has its own two proved associations); a parsed '
        'output when it holds native_maskinfo (it adds the native parse and known_zero_records, inputs the '
        'conversion left out, each with the evidence word authenticated_complete_conversion_omission, refused by '
        'the sheet when an input or custody failure is present). The ordinary output is held by an explicit check '
        '(legacy_custody_variant) to the order bases native_fasta_iteration, caller_declared and unknown, and to '
        'bindings of basis native_fasta_iteration or caller_declared, so it cannot carry the bases only a conversion '
        'uses. How '
        'an unbound record is matched differs too: for the ordinary output the form itself checks a match by '
        'position against the proof the custody gives; a conversion\'s matches (by the order of the inputs that '
        'carried a mask, or by explicit binding) are made by the reader\'s one constructor, and the form holds them '
        'by building the output again in the sheet. The sheet ties '
        'variant to request: native_maskinfo exactly when the mode is convert_mask; and the parsed output requires '
        'every mask record to be of its own variant (mask_record_variant). Want a variant named by a field when the two kinds share most fields and one '
        'sheet, one set of views and one calculator serve both; want separate versioned records when they travel '
        'and are stored apart.\n\n'
        'What a designer copies. When a run\'s facts are needed later by code that must not reopen the files: '
        'split the run into records by what each part is (request, file, input row, output record, how its order '
        'is vouched for, how the run ended), give each a key that names one place, keep what could not be read as a '
        'failure inside the record, and let the joined record work out again what can be read off the output. When '
        'an Episode chooses how to run the program, build the schema it fills from the same table that checks the '
        'record.\n\n'
        'Fixed numbers. The integer ceilings (largest signed 32-bit and 64-bit values), the percent parameters '
        'from 0 to 100, the counting unit length from 1 to 16, line numbers from 1, the 64-character digest and the '
        'machine-word pattern are limits of what a request or record may state; every value inside a parameter\'s '
        'range stays the Episode\'s to choose, and no decision of an Episode turns on these limits.\n\n'
        'How it raises. Each validator raises on the first broken rule with its own word and repairs nothing. The '
        'two reader functions it calls are imported when the check runs, because the reader modules import this '
        'module when they load. The copies of this module for the other kinds of evidence are the same code and '
        'differ only in their import lines: each raises its own kind\'s ContractError and calls its own kind\'s '
        'reader.'
    ),
    'shows': (
        'from function_library.forms.sequence_homology_evidence_sequence_masking_contracts import (\n'
        '    sequence_masking_molecule, sequence_masking_operation_schema, validate_sequence_masking_record)\n'
        '# The request: one table of parameters gives both the schema an Episode fills and the check of the record.\n'
        "operation = {'version': 'sequence_masking_operation', 'program': 'dustmasker', 'mode': 'mask',\n"
        "             'engine_version': None, 'input_format': 'fasta', 'output_format': 'fasta', 'masking_style': 'hard',\n"
        "             'parse_seqids': False, 'requested_parameters': {'window': 64, 'level': None, 'linker': None}}\n"
        "assert validate_sequence_masking_record('Operation', operation) == operation\n"
        "assert sequence_masking_molecule(operation) == 'dna'\n"
        "schema = sequence_masking_operation_schema(program='dustmasker', mode='mask')\n"
        "assert schema['properties']['requested_parameters']['properties']['level']['type'] == ['integer', 'null']\n"
        'try:  # a hard mask is offered by dustmasker only\n'
        "    validate_sequence_masking_record('Operation', dict(operation, program='segmasker',\n"
        "        requested_parameters={'window': 12, 'locut': None, 'hicut': None}))\n"
        'except Exception as error:\n'
        "    assert str(error) == 'sequence_masking_mode_format'\n"
        'else:\n'
        "    raise AssertionError('accepted')\n"
        '# How a run ended must agree with itself: a run called succeeded returned 0.\n'
        'try:\n'
        "    validate_sequence_masking_record('NativeOutcome', {'returncode': 1, 'state': 'succeeded', "
        "'output_complete': True})\n"
        'except Exception as error:\n'
        "    assert str(error) == 'sequence_masking_native_outcome'\n"
        'else:\n'
        "    raise AssertionError('accepted')\n"
        '# A number worked out from the sheet is a number or the reason it is missing; a copy comes back.\n'
        "count = {'value': None, 'unit': 'nt', 'missing_reason': 'input_length_unavailable'}\n"
        "copy = validate_sequence_masking_record('Count', count)\n"
        'assert copy == count and copy is not count\n'
        'try:\n'
        "    validate_sequence_masking_record('Count', dict(count, missing_reason=None))\n"
        'except Exception as error:\n'
        "    assert str(error) == 'sequence_masking_count_missing_reason'\n"
        'else:\n'
        "    raise AssertionError('accepted')"
    ),
    'runs': 'python',
    'seen_in': [
        ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
         'the whole family: _VALIDATORS (the table of kinds) and validate_sequence_masking_record (one entry, a deep copy '
         'back); PARAMETERS, _operation, sequence_masking_operation_schema and sequence_masking_molecule (the '
         'request); _occurrence; _input_record and _input_parse; _custody, _mask_record and _parsed (association, '
         'unassigned records, the variant tests); _blast_maskinfo_parse and the native records; _statistics and '
         '_statistics_binding; _outcome; _sheet, _mask_runs and _conversion_sheet_relationships (what is worked out '
         'again); _count, _fraction, _record_components and _components'),
        ('forms/gene_context_evidence_sequence_masking_contracts.py',
         'the same code for gene context evidence; only the import lines differ: its own ContractError and its own '
         "kind's maskinfo reader"),
        ('forms/evolutionary_history_evidence_sequence_masking_contracts.py',
         'the same code for evolutionary history evidence, bound to its own kind\'s modules in the same way'),
        ('readers/sequence_homology_evidence_sequence_masking_inputs.py',
         'builds the input rows, the parsed output and the sheet, compares each input\'s molecule with '
         'sequence_masking_molecule, and passes every part through validate_sequence_masking_record'),
        ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
         'builds the native parse and the conversion variant; holds _conversion_output and '
         '_validate_native_relationships, which the form calls again'),
        ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
         'selects from the saved sheet, components and statistics, trusting what the forms checked; its '
         'COUNT_SCHEMA and FRACTION_SCHEMA give each count and fraction it hands on the same fields, the missing '
         'reason among them'),
        ('forms/native_blast_masking_contracts.py',
         'builds the job a run is launched from on the operation schema and parameter table of this module'),
    ],
    'leads_to': [
        ('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/populate_sequence_masking_sheet/'
         'from_a_masking_programs_files_to_one_checked_sheet_and_what_each_step_needs_of_the_one_before.py',
         'the readers\' side of the same run: which step builds each of these records and what it needs of the '
         'step before'),
        ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/'
         'nothing_is_joined_chosen_or_written_without_stated_proof.py',
         'the custody and association of step 4 in full: what counts as proof that an output record belongs to an '
         'input, and the same rule in other forms'),
        ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/'
         'shape_first_then_the_record_checked_against_itself.py',
         'the pattern step 8 is a case of: shape first, then the record against itself, with what a reader derived '
         'worked out again'),
        ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/'
         'a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py',
         'the pattern behind refusing a wrong shape while keeping a fault of the data as a failure'),
        ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/blast_utility_schema_for_version/'
         'a_new_kind_of_record_joins_a_closed_family_as_new_branches_and_the_old_ones_stay_exact.py',
         'the conversion variant set beside the other way of adding a kind: versioned branches in a registry'),
        ('forms/lessons/bvbrc_data_schema/schema/'
         'one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
         'the pattern of step 1: one description gives both the schema a model fills and the check'),
        ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/'
         'a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
         'the job a request becomes, closed on every side, and the molecule taken from the request'),
        ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/'
         'a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
         'the pattern of step 9: a value with whether it is there, why not, and its unit'),
        ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_parsed_structure/'
         'what_is_read_from_a_file_keeps_its_place_in_the_file_and_a_rewrite_keeps_the_original_beside_it.py',
         'the pattern of steps 5 and 6: what is read keeps its place in the file and its original text'),
        ('readers/lessons/sequence_homology_evidence_blast_maskinfo_inputs/populate_mask_conversion/'
         'a_mask_is_measured_against_the_input_it_came_from_on_a_row_tied_by_proof_and_no_row_is_no_mask_only_when_all_is_proved.py',
         'how the conversion variant\'s associations and known-zero records are built by the one constructor the '
         'sheet calls again'),
        ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/'
         'a_contract_kept_as_one_copy_for_each_kind_of_evidence_is_the_same_code_bound_to_that_kinds_own_modules.py',
         'why the module is kept as one copy for each kind of evidence'),
    ],
}
