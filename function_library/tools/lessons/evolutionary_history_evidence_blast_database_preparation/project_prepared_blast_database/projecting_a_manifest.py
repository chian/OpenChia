LESSON = {'topic': 'Turning a recorded preparation into the prepared-database manifest, or saying plainly why it is '
          'unavailable',
 'use_when': 'an Episode that searches a prepared local database needs the manifest of that database made '
             'from what a preparation really produced, and a stated reason when none can be made',
 'files': ('task.py',),
 'says': 'project_prepared_blast_database(record, *, contract, preparation_receipt, input_manifest, '
         'metadata_manifests) validates the record, then gives back {"status", "manifest", "failures"}: '
         'status "available" with the manifest and no failures, or "unavailable" with no manifest and the '
         'failures that stop it. Each supplied file identity (receipt, optional input manifest, metadata '
         'manifests) must have an absolute path and carry its own real digest and size; no identity is '
         'invented for the manifest, which is returned unsaved. It is unavailable when the record already '
         'carries failures, when the native outcome was not a success, when compatibility is "incompatible", '
         'or when a supplied identity disagrees with a file of the same path or reference in the record. For '
         'a database made by makeblastdb the contract must be "standard" (otherwise it raises) and the '
         'manifest lists every database file and metadata file, each once by path, including unknown '
         'extensions and format-5 sidecars; the streams stay in the record. Availability means only that the '
         'retained facts meet the manifest\'s contract: it does not raise compatibility above "unverified" '
         'and implies no integrity check and no search. A manifest the standard validator then refuses comes '
         'back as unavailable with supplied_binding_conflict.',
 'seen_in': ('tools/gene_context_evidence_blast_database_preparation.py', 'tools/makeblastdb_artifacts.py')}
