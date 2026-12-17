LESSON = {'topic': 'Preparing a database: what can be known before launch is settled in code first (the input counted '
          'and refused as the native program would, the product named by a digest of the input, the kind and '
          'every option), and the build is established only by checks that can succeed, each a comparison '
          'with those counts',
 'use_when': 'building a database or other prepared data from a file an Episode holds, with an outside '
             'program, when a bad input should fail at once with a named reason, asking again for the same '
             'thing must find the same product and earn nothing twice, and success must be shown by facts '
             'rather than by a checker that may be unreliable',
 'files': ('task.py', 'credit.py'),
 'with': ('describe_fasta',),
 'says': 'Before anything is launched, compile_preparation settles three things in code, and everything '
         'later is a comparison with them.\n'
         '1. The input is counted from its bytes and refused as the native program would refuse it. '
         "describe_fasta(data, molecule=, parse_seqids=) takes bytes (not text) and returns {'records', "
         "'residues'}, or raises a blast_preparation_ code: the input is not bytes or the molecule is "
         'unknown; a header with no sequence before the next; a header with no identifier; a sequence line '
         "before any header, or a character outside the molecule's letters (protein: letters, '*' and '-'; "
         "nucleotide: letters and '-'); no complete record; and a repeated identifier (the first word of the "
         'header), but only when parse_seqids is true, since only then does the native program read '
         'identifiers. Blank lines are skipped and residues are the lengths of the stripped sequence lines. '
         'It looks at letters, not at which letters are real amino acids or bases: the native program has '
         "the last word there, and its refusal shows as a failed step. The counts go into the plan's input "
         "beside the input's sha256 and size, and are used three times: the program staged with the job "
         'counts the staged file again and refuses to run any step (exit 2, no receipt) if its size, digest '
         'or counts differ from the plan (its own count is looser, header lines and stripped line lengths, '
         'so it agrees on any input describe_fasta accepted); the receipt reader compares the native '
         "summary's sequence and letter counts with them; and for a mask it holds the masked residues to "
         'them (the masked fraction is masked residues over these residues, and a masked FASTA must keep the '
         'same record and residue counts).\n'
         '2. The product is named by what it is. The key is the first 24 hexadecimal characters of a digest '
         "of the kind, the sha256 of the input's bytes and the options: for a database build exactly the "
         'molecule, parse_seqids, hash_index and db_version; for masking every field of the commission but '
         'input_ref. The input enters by its digest, not by the reference that names it, so the same FASTA '
         'stored under two references is the same product, and a changed option is another product. For a '
         'database the key is also its title (makeblastdb -title), so no name is chosen and the commission '
         'holds no free text. The prepared-data row is keyed by it (records/prepared_data.py) and the credit '
         'counts distinct usable keys the parent did not already hold, so a repeated or resumed request '
         'writes the same row and is not paid twice. Such a name is complete only when what may be asked for '
         "is a closed set of values: the program's version and the resource it ran on are not in the key "
         "(the plan records the executable's digest and the row names the resource), so where a product "
         'depends on them the name must carry them too.\n'
         '3. The steps are chosen so that each can succeed. A database build is makeblastdb, then blastdbcmd '
         '-info, whose summary gives the sequence and letter counts. There is no blastdbcheck step: in the '
         'bundled BLAST+ it reports a caught exception for every valid database, of either database version, '
         'with or without -parse_seqids, so the step could never succeed and every build would fail. The '
         'build is established by three facts the receipt reader checks together: every step returned 0, the '
         "summary's counts equal the counts taken in 1, and every file of the database is there with the "
         "same size in the receipt and in the resource's listing. A masking plan has one step, judged by its "
         'output against the same counts. The point for any outside program: put the evidence of success in '
         'what can be counted against what was supplied, and leave out a check shown to fail on good output '
         'rather than keep it and teach the Episode to ignore it. (blastdbcheck stays available as its own '
         'utility operation, in native_blast_utility_contracts.)\n'
         "Fixed numbers: 24 only shortens the key's label; the letter sets and exit 2 are the input's format "
         "and the staged program's refusal; no decision of an Episode turns on any of them. Nothing about "
         "duration is guessed: the only estimates returned are the input's bytes, records and residues, "
         'because those are known.',
 'shows': 'from function_library.forms.blast_preparation_job import compile_preparation, describe_fasta\n'
          '\n'
          "fasta = b'>a x\\nMKV\\nLL\\n>b\\nMKL\\n'\n"
          "assert describe_fasta(fasta, molecule='protein', parse_seqids=True) == {'records': 2, 'residues': "
          '8}\n'
          'try:\n'
          "    describe_fasta(b'>a\\nMK\\n>a\\nMK\\n', molecule='protein', parse_seqids=True)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_preparation_fasta_repeated_identifier'\n"
          "assert describe_fasta(b'>a\\nMK\\n>a\\nMK\\n', molecule='protein', parse_seqids=False) == "
          "{'records': 2, 'residues': 4}\n"
          '\n'
          "software = {'makeblastdb': {'executable': '/usr/bin/makeblastdb', 'sha256': 'a' * 64, "
          "'engine_version': None},\n"
          "            'blastdbcmd': {'executable': '/usr/bin/blastdbcmd', 'sha256': 'b' * 64, "
          "'engine_version': None}}\n"
          "fields = {'kind': 'database_build', 'molecule': 'protein', 'input_ref': 'ref-1', 'parse_seqids': "
          'True,\n'
          "          'hash_index': False, 'db_version': 5}\n"
          'build = lambda **change: compile_preparation({**fields, **change}, input_bytes=fasta, '
          'software=software,\n'
          "                                              python='/usr/bin/python3')\n"
          'first = build()\n'
          "assert first['plan']['input']['records'] == 2 and first['plan']['input']['residues'] == 8\n"
          "assert [step['name'] for step in first['plan']['steps']] == ['build', 'info']\n"
          "assert first['plan']['steps'][0]['argv'][-2:] == ['-title', first['key']]\n"
          "assert build(input_ref='ref-2')['key'] == first['key']\n"
          "assert build(db_version=4)['key'] != first['key']",
 'runs': 'python',
 'seen_in': (('forms/blast_preparation_job.py',
              'describe_fasta counts and refuses the input; compile_preparation records the counts in the '
              "plan's input, computes the key and writes it as the title, and builds the two steps of a "
              'database (the comment there says why there is no blastdbcheck step)'),
             ('tools/blast_preparation_driver.py',
              'main recounts the staged input with count_fasta and returns 2, running no step, when size, '
              'digest or counts differ from the plan; the INFO pattern reads the summary'),
             ('readers/blast_preparation_receipt.py',
              'evaluate holds the summary counts, the files and the mask to the counts recorded in the plan'),
             ('jobs/blast_preparation_run.py',
              'preparation_problems runs the check of the input before launch; establish_prepared writes the '
              "row under the plan's key"),
             ('records/prepared_data.py',
              'PREPARED_DATA is keyed by data_key; prepared_credit counts distinct usable keys not already '
              'held'),
             ('tools/all_vs_all_run.py',
              'a later search uses the database only when the preparation reports usable')),
 'leads_to': (('readers/lessons/blast_preparation_receipt/evaluate/judge_a_job_run_elsewhere_from_its_receipt_counts_equal_the_input_and_every_file_is_there.py',
               'how the three facts are checked for a database and for a mask, the layouts a complete '
               'database may have (the single set, or an alias with numbered volumes), and how a failed '
               'product is kept apart from an unfinished one'),
              ('readers/lessons/blast_preparation_receipt/evaluate/from_plan_to_returned_failure_code.py',
               'the whole path from this plan to the receipt, the judgement, the record and what reaches the '
               'parent'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'the credit the key makes possible: one unit for each distinct usable product'),
              ('forms/lessons/sequence_homology_evidence_native_blast_standard_database_contracts/validate_standard_prepared_blast_database_manifest/a_prepared_database_is_used_through_a_manifest_of_its_files_checked_against_itself_and_the_forms_differ_in_the_kinds_they_admit.py',
               'how a later search job names a database prepared earlier, by a manifest of its files and of '
               'how it was made, and what it may rely on'))}
