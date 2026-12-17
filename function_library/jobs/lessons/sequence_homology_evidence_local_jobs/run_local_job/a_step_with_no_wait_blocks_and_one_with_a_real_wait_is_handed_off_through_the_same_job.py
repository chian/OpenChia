LESSON = {'topic': 'A step with no wait of its own runs and blocks until it returns; one with a real wait is handed '
          'off; both are the same protected job',
 'use_when': 'wrapping an outside program (a text extraction, a format reader, an alignment, a mapping step, '
             "a long search) as a step of an Episode's go, and choosing whether the tool waits for it or "
             'launches it and returns a handle to be monitored',
 'files': ('task.py',),
 'with': ('LocalJobResult', 'run_local_job_async'),
 'says': 'A program that has no wait worth leaving should run and block everything else until it returns: '
         'setting it up detached and monitored would add a handle, a status and a later pick-up for nothing. '
         'A program that does have a wait (a search that takes long) is handed off and then monitored, so '
         'the launching Episode does not sit and its parent can choose what to do while it runs. The library '
         'gives both one job: run_local_job (through run_blocking) is start_job, wait_job and the cleanup in '
         'one call; start_job, or prepare_job and then start_prepared, with the handle kept is the detached '
         'form, read later with status and collect and released when done. The limits, the verification, the '
         'receipts and the typed failures are the same either way, because there is no other runner, so a '
         'tool can move from one form to the other without changing what is enforced or recorded.\n'
         '\n'
         "run_local_job returns a LocalJobResult: the command's return code, the paths (not the contents) of "
         'stdout and stderr, and the metadata of the run (the policy, how each limit was enforced, the '
         'cgroup values read back, the elapsed seconds and their measure, the scratch peak). A nonzero code '
         'is a value for the caller to read; a resource stop, a command that did not start, or a cancel '
         'raises. It also takes an input file, an environment, a cancel_event, a statistics context for the '
         "history of timings, and a thread count, which is only recorded (the CPU quota is the workflow's). "
         'The blocking form takes no event binding; a caller that wants events bound to its job calls '
         'start_job itself. run_local_job_async awaits it from async code without letting go of the process '
         'tree.\n'
         '\n'
         'In use: the PDF tools run each operation in a fresh temporary directory of its own (the scratch '
         'watch counts the whole directory, so a job needs one to itself), first the program with -v as one '
         'job, to record which version made the output, then the real command as a second job under the same '
         "policy, keeping both jobs' metadata. The spreadsheet tools run a reader of their own the same way, "
         'the sequence tools run a calculation, and the read-mapping phases run each command awaited; the '
         'one-query homology searches are the detached form.\n'
         '\n'
         'No number is fixed in these functions.',
 'seen_in': (('jobs/sequence_homology_evidence_local_jobs.py',
              'run_local_job and run_local_job_async; LocalJobResult'),
             ('jobs/evolutionary_history_evidence_local_jobs.py', 'the same code'),
             ('jobs/experimental_activity_evidence_local_jobs.py',
              'the same run_local_job and LocalJobResult; no run_local_job_async'),
             ('jobs/sequence_homology_evidence_native_lifecycle.py',
              'start_job, run_blocking and wait_job: the one start and the two ways of waiting on it'),
             ('tools/*_evidence_document_tools.py',
              'pdf_native: a version probe and then the work, each a blocking job under one policy, in a '
              'fresh directory'),
             ('tools/*_evidence_spreadsheet_tools.py',
              'xlsx_native: a reader of our own run as a blocking job'),
             ('readers/read_mapping.py', 'each mapping phase is awaited through run_local_job_async'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'the detached form, for searches that take long')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'the steps both forms go through, from the reservation to the three kinds of ending'),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/HomologyJobs/a_registry_of_slow_searches_that_episodes_share_by_reference.py',
               'the handed-off form built out: a registry that orders, stages and submits once, and lets '
               'other Episodes look at the job by reference'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'the same choice at the level of Episodes: a job answered in the call is one step of the go, '
               'one with a wait goes to a child that carries it across goes'))}
