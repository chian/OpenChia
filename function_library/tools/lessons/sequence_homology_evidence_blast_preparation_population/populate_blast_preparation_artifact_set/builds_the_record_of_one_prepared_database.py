LESSON = {'topic': 'Building the record of one prepared BLAST database, index or list from the facts of the run',
 'use_when': 'a command that prepares sequence-search material (converts an identifier list, makes a subset or aggregate '
             'database alias, a megablast index or a profile database) has run, and an Episode needs one record that '
             'ties what went in to what came out, with the checks and failures the facts support',
 'files': ('task.py',),
 'says': 'populate_blast_preparation_artifact_set takes the selected operation, the input and output files found, the '
         'database bindings, the materialization receipts (the original and the copy or rewritten list, each with its '
         'identity), the parsed documents (lists, alias files, profile auxiliary files, diagnostics) and the native '
         'outcome, and gives back one validated record of the prepared set. The dependencies, the per-kind detail, '
         'the family inventory check and the failures are all derived from those facts alone: it does no scoring and '
         'no I/O, and supplies no default for what was not given. A fact that cannot be tied to its source is kept '
         'as a failure of the record (for example dependency_unavailable, input_identity_mismatch, '
         'record_association_unresolved) or as an unknown (a profile input whose native disposition is not shown '
         'stays unknown, and a megablast index member with no explicit source volume stays unresolved) rather than '
         'guessed. The record always leaves compatibility as unverified, since no validator evidence is attached. '
         'It refuses with a loud error a malformed argument, a document that does not belong to the operation, or a '
         'record whose parts disagree. Use it as the one place that builds this record, then keep and read the '
         'record; nothing in it ranks the prepared material.'}
