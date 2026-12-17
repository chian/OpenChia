LESSON = {'topic': 'Binding a measured row to the record it stands for only by what the input bytes show, never by a '
          'matching name, and keeping what a caller supplied about the inputs apart from what the bytes say',
 'use_when': 'a row of numbers from an outside program is to count for a record the parent holds, the '
             'program may print a segment, a consensus, a translation or a reverse strand that is not the '
             'bytes supplied, and a description of the inputs written by someone else (a request, a '
             'declaration of completeness) sits beside the data and must never change what the numbers mean',
 'files': ('task.py',),
 'says': 'The point: a row is attached to an input only where the original input bytes prove it: the '
         'interval the row reports, cut from the input sequence, equals the segment the program printed. A '
         'name that matches is not proof. Where the proof fails the number is kept, unattached or marked '
         'invalid, with a coded failure; a link is never guessed. In the same way the input files themselves '
         'decide what the numbers are computed from, and a description someone supplied is kept, compared '
         'and its conflicts reported, never allowed to override them.\n'
         '\n'
         'Both grading processes check the printed segment against the bytes of the inputs they were '
         'handed:\n'
         '- the paired sequence search (_traceback_intervals) checks both sides of each segment: the '
         'interval must lie inside the interval the request selected; the residues are cut from the operand, '
         "reverse-complemented when the alignment runs backward, translated with the request's genetic code "
         'when that side is translated, U and T taken as one for plain nucleotides, and compared with the '
         'printed residues without gaps. A mismatch is a binding failure on that row, which is kept and '
         'marked invalid.\n'
         "- the profile searches (_operands) check the side that holds the sequence. The row's record is "
         'found among the valid parsed records, the query by name, accession and occurrence ordinal (the '
         'ordinal follows the native query stream) and the target by name and accession, each only if '
         'exactly one fits; the subject is the target for a search of a sequence database and the query for '
         'the programs that scan a profile database. The interval is cut from the original sequence, '
         'reverse-complemented on the minus strand, U and T taken as one for nucleotides, and compared with '
         'the printed letters without gaps, in upper case; an interval past the end, a subject with no '
         'sequence or a row with no interval is not valid. A row that carries no printed segment is checked '
         'only for its interval against the length of the record found. For the first round of the iterative '
         'protein search, when no bound record of the sequence database gives the target, the subject is the '
         'query on the model axis, and the row is valid only when its own quantities say an actual sequence '
         "correspondence exists, because a learned model's consensus never proves a segment of the original "
         'query. For the alignment program nothing printed can be compared, and the sequence is attached '
         "only where the alignment's own mapping of the row is unique (and, for a sequence inherited from an "
         'earlier alignment, its join was verified). When a record is found but the check fails, the row is '
         'still written with its measurements, its subject and interval empty, and the diagnostic '
         'native_hmmer_native_sequence_correspondence_invalid; a row whose record is not found is written '
         'unbound; an error while associating gives empty operands and '
         'native_hmmer_operand_association_failed instead of ending the grading.\n'
         '\n'
         'What differs is how the input is tied to the record the parent holds in its store, which neither '
         'process may read.\n'
         '- The paired search takes snapshots beforehand: its caller reads each bound record (record type, '
         'length, molecule, sha256 of the sequence, accession, or the error that stopped the reading) and '
         'puts the snapshots in the plan. The process finds the one captured FASTA of each operand role '
         "(anything but exactly one is an inputs failure), parses it as the molecule the program's units "
         'imply (protein for amino-acid units; DNA or RNA as the snapshot says for nucleotide units), '
         'refuses symbols that molecule does not allow or a selected interval outside the sequence, and '
         'requires the binding to name the record read, to carry the reference only on the reference side '
         'and the subject only on the query side, and the snapshot to agree in length, molecule and sha256 '
         '(a reference must also be a reference record with that accession). A fault is a binding failure on '
         "that operand and grading goes on; the operand's row keeps the native id and title, the sequence "
         'and its digest, the selected interval and the binding.\n'
         '- The profile searches take no snapshots: a binding the bundle supplied is attached to the parsed '
         'record only when its native name and accession agree with it (otherwise '
         'native_hmmer_operand_binding_identity_mismatch, also when it names neither, and the operand is '
         'kept without the binding); the stored sequence is compared with the operand later, by the '
         'publishing step.\n'
         'With snapshots, a binding that does not hold is a failure of the grading itself, on the row; '
         'without them it is found when the row is published. Both publishing steps compare the bound '
         'operand with the stored sequence by length, molecule and hash before anything is published.\n'
         '\n'
         'Keeping the supplied description apart (the profile searches, which receive one): before grading, '
         'the captured inputs (sequences, profiles, alignments; compiled binary profile databases are not '
         'read as text) are parsed into records, each with its role, its ordinal in the file, its artifact '
         "reference, its alphabet (a profile's own as read; dna for the nucleotide programs and amino "
         'otherwise), the digest of its sequence and how many records of that name came before it; a record '
         'that does not parse as valid, and a file that cannot be read, each become a diagnostic while the '
         'other inputs are still read, and each declared binding must find exactly one parsed record. The '
         'description of the inputs the grader receives is rebuilt from these records, not taken from the '
         'supplied metadata, and the output and hit population are declared complete only when the program '
         "returned 0 and no failure is recorded: an acquisition's own declaration never overrides the "
         'outcome of the program. A supplied database or list of cutoffs of the wrong type is set aside with '
         'a diagnostic. A parsed record takes a supplied row only when exactly one supplied row names it (by '
         'name, and by accession when the row gives one); each supplied field the record also has is '
         'compared with the parsed value (alphabet protein equals amino, the origin words new and mapali '
         'equal newly aligned and inherited, sequences compare without case), and a difference is the '
         'diagnostic native_hmmer_supplied_metadata_conflict with the field, the ordinal, the supplied and '
         'the parsed value, while the parsed value stays. A field the record lacks is added as annotation, '
         'except sequence, length, kind, occurrence, origin, map and checksum, which only the bytes may '
         "give. Both processes keep the two sides together in the sheet's publication inputs: the paired "
         'search its parsed records beside the snapshots, the profile searches the supplied metadata beside '
         'the parsed records and the bindings.\n'
         '\n'
         'Use this wherever a result is attached to something the parent holds, or a description someone '
         'else wrote sits beside the data: the bytes of both sides prove the attachment, the data decides '
         'what the numbers are computed from, and what cannot be proven is kept unattached with its reason.\n'
         '\n'
         'Fixed numbers: none that take a decision from an Episode. The complement table is the IUPAC '
         'pairing; genetic code 1 is used when the request names none.',
 'seen_in': (('jobs/native_hmmer_result_*.py',
              '_input_records and _metadata_inputs: the inputs parsed from their bytes and the supplied '
              'description joined, compared and kept apart; run: _operands called for each selected row'),
             ('records/native_hmmer_*_values.py',
              '_operands, _match and _binding: the record found only when exactly one fits, the segment '
              'checked against the bytes, the supplied binding attached only when it agrees; _fasta, '
              '_profiles, _stockholm and _meta: the parsed records'),
             ('jobs/native_blast_result_*.py',
              '_input_records: the one FASTA per operand, the molecule, the binding and the snapshot checks; '
              'run: a failed traceback is a binding failure and the row is marked invalid'),
             ('records/native_blast_pairwise_*_values.py',
              "_traceback_intervals: both sides of each segment checked against the operands' bytes"),
             ('readers/native_blast_hsp_views.py',
              'native_blast_pairwise_hsp: the operands read again with the same _input_records and fresh '
              'snapshots when a stored hit is shown'),
             ('records/native_blast_result_publication.py',
              '_binding_snapshots: the snapshots taken from the store before the process runs; '
              '_validate_sequence: the check again before publishing'),
             ('records/native_hmmer_result_publication.py',
              '_validate_sequence_binding: the stored sequence compared with the operand by length, unit and '
              'hash before publishing'),
             ('readers/hmmalign_inputs.py', 'parse_hmmalign_stockholm: the reading of an alignment input'),
             ('forms/native_hmmer_contracts.py', 'the requested job whose supplied metadata is compared')),
 'leads_to': (('jobs/lessons/native_blast_result_worker/run/grade_captured_output_in_its_own_bounded_process_from_one_saved_plan_and_keep_every_failure_beside_the_numbers.py',
               'the grading process these checks run inside, started from one saved plan and keeping every '
               'failure beside the numbers'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'the later check, in both publishing steps, of a bound operand against the stored sequence, '
               'hashed again from the store'),
              ('records/lessons/native_hmmer_result_publication/publish_selected_native_hmmer_rows/a_fault_of_the_request_raises_and_a_fault_found_in_the_material_stays_with_the_part_that_depends_on_it.py',
               'what an unbound row and a row whose check failed become when published, each failure kept '
               'with its row'),
              ('records/lessons/read_mapping_values/parse_paf_line/a_row_an_outside_program_prints_is_kept_tied_to_its_place_and_its_input_proved_against_the_input_bytes_and_what_it_lacks_says_why.py',
               'the same proof against the input bytes for the rows of another kind of program'),
              ('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               "the three stages a profile search's output goes through, rows read from the text, a sheet "
               'joined to the supplied inputs and scores worked out from the sheet, and the sheet rebuilt '
               'for each query of a search'))}
