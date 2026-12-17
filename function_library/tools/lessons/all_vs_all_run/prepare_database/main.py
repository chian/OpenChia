LESSON = {'topic': "The unit that fetches the set's sequences, keeps the set and builds and packs the database",
 'use_when': 'a tool that must gather sequences from a public service, keep them as a labelled product and build a '
             'search database from them as one unit that either completes or fails with a reason',
 'files': ('task.py',),
 'says': 'prepare_database(ctx, resource_id, commission, per_candidate) is one unit: it takes the set from '
         'set_members, fetches the hit sequences once by their md5 through the public data service, writes the set '
         'as a FASTA file with plain ids and keeps it as a protein_sequences product, builds the database on the '
         'local resource, packs the files and keeps the archive as a blast_protein_database product derived from the '
         'set. It returns a dict with status, failure_code, retryable (always False), record_refs, graded_refs and, '
         'when completed, sequence_count, letters, file_count, database_ref and set_product_ref. It fails with '
         'sequence_not_returned_by_the_service (and a missing_count) if any md5 is not returned, before anything is '
         "kept; if the build is not usable it fails with the build's own failure code and refusal, and the set "
         'product stays held. graded_refs are only the set and the database products with their archive; the build '
         "job's rows and files stay with the one who ran it. The fetch keeps to the sequence service's own rate "
         '(batches of 100, 10 seconds apart), a limit of the service. Use this shape for a tool that does fetch, '
         "keep and build together: the model's only choice is where it runs."}
