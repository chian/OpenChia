LESSON = {'topic': 'Checking a saved record of the other preparations',
 'use_when': 'an Episode reads back a record from a list, alias, index or profile preparation and must '
             'confirm it',
 'files': ('task.py',),
 'says': 'validate_blast_preparation_relationships(record) requires the record to be of the preparation kind '
         "(blast_prepared_database_artifact_set) and then gives back the common validator's verdict on a "
         '"DatabaseArtifactSet". That validation re-derives the dependencies from the operation, re-checks '
         'every copy and rewrite receipt against the occurrences, and requires every re-derived check and '
         'failure to be in the record, so a record cannot drop a finding. It raises ContractError on the '
         'first relationship that fails. validate_database_artifact_relationships sends records of this kind '
         'here.',
 'seen_in': ('tools/gene_context_evidence_blast_preparation_population.py',)}
