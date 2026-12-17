LESSON = {'topic': 'One normalizer that cleans a sequence one way, names what is odd about it beside the record, and '
          'refuses only what cannot be a sequence; because a refusal stops its whole input, every reader of '
          'a file calls it on one record it has already cut out, or only on a record its own checks passed',
 'use_when': 'a sequence a person or a program supplied must reach later steps in one clean form; deciding '
             'which problems stop the reading and which only travel with the record; keeping two records of '
             'one name apart; and deciding where the checks of a record live when a file may be partly bad '
             'and each bad record must be reported by its place',
 'files': ('task.py',),
 'says': 'The point. parse_sequences turns text or bytes into a list of SequenceRecord, each with its '
         'sequence cleaned the same way (every whitespace character removed, letters made upper case) and a '
         'tuple of issues, so that what is odd about a record travels with it. What is wrong is split in '
         'two. What makes the input impossible to read as sequences stops the reading with a ContractError '
         'carrying a code. What is only unexpected for the molecule the caller declared is an issue on the '
         'record, and nothing is dropped or repaired.\n'
         '\n'
         'Refused, each with its own code: a molecule or format outside the declared ones '
         "(unsupported_input_declaration); bytes that are not UTF-8 (input_not_utf8); format 'auto' on text "
         "whose first non-blank character is not '>' (sequence_representation_unrecognized: auto can only "
         'recognize FASTA, and a bare sequence is never guessed); a sequence line before any header '
         '(sequence_before_fasta_header); a header with no identifier (empty_sequence_identifier); a record '
         'with no sequence (empty_sequence); a non-ASCII or unprintable character '
         '(unrepresentable_sequence_symbol); and no record at all (empty_input). Issues, with the record '
         "kept: a symbol outside the declared molecule's alphabet (unexpected_symbol_for_declared_molecule; "
         "a gap character is one of these); for protein, '*' anywhere but the last place "
         '(internal_protein_stop_symbol); an identifier already used by an earlier record '
         "(duplicate_source_identifier). Molecule 'unspecified' has no alphabet and so never reports the "
         'first. The identifier is the first word of the header and the rest is the description; format '
         "'raw' reads the whole input as one sequence named by the caller (default 'input'); format 'fasta' "
         "cuts at lines beginning, after leading whitespace, with '>', passes over blank lines and joins a "
         "record's lines.\n"
         '\n'
         'SequenceRecord is frozen, with five fields: name, sequence (cleaned), description, occurrence (how '
         'many records of the same name came before; 0 for the first) and issues (a tuple of codes); to_dict '
         'gives the same fields as plain data. Frozen, so no field changes after the record is made; the '
         'issues are part of the record, to be read, counted or turned into failures by whoever receives it; '
         'and the occurrence tells two records of one name apart, since nothing is renamed or merged.\n'
         '\n'
         'The variation is in how a reader of a whole file uses it. A refusal ends the call, and with it '
         'every record of the input, so a reader that must keep the good records and report each bad one by '
         'its place never hands it a whole file. It cuts the file into records itself and calls the '
         "normalizer on one record's text as format 'raw':\n"
         '- the readers of supplied FASTA, FASTQ, raw and GenBank files call it on each record as it is cut '
         "out, so its refusal becomes that record's failure and its issues are copied onto the record; they "
         'count repeated names themselves and add duplicate_source_identifier, since a one-record call never '
         'sees a repeat;\n'
         "- the readers of a masking program's input go further: the checks that decide whether a record is "
         'valid live in the reader (empty identifier, unreadable bytes, a record cut off before it is '
         "complete, a gap character, a symbol outside the reader's own alphabet), every failure is listed "
         'with its line, an invalid record is kept as it came, and the normalizer is called only for a '
         'record that passed and is not empty, and only its .sequence is taken. There the normalizer is only '
         'the cleaning: its refusals cannot occur on such input, its issues are not consulted, and gaps and '
         'foreign symbols that it would only flag have already been refused by the reader.\n'
         'Call the whole input through it at once only where one bad record should stop the work. Put the '
         'checks in the reader when the file may be partly bad and the good records must still be read. '
         "Upper-casing loses the input's case: where case carries meaning (a soft-masked sequence marks "
         'masked positions in lower case), keep the original text beside the cleaned one, as the masking '
         'readers do.\n'
         '\n'
         'Fixed sets: the alphabets written in the code for each molecule (DNA: A C G T and R Y S W K M B D '
         'H V N, no U; RNA: the same with U in place of T; protein: the 20 letters A C D E F G H I K L M N P '
         "Q R S T V W Y, then B X Z J U O and '*'). They define what each declared molecule means and take "
         'no decision from an Episode; a symbol outside them is reported, not refused.',
 'with': ('SequenceRecord',),
 'shows': 'from function_library.readers.sequence_input_reader import SequenceRecord, parse_sequences\n'
          '\n'
          "records = parse_sequences('>a first\\nacgt\\nACGU\\n>a\\nAC*G\\n', format='fasta', "
          "molecule='dna')\n"
          "assert [r.sequence for r in records] == ['ACGTACGU', 'AC*G']\n"
          "assert records[0].description == 'first' and [r.occurrence for r in records] == [0, 1]\n"
          "assert records[1].issues == ('unexpected_symbol_for_declared_molecule', "
          "'duplicate_source_identifier')\n"
          'try:\n'
          "    parse_sequences('>a\\nACGT\\n>\\nACGT\\n', format='fasta', molecule='dna')\n"
          "    raise SystemExit('read past a header with no identifier')\n"
          'except Exception as error:\n'
          "    assert str(error) == 'empty_sequence_identifier'\n"
          'try:\n'
          "    records[0].name = 'b'\n"
          "    raise SystemExit('changed')\n"
          'except Exception as error:\n'
          "    assert type(error).__name__ == 'FrozenInstanceError'\n",
 'runs': 'python',
 'seen_in': (('readers/sequence_input_reader.py',
              'parse_sequences holds the two kinds of problem apart; SequenceRecord is the frozen record '
              'with occurrence and issues'),
             ('records/*_evidence_domain.py',
              'the same function and record in the records modules; the readers of supplied files and two of '
              'the masking readers bind those copies'),
             ('readers/material_parsing.py',
              "_record: one record's sequence through a raw call named by the header's first word, its "
              'issues copied, the repeat counted by the reader'),
             ('readers/genbank_intake.py',
              'records: the defined sequence of one parsed record through a raw call; a refusal becomes that '
              "record's failure"),
             ('readers/evolutionary_history_evidence_sequence_masking_inputs.py',
              "_input_observations: the reader's own checks and failure list with line numbers, then the one "
              'call for a valid non-empty record, taking only .sequence; the original text kept beside it; '
              'this copy imports the normalizer from readers/sequence_input_reader.py'),
             ('readers/*_evidence_sequence_masking_inputs.py',
              'the same _input_observations in the other copies, binding the normalizer of their records '
              'module'),
             ('forms/evolutionary_history_evidence_sequence_masking_contracts.py',
              "ALPHABETS: the masking reader's own alphabets, which it checks before the normalizer is "
              'reached')),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/parse_sequences/a_sequence_is_normalized_once_before_it_is_counted_hashed_or_compared_and_each_record_of_a_file_is_read_apart_so_one_bad_record_renumbers_no_other.py',
               "How jobs and identity checks use the same normalizer: a query's length and digest, and the "
               'comparison with what a service says it received, are all taken from the cleaned sequence.'),
              ('readers/lessons/material_parsing/records/a_supplied_sequence_file_is_read_record_by_record_into_what_was_read_and_typed_failures_and_each_format_starts_again_only_where_a_record_start_is_certain.py',
               'The reader of supplied files that calls it record by record, counts repeated names itself, '
               'and decides where each format starts again after damage.'),
              ('readers/lessons/sequence_homology_evidence_sequence_masking_inputs/parse_masking_input_fasta/a_masking_programs_files_are_read_with_every_part_placed_every_fault_kept_and_a_record_whole_only_when_closed.py',
               'The masking reader that keeps the checks in itself and calls the normalizer only for records '
               'that passed, keeping the original case beside the cleaned sequence.'))}
