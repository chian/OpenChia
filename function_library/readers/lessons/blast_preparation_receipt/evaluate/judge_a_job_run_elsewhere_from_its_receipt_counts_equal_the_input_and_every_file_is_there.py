LESSON = {'topic': 'Judge a job run elsewhere from its receipt of facts, in one place of ours: usable means counts '
          'that equal the input and every file of the product there, and failed is kept apart from not '
          'finished',
 'use_when': 'a job that builds something later steps rely on (a searchable database, a masked or converted '
             'copy of a set) runs on a resource where it cannot be watched, and you must say afterwards from '
             'its report whether the product holds what went in, without reopening the product, without '
             'reading a job that never finished as one that failed, and with one named reason for a product '
             'that cannot be used',
 'files': ('task.py', 'credit.py'),
 'says': 'evaluate(plan, plan_sha256, receipt, catalog, ended=) is the only place that decides whether a '
         "preparation's product is usable. It reads no file, runs no program and writes nothing: it is "
         'handed the plan the job ran, the digest of the plan bytes that were staged, the receipt the job '
         "wrote (None when it is absent or could not be read) and the route's listing of the job's directory "
         "([{'name', 'bytes'}]), and returns {'state', 'usable', 'failure_codes', 'facts', 'files'}. The "
         'program that ran on the resource decides nothing: it checks the staged input against the plan, '
         'runs the steps in order and writes one receipt of facts, last and atomically (what each step ran '
         'and returned, each produced file with its size and digest, the native summary, the masked residues '
         'counted from the output). It keeps to the standard library so that it runs unchanged on a cluster '
         'that holds none of our code, and the judging stays here.\n'
         '\n'
         'Every fact of usable is checked from the receipt and the listing, none is assumed, and each that '
         'fails adds one code:\n'
         '- the receipt names the plan that was run (receipt_plan_conflict) and says the input was verified '
         'against its digest (input_unverified);\n'
         '- every step of the plan ran and returned 0 (native_nonzero_exit when one returned nonzero; '
         'native_not_run when a step of the plan did not run or is missing from the receipt and no step '
         'returned nonzero; the steps after a failure are written as not run and add no code of their own, '
         'since the failure explains them);\n'
         '- two witnesses agree on every file: the receipt, written where the files are, and the listing, '
         'read through the route. A file the receipt names whose size the listing does not show, or shows '
         'differently, is listing_conflict, one code however many files differ. Only sizes are compared, '
         'because the listing holds no digest, and a file the listing shows that the receipt does not name '
         'is not looked at;\n'
         '- what the product must contain matches the input that the plan states with its record and residue '
         'counts.\n'
         'The checks of the plan, the input and the listing are always made; the checks of the product '
         '(below) are made only when every step ran and returned 0.\n'
         '\n'
         'What usable means for each kind the plan names. A database build (kind database_build): the native '
         'summary parsed (info_unparsed otherwise: a summary that ran but did not read is never a guess), '
         "its sequence and letter counts equal the input's records and residues (counts_mismatch), and the "
         'files of the database are all there (inventory_incomplete), in either layout of the native format: '
         'the single set, all three files for the molecule under the output prefix (protein phr, pin, psq; '
         'nucleotide nhr, nin, nsq), or the alias file (pal or nal) with at least one volume, each volume '
         'numbered with two digits and holding all three files. A volume missing a file, or an alias with no '
         'volume, is incomplete. The inventory is read from the files the receipt names, so a build that '
         'returned 0 but left files missing is inventory_incomplete. A mask (kind masking): the output is '
         "present (output_missing), the job's count of it parsed (mask_unparsed), the masked residues do not "
         "exceed the input's residues, and for a masked FASTA its record and residue counts equal the "
         "input's (mask_counts_conflict), because masking marks residues and must not add or drop any; an "
         'interval output carries no residue count, so only the first of these holds for it. The fraction '
         "masked (masked residues over the input's residues) is reported as a fact and not judged: no code "
         'for a mask that covers much or little.\n'
         '\n'
         'The measured facts come back beside the verdict (files_count, bytes_total; for a database '
         'inventory_complete, info_parsed, sequences, letters, counts_match; for a mask output_present, '
         'mask_parsed, masked_residues, masked_fraction), filled even when the product checks are skipped, '
         'so what a record or a report says is the measured fact and not only the verdict.\n'
         '\n'
         'Three states. usable: no code. incomplete: the receipt is missing and the job has not ended, or '
         'the only code is native_not_run. failed: anything else, including a job that ended and left no '
         'receipt (the program refused its plan or its input before running a step, and wrote none). Nothing '
         'is inferred from absence: a job still running or not yet observed says nothing about its product, '
         'so it is neither accepted nor condemned. In this library evaluate is reached only through '
         'establish_prepared, which passes ended=True: a launched job that has not ended is reported as it '
         'stands before the receipt is fetched, and a job run locally as one unit is judged after it ends. '
         'And this program writes every step of the plan into the receipt, run or not, so incomplete with a '
         'receipt is there for a receipt that stops short of the plan.\n'
         '\n'
         'The codes come back without repeats, in the fixed order of FAILURE_CODES, which runs from the '
         'receipt and the plan, through the input and the steps, to the product. The first of them is the '
         'single failure code that goes up when a unit fails (prepare_locally returns codes[0] as '
         "failure_code), and the parent's return form takes its choices from FAILURE_CODES itself, so a code "
         'added here is a code that form accepts; the whole list stays in the prepared-data record.\n'
         '\n'
         'Use the pattern whenever a transformation has an invariant that can be counted on both sides '
         '(records kept, residues kept, sequences indexed): count the input before launch and hold the '
         'counts in the plan, count the product where it is made, and let usable be the comparison, made in '
         'one function of yours rather than in the program that ran.\n'
         '\n'
         'Numbers: none is chosen here. Sizes and counts are compared for equality, the masked residues '
         "against the input's residues, and the extensions and two-digit volume numbers are the layout of "
         'the native database format, so no decision of an Episode turns on a value in this function.',
 'shows': 'from function_library.readers.blast_preparation_receipt import evaluate\n'
          "plan = {'kind': 'database_build', 'input': {'records': 12, 'residues': 3000},\n"
          "        'steps': [{'name': 'build'}, {'name': 'info'}],\n"
          "        'operation': {'molecule': 'protein', 'output_prefix': 'db/set'}}\n"
          "sizes = {'db/set.phr': 10, 'db/set.pin': 20, 'db/set.psq': 30}\n"
          "files = [{'name': name, 'bytes': size, 'sha256': 'x'} for name, size in sizes.items()]\n"
          "catalog = [{'name': name, 'bytes': size} for name, size in sizes.items()]\n"
          "steps = [{'name': 'build', 'ran': True, 'returncode': 0}, {'name': 'info', 'ran': True, "
          "'returncode': 0}]\n"
          "receipt = {'plan_sha256': 'abc', 'input_verified': True, 'steps': steps, 'files': files,\n"
          "           'info': {'sequences': 12, 'letters': 3000}}\n"
          "print(evaluate(plan, 'abc', receipt, catalog, ended=True)['state'])\n"
          "print(evaluate(plan, 'abc', None, [], ended=False)['state'])\n"
          "print(evaluate(plan, 'abc', None, [], ended=True)['state'])\n"
          "short = {**receipt, 'steps': [steps[0], {'name': 'info', 'ran': False, 'returncode': None}]}\n"
          "print(evaluate(plan, 'abc', short, catalog, ended=True)['state'])\n"
          "broke = {**receipt, 'steps': [{'name': 'build', 'ran': True, 'returncode': 1},\n"
          "                              {'name': 'info', 'ran': False, 'returncode': None}]}\n"
          "print(evaluate(plan, 'abc', broke, catalog[:2], ended=True)['failure_codes'])\n"
          "mask_plan = {'kind': 'masking', 'input': {'records': 2, 'residues': 100},\n"
          "             'steps': [{'name': 'mask'}],\n"
          "             'operation': {'output_name': 'masked.fa', 'output_format': 'fasta'}}\n"
          "mask_receipt = {'plan_sha256': 'abc', 'input_verified': True,\n"
          "                'files': [{'name': 'masked.fa', 'bytes': 120, 'sha256': 'x'}],\n"
          "                'steps': [{'name': 'mask', 'ran': True, 'returncode': 0}],\n"
          "                'mask': {'parsed': True, 'masked_residues': 25, 'records': 2, 'residues': 100}}\n"
          "listing = [{'name': 'masked.fa', 'bytes': 120}]\n"
          "done = evaluate(mask_plan, 'abc', mask_receipt, listing, ended=True)\n"
          "print(done['state'], done['facts']['masked_fraction'])\n"
          "mask_receipt['mask'] = {'parsed': True, 'masked_residues': 25, 'records': 2, 'residues': 99}\n"
          "print(evaluate(mask_plan, 'abc', mask_receipt, listing, ended=True)['failure_codes'])\n",
 'runs': 'python',
 'seen_in': (('readers/blast_preparation_receipt.py',
              'evaluate and FAILURE_CODES: the checks always made, the product checks held back until every '
              'step returned 0, the two kinds of product, the three states; _database_inventory: the two '
              'layouts of a complete database'),
             ('tools/blast_preparation_driver.py',
              'where the facts are made and nothing is decided: exit 2 and no receipt when the plan or input '
              'is refused, the steps after a failure written as not run, the native summary parsed, the '
              'inventory with sizes and digests, the masked residues counted from the output (the union of '
              'the intervals of each record, so an overlap counts once; or the lower-case letters and n, N, '
              'x, X of a masked FASTA)'),
             ('forms/blast_preparation_job.py',
              'the plan the receipt is judged against: the input with its digest and its record and residue '
              'counts, the kinds and the steps of each'),
             ('jobs/blast_preparation_run.py',
              'establish_prepared is the one call of evaluate, with ended=True; prepare_locally sends the '
              'first code up as failure_code'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/final_to_parent.py',
              "last_failure_code is a choice among FAILURE_CODES and the Episode's own codes")),
 'leads_to': (('readers/lessons/blast_preparation_receipt/evaluate/from_plan_to_returned_failure_code.py',
               'The whole path this judgement is one step of, from the compiled plan to the receipt, the '
               'record and the one failure code that reaches a parent.'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'What is done with the judgement: the record is written usable or not, and only a new usable '
               'record counts as progress.'),
              ('forms/lessons/blast_preparation_job/compile_preparation/only_checks_that_can_succeed_establish_a_built_database.py',
               "Why a database is established by the exit status, the summary's counts and the files "
               "present, and why the program's own integrity checker is left out as a step that could never "
               'succeed.'),
              ('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               "Where the input's record and residue counts that this judgement compares against are made, "
               'before the job is launched.'))}
