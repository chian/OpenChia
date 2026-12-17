LESSON = {'topic': 'Recording what a database preparation run produced, as supplied facts with failures kept',
 'use_when': 'an Episode builds a sequence database or a database of another kind and needs one record of '
             'the command, its inputs and outputs, the native metadata it reported and what was found '
             'missing, without any file being opened',
 'files': ('task.py',),
 'says': 'populate_database_artifact_set(operation=..., inputs, outputs, database_key, identity, software, '
         'argv, native_paths, dependency_bindings, native_metadata, outcome, preparation_context=None) never '
         'opens a path, lists a directory or runs a command: every file fact is a supplied occurrence from '
         'the original attempt. For a database-building operation it builds a DatabaseArtifactSet whose '
         'compatibility is always "unverified", whose inventory_complete is true only when the producer '
         'closed its output inventory and every output is complete with a native path (names never establish '
         'completeness), whose detail holds the requested settings, and whose native_metadata keeps the '
         'separately reported observations, never replaced by the requests. It then derives the checks and '
         'failures: the native outcome, the family of files each native prefix needs (for dna the .nhr, .nin '
         'and .nsq of every volume, for protein the .phr, .pin and .psq, and for format version 5 the .ndb '
         'or .pdb), files of the opposite molecule kind, and metadata that conflicts with the request or '
         'with itself or names files absent from the family. These are recorded as failures and the call '
         'still returns. It raises ContractError when the operation is not the expected program and mode, '
         'the occurrence lists are not lists, or the record fails the schema. For an operation of the '
         'preparation kind it hands the work to populate_blast_preparation_artifact_set, requires '
         'preparation_context with exactly database_bindings, materializations and documents, and raises '
         'supplied_binding_conflict if the dependency_bindings and native_metadata given differ from those '
         'derived; a context given with any other operation raises. Use it when the facts of a finished '
         'preparation run are in hand and its outcome should be recorded before any search relies on it.',
 'seen_in': ('tools/gene_context_evidence_blast_database_preparation.py', 'tools/makeblastdb_artifacts.py')}
