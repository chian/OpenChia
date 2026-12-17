LESSON = {'topic': 'One attempt of an outside search program, from the reservation to the graded facts: what each '
          'step needs from the one before',
 'use_when': 'an outside program is run once, its files are kept complete, and numbers are later graded from '
             'them, with each step separate so that none can start, repeat or regrade the others',
 'files': ('task.py',),
 'says': 'The path has six steps, each reading only what the one before kept. (1) prepare_local_blast '
         'reserves the attempt: plan, invoke record and handle, nothing started (selection and dispatch are '
         "the Episode's and the lifecycle's). (2) The lifecycle starts the handle's command, which runs the "
         'driver on the plan. (3) The driver stages the exact operands, invokes one subprocess, retains '
         'complete files and seals a manifest (the bundle); it has no model, retry, polling or resource '
         'choice, and an attempt it finds unsealed is never run again. (4) Acquisition takes complete '
         'custody of the attempt without executing anything, after local_blast_plan has qualified the '
         'reservation; a failed command may still have a complete capture of its partial output. (5) '
         'prepare_native_blast_grading checks the bundle and the captured files against each other, copies '
         'the captured files into scratch, takes snapshots of the records the operands were bound to, writes '
         'the grading plan and runs the grading process under the local job policy; asking again with the '
         'same request returns the saved result, while the same directory with another request is refused. '
         '(6) The grading process (run) writes the complete sheet, scores and rows and the selected rows; '
         'when it ends, prepare_native_blast_grading reads its manifest, keeps the files as artifacts and '
         "keeps the graded source under the Episode's custody. The publishing step "
         '(publish_selected_native_blast_rows) then reads only those kept rows, checks them against the kept '
         'source and publishes the selected ones. What is missing from the captured custody or went wrong in '
         'the grading process is reported as a failure with a stage and a code; a reservation, bundle or '
         'retained record that conflicts with what is expected raises a code instead.',
 'seen_in': (('jobs/native_blast_local.py', 'steps 1 and 4: prepare_local_blast and local_blast_plan'),
             ('jobs/sequence_homology_evidence_native_lifecycle.py',
              'step 2: prepare_job, start_prepared, status, collect'),
             ('tools/native_blast_driver.py', 'step 3: run_native_blast seals the bundle'),
             ('acquisition/native_blast_acquisition.py',
              'step 4: complete custody of the attempt, no execution'),
             ('records/native_blast_result_publication.py',
              'steps 5 and 6: prepare_native_blast_grading starts the process and keeps its files; '
              'publish_selected_native_blast_rows publishes'),
             ('jobs/native_blast_result_*.py', 'step 6: run grades the captured files')),
 'leads_to': (('jobs/lessons/native_blast_local/prepare_local_blast/run_an_outside_program_at_most_once_record_before_seal_after_and_never_rerun_what_is_uncertain.py',
               'steps one and three: the reservation that starts nothing, and the program that runs the '
               'command once and seals its bundle, never running an unsealed attempt again'),
              ('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'step two: how the lifecycle reserves the job in full, dispatches it once under limits read '
               'back from the kernel, and collects it'),
              ('acquisition/lessons/native_blast_acquisition/capture_local_bundle/custody_of_a_finished_run_is_taken_once_into_the_store_and_every_later_reading_is_a_check_of_what_was_kept.py',
               "step four: custody of the attempt taken once into the store, a failed run's partial output "
               'kept without passing for the sealed result'),
              ('jobs/lessons/native_blast_result_worker/run/grade_captured_output_in_its_own_bounded_process_from_one_saved_plan_and_keep_every_failure_beside_the_numbers.py',
               'steps five and six: the grading process started from one saved plan, answering in files and '
               'keeping every failure beside the numbers'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'the publishing step: the kept rows chosen again and compared, and each claimed sequence '
               'hashed again before anything is published'))}
