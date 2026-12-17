LESSON = {'topic': 'From an isolated run of a utility to the facts a later step may rely on: receipt, bundle, '
          'qualified context, plan and manifest check one another',
 'use_when': 'a program is run isolated, its outcome and files are kept, and several later steps (parse the '
             'original, project saved data, authenticate) must each rely on facts that cannot disagree',
 'files': ('task.py',),
 'says': 'The records are checked against each other at four places, so none is a source of facts alone. (1) '
         'The run (run_vdb_offline_once) writes a receipt: the command compiled from the job, file '
         "identities before and after, the wrapper's status. (2) The bundle check of the utility's job "
         "validates that receipt, requires the bundle's started and return code to equal "
         'vdb_offline_native_outcome of it, and requires the offline failures of the bundle to equal the '
         "receipt's. (3) qualified_utility_context rebuilds from the capture of the sealed bundle the "
         'occurrences, the outcome, the failures and the bindings, reading no path; for a VDB utility '
         'qualify_vdb_utility_context completes it. (4) The plan of a parsing task for the grading process '
         'carries a context and the capture, and the plan validator accepts it only if the context equals '
         "the rebuilt one; the manifest validator accepts the process's answer only if it matches the plan's "
         'task, digest, known failures and output rules, and, for a VDB utility, carries the authentication '
         'of the context. A designer copying the idea keeps this shape: each step produces one closed '
         'record, and the next step re-derives what it needs from the earlier record instead of reading the '
         "previous step's output.",
 'seen_in': (('jobs/native_blast_vdb_utility_execution.py', 'step 1: the receipt and the confirmed outcome'),
             ('forms/native_blast_utility_contracts.py',
              'step 2: the bundle check that cross-checks the receipt'),
             ('forms/native_blast_utility_capture_contracts.py', 'the capture the rebuild starts from'),
             ('tools/native_blast_vdb_utility_context.py',
              'step 3: qualify_vdb_utility_context; step 4: the authentication of the context'),
             ('jobs/native_blast_utility_*context.py',
              'steps 3 and 4: the rebuild, the plan check and the manifest check')),
 'leads_to': (('jobs/lessons/native_blast_vdb_utility_execution/run_vdb_offline_once/an_isolated_run_sees_only_the_files_selected_and_the_programs_outcome_is_claimed_only_where_the_wrapper_confirms_it.py',
               'step one: the isolated run, the receipt it writes, and the outcome claimed only where the '
               'wrapper confirms it'),
              ('jobs/lessons/native_blast_vdb_utility_execution/validate_vdb_offline_receipt/a_receipt_is_valid_only_if_recomputing_it_from_the_job_gives_the_same.py',
               'how the receipt is checked by recomputing what it must say from the job, which step two '
               'relies on'),
              ('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/rebuild_the_facts_of_a_finished_job_from_its_sealed_record_alone.py',
               'step three: every fact of the finished job rebuilt from the capture of the sealed bundle, '
               'reading no path'),
              ('jobs/lessons/native_blast_utility_worker_context/validate_worker_plan/a_saved_plan_is_closed_and_its_context_is_recomputed_never_trusted.py',
               'step four: the plan of the grading process, whose context must equal the rebuilt one'),
              ('jobs/lessons/native_blast_utility_worker_context/validate_worker_manifest/a_result_manifest_is_checked_against_the_plan_that_asked_for_it.py',
               "the other half of step four: the process's answer checked against the plan's task, digest, "
               'known failures and outputs'))}
