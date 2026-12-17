LESSON = {'topic': 'A fact an outside program guesses from a file before reading it (here the alphabet) is either '
          "given, or found by replaying the program's own pre-read as a recorded scan; it travels with its "
          'basis and its scan, is missing by name when it cannot be settled, and the saved scan can be '
          'audited by recomputing every answer in it',
 'use_when': 'something must be known about a file before its rows can be read (its alphabet, its kind), it '
             "may come from a setting or from the outside program's own guess, the reading must agree with "
             'what that program would decide, and later steps (reading rows, calculating, reading the '
             "program's output, checking a saved sheet) must use the same fact, know where it came from, and "
             'say plainly when it is missing',
 'files': ('task.py',),
 'says': 'The point: when the program that will use a file first looks at part of it to guess a fact, the '
         'reader does what the program does on the original bytes and returns the look as data (the counts, '
         'each moment the question was asked and its answer, how far it went, why it stopped), not the fact '
         'alone. It chooses nothing, decodes no row and calculates nothing. A fact found this way and a fact '
         'given by a setting go down the same path with their basis beside them, and when it could not be '
         'settled it is missing under a name; nothing is read as DNA to get on.\n'
         'Given or found. read_hmmer_alignment_input takes an optional alphabet flag. Given, no scan is run '
         "and the basis is 'explicit_flag'; not given, infer_hmmer_alignment_alphabet runs once on the "
         "original bytes and the basis is 'native_source_inference'. With an alphabet the rows are read in "
         "it; without one no row is read, the end state is 'alphabet_undetermined' (the sample too small or "
         "mixed) or 'source_semantics_unestablished' (the scan met what the program's source does not fix), "
         "and the result says 'alignment_decoding_unavailable'. When the bytes do not match their "
         "occurrence's size or digest, nothing is scanned or taken (only a Stockholm or Pfam file is still "
         "read for its structure), and the native preparation driver stops with 'input_identity_mismatch'. "
         'When the task or a flag gives the alphabet, do not guess.\n'
         "The scan. Which bytes count is the program's rule for each format. Stockholm, Pfam and SELEX: the "
         "first token of a line (the name) is skipped, a line whose first token starts with '#' is skipped, "
         'and every letter after the name and the blanks after it counts. AFA and A2M: blank lines and lines '
         "whose first non-white byte is '>' are skipped, the rest of the line counts. Clustal and "
         'Clustal-like: every line up to and including the first non-blank one is the header and is skipped, '
         "then the first token of each line is skipped, with no test for '#'. PHYLIP and its sequential "
         'form: the header is skipped the same way, a line shorter than ten bytes or blank is skipped, and '
         'every other line counts from byte ten on, even a continuation line with no name. PSI-BLAST is in '
         'none of these lists and takes the plain branch: no header skipped, the first token skipped, no '
         "test for '#'. Only A to Z and a to z count, folded to one case. The program asks after a line when "
         'the letters counted are strictly more than 500, then 5000, then 50000; a checkpoint takes the '
         'whole line (a line is never cut), asks once, and is recorded with its counts, line, byte end, '
         "answer and rule. 'determined' stops the scan ('checkpoint'); 'undetermined' goes on to the end of "
         "the file with no cap and asks once more there ('eof'), except for Clustal and PHYLIP when no "
         'header line was found, because the program returns before asking and the reader does not invent a '
         "call it did not make. Empty or all-blank input is a scan that read nothing: 'undetermined', not an "
         'error.\n'
         "Where it stops without an answer. 'source_semantics_unestablished', no alphabet and one "
         'diagnostic, in two cases: a byte of 128 or more where the program calls a C character-class test '
         "(the diagnostic gives its position, 'ascii_ctype' expected, and its hex), or a letter count past "
         "the program's integer (32-bit in six of the scanners, 64-bit in the PHYLIP one), where the whole "
         "line's counts are kept and the overflow is not imitated.\n"
         'The answer. classify_easel_alphabet_counts is a pure function of the 26 letter counts and returns '
         'the alphabet, a status and the name of the rule that decided. The rules are tried in order: ten '
         "letters or fewer, 'short_sample' (undetermined); more than 2000 letters and all N, DNA "
         "('all_n_dna'); any of E F I J L O P Q Z, amino ('aa_only_letter'); at most 2 per cent of letters "
         'other than A, C, G, T or N with all four of A, C, G, T present, DNA, and the same with U for T, '
         "RNA ('dna_canonical_fraction', 'rna_canonical_fraction'); a rule for amino acids by diversity "
         "('amino_diversity'), kept as the program has it although its comment says it cannot be met once "
         'the third rule has failed; else undetermined. A total past the signed 64-bit range, or a count '
         'past 32 bits of a letter the program narrows (E F I J L O P Q Z, A C G, D H K M R S V W Y; not N, '
         "T, U, X), gives 'source_semantics_unestablished' with the rule 'native_count_range_unestablished': "
         "the program's source does not say what its narrowing gives there. Neither 'undetermined' nor that "
         'falls back to an alphabet. Counts that are not 26 non-negative true ints raise ValueError.\n'
         "The fact travels. One 'input_decoding' record (the occurrence's id and digest, the format, the "
         'basis, the flag, the effective alphabet, the whole scan, the reader and end states) is kept on the '
         'result and copied onto every row record. Later steps read it back through '
         'effective_hmmer_alignment_alphabet, which gives the alphabet and its basis, or says why it is '
         "missing ('alphabet_missing' when there was no flag and no record, 'alphabet_undetermined', "
         "'alphabet_source_semantics_unestablished'), or 'incompatible' with 'input_decoding_invalid' when "
         'the record fails its check; the calculators report that code and never choose an alphabet. The '
         "program's output is read in the input's alphabet and not by a new guess: "
         "read_hmmer_alignment_output takes the input's record, carries 'source_alphabet' with the input's "
         'occurrence id and digest, and reads only output bytes bound to their own occurrence; a format '
         "other than Stockholm or Pfam with no such alphabet is reported 'alignment_decoding_unavailable' "
         'and not read.\n'
         'The audit. Because the scan is kept as counts and checkpoints, a saved copy can be checked where '
         "the bytes are gone: alphabet_probe_valid recomputes every checkpoint's answer with the same "
         'classifier and refuses a saved state, alphabet or rule it would not give; it holds the checkpoints '
         "to the program's moments (the three thresholds in order, each strictly passed, the end-of-file one "
         "last and at the scan's end, which repeats the last threshold's line and counts when that was "
         "passed on the file's last line: the scan asks again at the end even then), the counts to sums that "
         "only grow and end at the final counts, every earlier answer to 'undetermined', and each stop to "
         'its evidence (an unestablished byte is one byte from 128 to 255 after the last checkpoint; an '
         "unestablished count either names a total past the program's integer on the scan's last line, or "
         'follows a checkpoint whose own answer was unestablished and names the first narrowed letter past '
         "32 bits, in the classifier's order). With no checkpoint, an 'eof' stop is valid only for Clustal "
         "or PHYLIP with nothing counted. Given the file's size it also checks the scan fits it. It cannot "
         'prove what bytes were scanned: a histogram cannot; that check is the batch check against the '
         "bytes. So keep the answer a function of the counts alone and keep the rule's name with it; both "
         'make a saved scan checkable.\n'
         "Circumstance: a fact with two sources, where the program's guess may fail in a way that is not an "
         'error, where every reader and calculator downstream must not make its own guess, and where '
         'agreement with the program matters because a different alphabet would silently change every later '
         'number. With one source a plain field is enough.\n'
         'Fixed numbers: the thresholds 500, 5000 and 50000, the ten-letter minimum, the 2000-letter bound, '
         "the 2 per cent tolerance, the letter lists and the 32- and 64-bit ranges are the outside program's "
         'own, copied so as to agree with it; they decide when the program is willing to answer, and no '
         "Episode's decision turns on them. An Episode with its own view of the alphabet gives the flag and "
         'the guess is not made.',
 'shows': 'from function_library.readers.hmmer_alignment_input_alphabet import '
          'classify_easel_alphabet_counts, infer_hmmer_alignment_alphabet\n'
          'from function_library.readers.hmmer_alignment_input_validation import alphabet_probe_valid\n'
          '\n'
          "content = b'>s\\n' + b'ACGT' * 200 + b'\\n'\n"
          "probe = infer_hmmer_alignment_alphabet(content, declared_format='afa')\n"
          "assert (probe['state'], probe['alphabet'], probe['stopped_at']) == ('determined', 'DNA', "
          "'checkpoint')\n"
          "point = probe['checkpoints'][0]\n"
          "assert (point['threshold'], point['rule']) == (500, 'dna_canonical_fraction')\n"
          "assert classify_easel_alphabet_counts(point['counts_az'])['alphabet'] == point['alphabet']\n"
          "assert alphabet_probe_valid(probe, declared_format='afa', source_size_bytes=len(content))\n"
          "assert not alphabet_probe_valid({**probe, 'alphabet': 'RNA'}, declared_format='afa')\n"
          "small = infer_hmmer_alignment_alphabet(b'>s\\nACGT\\n', declared_format='afa')\n"
          "assert (small['state'], small['alphabet'], small['stopped_at'], small['checkpoints'][0]['rule']) "
          "== ('undetermined', None, 'eof', 'short_sample')\n"
          "odd = infer_hmmer_alignment_alphabet(b'>s\\n' + b'ACGT' * 200 + b'\\xc3\\xa9\\n', "
          "declared_format='afa')\n"
          "assert (odd['state'], odd['alphabet'], odd['diagnostics'][0]['details']['expected']) == "
          "('source_semantics_unestablished', None, 'ascii_ctype')\n"
          "print('a scan, its answers recomputed, and two ways of having no alphabet')\n",
 'runs': 'python',
 'with': ('classify_easel_alphabet_counts',),
 'seen_in': (('readers/hmmer_alignment_input_alphabet.py',
              'infer_hmmer_alignment_alphabet: what counts in each format, the thresholds, the two stops '
              'without an answer; _checkpoint asks and records; classify_easel_alphabet_counts: the ordered '
              "rules and the guard on the program's integer ranges"),
             ('readers/hmmer_alignment_input_validation.py',
              'alphabet_probe_valid recomputes each checkpoint with the classifier and holds the scan to its '
              'own rules; input_decoding_local_valid holds the basis: one flag and no scan, or no flag and a '
              'scan whose answer is the effective alphabet'),
             ('readers/hmmer_alignment_preparation_data.py',
              "read_hmmer_alignment_input decides flag or scan and keeps the 'input_decoding' record on the "
              "result and every row; read_hmmer_alignment_output takes the input's alphabet; "
              'effective_hmmer_alignment_alphabet reads the record back for later steps'),
             ('readers/hmmer_alignment_input_types.py',
              'the scan walks the same byte-addressed lines, so its end is always a line boundary, and its '
              'diagnostics are the one closed form'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              'the calculators take the alphabet from effective_hmmer_alignment_alphabet and report its '
              'issue code when it is missing or incompatible; a missing alphabet stops only the steps that '
              "need it: the map taken from a hand-made RF line ('--hand') is still made"),
             ('tools/native_hmmer_preparation_driver.py',
              "the driver passes the job's alphabet flag, stops on 'input_identity_mismatch', and checks the "
              'decoding record before use')),
 'leads_to': (('readers/lessons/hmmer_alignment_input_fasta/decode_native_fasta_alignment/a_reader_binds_the_bytes_picks_the_grammar_and_the_alphabet_and_checks_the_decoder_s_envelope_before_use.py',
               'The path in which the alphabet is chosen once, before any grammar is read, and handed to the '
               'decoder of the declared grammar.'),
              ('readers/lessons/hmmer_alignment_preparation_data/alimask_map_context_valid/a_fact_the_bytes_in_hand_cannot_settle_is_carried_as_a_closed_operand_and_checked_where_it_is_received_never_found_again.py',
               'How later steps read the alphabet back through one function that says why it is missing when '
               "it is, and how the program's output is read in the input's alphabet."),
              ('readers/lessons/hmmer_alignment_input_validation/input_decoding_valid/saved_facts_are_checked_by_closed_validators_in_layers_from_the_bytes_up_to_the_whole_sheet_and_newer_facts_stay_optional.py',
               'The layers of checks the saved scan sits in, from the decoded bytes up to the whole saved '
               'sheet.'))}
