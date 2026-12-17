LESSON = {'topic': 'Checking a received record: exact field set for its kind, every part valid, every reference '
          'resolvable, loud refusal',
 'use_when': 'a record about a finished job is handed on (to a grading process, to another Episode) and the '
             'receiver must not rebuild it or trust it unchecked',
 'files': ('task.py',),
 'says': 'validate_context(value) first takes a copy that is finite JSON, then demands the exact field set '
         "of its kind, chosen by the operation's version (one of three sets: VDB utility, preparation, or "
         'the plain utility), and a list of occurrences. Each part is checked by the closed validator of its '
         'record (Operation, NativeOutcome, ArtifactOccurrence, DatabaseBinding, MaterializationReceipt). '
         'Then the references: occurrence ids and (direction, role, ordinal) slots are unique; every id a '
         'binding names is an occurrence of the context; a database build has no binding, while any other '
         "utility's binding has the operation's database key and molecule (a preparation has a list of "
         "bindings with distinct database keys); for a VDB utility each of the operation's input occurrences "
         'must be an identical occurrence row of the context and every dependency that names a list must '
         'name an occurrence with role database_list in text format; the failures must be unique, each '
         "naming an occurrence that exists and carrying a return code only when it equals the outcome's. "
         'Anything else raises a ContractError with a stable code for that kind of conflict and nothing is '
         'repaired or dropped.',
 'seen_in': [('tools/native_blast_vdb_utility_context.py',
              'qualify_vdb_utility_context and the authentication of a context call this module'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'validate_vdb_utility_context')],
 'leads_to': (('jobs/lessons/native_blast_utility_worker_context/qualified_utility_context/rebuild_the_facts_of_a_finished_job_from_its_sealed_record_alone.py',
               'how the context this check holds to its closed form is built from the sealed record, reading '
               'no path'),
              ('jobs/lessons/native_blast_utility_worker_context/validate_worker_plan/a_saved_plan_is_closed_and_its_context_is_recomputed_never_trusted.py',
               'where a context carried in a plan must also equal the one rebuilt from its capture, not only '
               'be well formed'),
              ('jobs/lessons/native_blast_utility_worker_context/failure/how_a_job_ended_and_what_went_wrong_cross_as_closed_values_and_free_text_stays_beside_them.py',
               'the closed failure rows whose occurrences and return codes this check ties to the context'))}
