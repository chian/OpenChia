LESSON = {'topic': 'Projection of aliases and profile databases, and which contract each can meet',
 'use_when': 'an Episode projects a database that is an alias of others or a profile database, and must know '
             'which manifest contract it can be given',
 'files': ('task.py',),
 'says': 'For a record of the preparation kind, project_prepared_blast_database accepts contract "standard" '
         'or "additional" and nothing else. A database alias with no virtual database among its bindings can '
         'be projected only under "standard", and a profile database of type rps or delta only under '
         '"additional"; every other pairing is recorded as semantic_validation_unavailable and the result is '
         'unavailable. It is also unavailable when the inventory is not complete or the outcome was not a '
         'success. Every captured file of the family (database, metadata, alias, profile, identifier list or '
         'materialized list) must be complete and have a native path, or the result is unavailable with '
         'dependency_unavailable naming the occurrence. An alias lists the inputs and outputs together; a '
         'profile database lists outputs only. The profile manifest is validated by the validator for '
         'prepared databases of the additional kind, the alias one by the standard validator.',
 'seen_in': ('tools/gene_context_evidence_blast_database_preparation.py', 'tools/makeblastdb_artifacts.py')}
