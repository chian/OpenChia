LESSON = {'topic': 'A reader of an untrusted file, or a heavy calculation, of our own runs as a protected job and '
          'says by its exit status and one small output file whether its input was bad',
 'use_when': 'parsing a file that may be malformed or huge (a workbook, an archive), or running a '
             'calculation that may be slow or need much memory (a pairwise alignment), where the work must '
             "be held to the caller's memory and disk limits away from the process that holds the records, "
             'and the Episode must learn whether the input was refused, the work ran out of memory, or it '
             'succeeded',
 'files': ('task.py',),
 'says': 'Put the work in a small program of its own and run it through run_local_job like any outside '
         "program: the caller's memory and scratch limits, the verified cgroup and the typed resource "
         'failures then apply to it, and a parse or calculation that goes wrong is bounded and cannot touch '
         "the caller's process. The program holds no record store: it takes a request file and an output "
         'path and works only on what the request carries. It writes its answer as JSON (NaN and infinity '
         "refused) and exits 0; a bad input it writes as a code with the exception's type and exits 2; "
         'anything else is not caught, and the process ends with another code and no output file. The caller '
         'reads the return code first and the output file after.\n'
         '\n'
         'The reader (the two spreadsheet copies are the same apart from which reader they import). The '
         "request names the file, an operation ('sheets' or 'rows') and its arguments; read_workbook is "
         "given the job's directory as its scratch (for 'rows' it keeps a shared-strings database there, so "
         'that data is counted by the scratch watch). A ValueError, a missing key, a file that is not a zip '
         "or XML that does not parse is written as xlsx_source_or_selection_invalid with the exception's "
         "type and text, exit 2. The tool raises that code with the operation, the selection and the job's "
         'metadata, raises xlsx_native_output_unavailable when no output exists, and on success reports that '
         'no biological interpretation was made.\n'
         '\n'
         'The adjustment for a calculation (jobs/sequence_w*.py). The operation is looked up by name in a '
         'table written in the code (align_pair), so a request reaches no other function, and the '
         'calculation is imported only after the request is read. Two failures are told apart by exit '
         'status: a ValueError is the calculation refusing its input (its own text as the code, exit 2); a '
         'MemoryError is native_memory_allocation_failed (exit 3). The sequence tools read status 2 with a '
         'ValueError file as a refusal of the input and pass its code on; any other nonzero status is a '
         'failure of the local run, with standard error kept, and status 3 with a MemoryError file adds the '
         'memory mark to that failure; a missing output after status 0 is a failure too. They await it '
         'through run_local_job_async with the folder of earlier results as its directory, so the scratch '
         'watch counts the whole staged operation, and delete the request and logs afterwards, and the '
         'output when it did not succeed. Take this adjustment when the work can fail by its input and by '
         'its size and the Episode should act differently on each; a reader whose only expected failure is a '
         'bad file needs only exit 2.\n'
         '\n'
         'Either program makes no follow-up decision, retries nothing and substitutes nothing: the limits '
         "belong to the caller's policy, and what to do after a failure is the Episode's. Fixed numbers: the "
         "exit statuses 2 and 3 are the program's own signals to its caller; no decision of an Episode turns "
         'on them.',
 'seen_in': (('jobs/sequence_homology_evidence_spreadsheet_w*.py',
              'main: the reader, its one typed failure and exit 2'),
             ('jobs/evolutionary_history_evidence_spreadsheet_w*.py',
              'the same program, importing the reader of its own copy'),
             ('jobs/sequence_w*.py',
              'the calculation: a table of operations by name, exit 2 for a refused input and 3 for memory'),
             ('tools/*_evidence_spreadsheet_tools.py',
              'xlsx_native writes the request, runs the reader through run_local_job and turns its output or '
              "failure into the tool's result"),
             ('tools/sequence_homology_evidence_tools.py',
              "writes the calculation's request, awaits it under the local job policy, and reads its exit "
              'status and output'),
             ('calculations/sequence_ops.py', 'align_pair: the calculation the table names')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_local_jobs/run_local_job/a_step_with_no_wait_blocks_and_one_with_a_real_wait_is_handed_off_through_the_same_job.py',
               'the call that runs these programs, and when a step waits for its job'),
              ('tools/lessons/evolutionary_history_evidence_spreadsheet_tools/xlsx_native/reading_a_workbook_in_a_limited_process_that_can_be_cancelled.py',
               "how the tool writes the reader's request, runs it, and turns its answer or its failure code "
               'into what it gives back'),
              ('calculations/lessons/sequence_ops/align_pair/a_sequence_measurement_carries_the_terms_it_was_made_under_marks_what_it_could_not_measure_and_leaves_the_meaning_to_the_episode.py',
               'what the calculation run this way gives back'))}
