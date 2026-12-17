LESSON = {'topic': 'Checking the plan a grading process will be started from: two closed variants, and the context it '
          'carries recomputed from the capture',
 'use_when': 'a process is started from a saved plan that carries a context and files, and the plan must not '
             'be able to say anything the capture it comes from does not',
 'files': ('task.py',),
 'says': 'The plan validator accepts two tasks with their own exact field sets: parse_original (a capture '
         'and the bundle file) and project_saved (a source reference, a selector and the saved data), the '
         "second with one more field for a VDB utility's context authentication. The plan's directory must "
         "be an absolute path and the plan's version must agree with the operation's (a VDB plan exactly for "
         'a VDB operation). For parse_original the context in the plan must equal qualified_utility_context '
         "of the capture it carries, and the bundle file's sha256 and size must be those of the encoded "
         "bundle and the capture's bundle reference, and the id, sha256 and size of each file row must be "
         'those of the occurrence at the same position, in the same number (its path need only be an '
         'absolute one): the plan is not a source of facts, only a copy that must agree. For project_saved '
         'the selector must be valid for the operation, the saved files must be exactly result, '
         'prepared_database and prepared_manifest (each a descriptor or None), a prepared manifest needs its '
         'database, and a VDB plan carries no prepared payload and needs its authentication exactly when a '
         'result file is given. A descriptor is an absolute path, a 64-hex sha256 and a size of at least '
         'zero.',
 'seen_in': [('tools/native_blast_vdb_utility_context.py',
              'qualify_vdb_utility_context and the authentication of a context call this module')],
 'leads_to': (('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/rebuild_the_facts_of_a_finished_job_from_its_sealed_record_alone.py',
               'the rebuild whose result the context carried in the plan must equal'),
              ('jobs/lessons/native_blast_utility_worker_context/validate_worker_manifest/a_result_manifest_is_checked_against_the_plan_that_asked_for_it.py',
               "how the process's answer to this plan is checked: its task, the plan's digest, the failures "
               'already known and the outputs'),
              ('jobs/lessons/native_blast_local/local_blast_plan/derive_every_saved_part_of_an_attempt_again_before_relying_on_it.py',
               'the same rule for every saved part of an attempt: each derived again from the assignment or '
               'the sealed record and compared before it is relied on'))}
