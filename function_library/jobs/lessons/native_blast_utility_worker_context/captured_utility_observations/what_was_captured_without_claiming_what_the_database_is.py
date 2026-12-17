LESSON = {'topic': 'Observations of a finished job without any claim about the database it used',
 'use_when': 'only what was captured and how the job ended is wanted, and no statement of what a database is '
             'or contains may be made from it',
 'files': ('task.py',),
 'says': 'captured_utility_observations(capture) runs the same rebuild as qualified_utility_context but '
         'returns only the operation, the native outcome, the occurrences and the failures: no database '
         'binding and no qualified database metadata. Use it where a caller may state what the job did and '
         'what files it left, and must not say what the database is; use the qualified form when a binding '
         'is needed.',
 'seen_in': [('tools/native_blast_vdb_utility_context.py',
              'qualify_vdb_utility_context and the authentication of a context call this module')],
 'leads_to': (('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/rebuild_the_facts_of_a_finished_job_from_its_sealed_record_alone.py',
               'the rebuild this function runs, and every check it makes of the capture and the sealed '
               'record before anything is returned'),
              ('jobs/lessons/native_blast_utility_worker_context/failure/how_a_job_ended_and_what_went_wrong_cross_as_closed_values_and_free_text_stays_beside_them.py',
               'how the outcome and the failure rows it returns are folded into closed values, with unknown '
               'kept apart from failed'))}
