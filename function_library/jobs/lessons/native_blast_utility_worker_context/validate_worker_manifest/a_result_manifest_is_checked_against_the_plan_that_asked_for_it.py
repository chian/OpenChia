LESSON = {'topic': 'Checking what a process says it produced against the plan it was given: outputs by task, no '
          'failure dropped',
 'use_when': 'a process reports which files it produced and which failures it met, and the receiver must '
             'find that report consistent with what was asked and with what was already known to have failed',
 'files': ('task.py',),
 'says': 'The manifest validator first validates the plan again, then demands the exact manifest fields for '
         "the plan's variant, the manifest's task equal to the plan's, and plan_sha256 equal to the digest "
         'of the plan. Outputs are by role with fixed filenames, a 64-hex sha256 and a size of at least '
         'zero. What may be produced depends on the task and on whether the result can be read from what was '
         'captured (a VDB utility needs both streams; a preparation that makes a prepared-database set can '
         'always be read, another needs its standard output; a database build needs every input; an '
         'integrity check needs both streams; the others need standard output): when it cannot, a parsing '
         'task must produce no output at all; when it can and the manifest says completed, the required '
         'outputs are present (the projection for a saved-data task; the result, and for a database builder '
         "the prepared database too; a prepared manifest only with both). Every failure the plan's context "
         "already held must be among the manifest's failures: a process cannot make a known failure "
         'disappear. For a VDB utility the manifest carries the context authentication, which must prove the '
         'context against the capture (parsing task) or its shape (saved-data task); a result needs the '
         'proof, a completed parsing run needs a result, and a completed saved-data run must carry the proof '
         'its plan carried.',
 'seen_in': [('tools/native_blast_vdb_utility_context.py',
              'qualify_vdb_utility_context and the authentication of a context call this module')],
 'leads_to': (('jobs/lessons/native_blast_utility_worker_context/validate_worker_plan/a_saved_plan_is_closed_and_its_context_is_recomputed_never_trusted.py',
               'the plan the manifest answers to, itself closed and its context recomputed from the capture'),
              ('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/pathway_from_the_isolated_run_to_a_checked_context_plan_and_manifest.py',
               'the whole path in which this check comes last, from the isolated run to the manifest'),
              ('jobs/lessons/native_blast_result_worker/run/grade_captured_output_in_its_own_bounded_process_from_one_saved_plan_and_keep_every_failure_beside_the_numbers.py',
               'a grading process of another kind that also answers in files with a short manifest and keeps '
               'every failure beside the numbers'))}
