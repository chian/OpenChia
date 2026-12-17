LESSON = {'topic': 'Validating a receipt by recomputing what it should say from the job, and requiring a failure for '
          'every mismatch',
 'use_when': 'a record of an isolated run is read later, and nothing in it may be taken as true that the job '
             'and the rules of the run do not reproduce',
 'files': ('task.py',),
 'says': 'validate_vdb_offline_receipt(value, job=, attempt_directory=) demands the exact fields and types. '
         'When the receipt has a launcher argv it must equal compile_vdb_offline_argv of the job with that '
         'status descriptor; with none, the launcher return code and status records must be empty. The '
         'runtime files must be those the job selects, in order, with the expected identity equal to the '
         'selected one; a before or final identity that differs needs a runtime identity failure (or, for '
         'the launcher, a launcher failure) in the receipt, and a before identity that differs cannot '
         'coexist with an attempted run. Failures must be unique, each one of the six offline codes and '
         'equal to the shared producer failure of that code. The child pid and exit code must be exactly '
         'what the status records give (a single positive pid; a single integer exit code, else None), and a '
         'run whose pid or exit code is missing or whose return code differs needs a launcher, setup, exec '
         'or status failure to explain it. A changed final identity keeps the observed outcome, qualified by '
         'its own failure.',
 'seen_in': [('forms/native_blast_utility_contracts.py',
              'the job record, native_environment, database_file_selections and the bundle check that '
              'cross-checks the receipt'),
             ('jobs/native_*_files.py',
              '_confined_file, _absolute_directory and _regular_reader: files read only inside their root')],
 'leads_to': (('jobs/lessons/native_blast_vdb_utility_execution/run_vdb_offline_once/an_isolated_run_sees_only_the_files_selected_and_the_programs_outcome_is_claimed_only_where_the_wrapper_confirms_it.py',
               'how the receipt is made: the selection checked, the command built from the saved job, the '
               'files measured before and after, and the outcome claimed only where the wrapper confirms it'),
              ('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/pathway_from_the_isolated_run_to_a_checked_context_plan_and_manifest.py',
               'the path in which the receipt comes first and the check of the sealed record holds it to the '
               'receipt'),
              ('jobs/lessons/native_blast_local/local_blast_plan/derive_every_saved_part_of_an_attempt_again_before_relying_on_it.py',
               'the same rule for every saved part of an attempt: each derived again and compared before '
               'anything relies on it'))}
