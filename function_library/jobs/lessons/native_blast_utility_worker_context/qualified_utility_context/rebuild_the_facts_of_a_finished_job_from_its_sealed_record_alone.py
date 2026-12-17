LESSON = {'topic': 'Rebuilding what is known of a finished job (its files, its outcome, its databases) from the '
          'sealed record and the capture, reading no path',
 'use_when': "a later step must rely on a finished job's facts and may not trust a file just because it is "
             'on disk, so every fact is re-derived from the one record the job sealed and checked against '
             'the files kept',
 'files': ('task.py',),
 'says': 'qualified_utility_context(capture) reads no path. It requires a validated capture with its source '
         "reference, and the capture's bundle reference must equal 'artifact_' plus the sha256 of the "
         "bundle's encoded bytes. The files the job was meant to hold are derived from the plan and the "
         'bundle (the selected population), and every captured artifact must be one of them, an original '
         '(not a copy), equal on every field but its artifact reference; each gets an occurrence id derived '
         "from the bundle's identity and the file's direction, role, ordinal and original path (an input "
         "file's id is its input key; a preparation also takes the input key and database key into the "
         'digest, and a VDB utility derives its ids with its own function), and no id, no key and no '
         '(direction, role, ordinal) slot may repeat. For a preparation or a VDB utility the slots are '
         'numbered over the whole selected population, missing members included, so that a missing original '
         'does not give its staged copy ordinal zero. A captured failure must belong to a selected file that '
         'was not itself captured, must not be one that says the bundle itself is unusable, and a failure '
         'that says an input is not the original or its identity differs must carry the diagnostic artifact. '
         'A selected file with a recorded digest that is neither captured nor accounted for by a failure is '
         'an error, so nothing selected can be silently absent. The sealed record itself is added last as an '
         "occurrence (role preparation_receipt). The inventory is complete only when the job's own inventory "
         'is complete, no capture failed and every selected file was captured. By operation kind it then '
         'builds no database binding (a database build), one for the database a utility reads, one per '
         'database for a preparation, or the VDB context qualified by qualify_vdb_utility_context; a '
         "binding's inventory is complete only when the database's manifest is and all its files were "
         'captured. The result is checked by validate_context before it is returned.',
 'seen_in': [('tools/native_blast_vdb_utility_context.py',
              'qualify_vdb_utility_context and the authentication of a context call this module'),
             ('forms/native_blast_utility_capture_contracts.py',
              'the capture record it starts from and the selected files'),
             ('forms/native_blast_utility_contracts.py', 'the bundle and its failure codes'),
             ('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'the closed records it builds each fact with')],
 'leads_to': (('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/pathway_from_the_isolated_run_to_a_checked_context_plan_and_manifest.py',
               'the whole path this rebuild is the third step of, from the isolated run to the checked plan '
               'and manifest'),
              ('jobs/lessons/native_blast_utility_worker_context/validate_context/a_received_context_is_closed_and_every_reference_in_it_must_resolve.py',
               'the check the rebuilt context passes before it is returned, which a receiver makes again'),
              ('jobs/lessons/native_blast_utility_worker_context/captured_utility_observations/what_was_captured_without_claiming_what_the_database_is.py',
               'the variation for a caller that may say what the job did and left but must make no claim '
               'about the database'),
              ('jobs/lessons/native_blast_utility_worker_context/failure/how_a_job_ended_and_what_went_wrong_cross_as_closed_values_and_free_text_stays_beside_them.py',
               "how the producer's many failure codes are folded into the short closed list the rebuild "
               "returns, and how the job's end is named"))}
