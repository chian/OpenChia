LESSON = {'topic': 'Recording a preparation of lists, aliases, indexes or profile databases, each part from the '
          'source that owns it',
 'use_when': 'an Episode converts identifier lists, makes subset or aggregate aliases, builds a fast-search '
             'index or a profile database, and needs one record in which dependencies, parsed documents and '
             'copied inputs each come only from their owner',
 'files': ('task.py',),
 'says': 'populate_blast_preparation_artifact_set(*, operation, inputs, outputs, database_bindings, '
         'materializations, database_key, identity, software, argv, native_paths, documents, outcome) builds '
         'a record of one of seven modes (two list conversions, subset alias, aggregate of databases, '
         'aggregate of volumes, fast-search index, profile database), with no file access and no score. The '
         'selected operation owns the dependencies, the parsed documents own the located native facts, and '
         'the materialization receipts own the original and realized custody of every copied or rewritten '
         'file; none supplies a default for the others. The documents allowed depend on the program (list, '
         'alias and alias-tool diagnostics; index diagnostics; or list, profile auxiliary and profile '
         'diagnostics), each of the expected direction, role and format. Each selected list must have a '
         'parsed document whose rows equal the entries the operation selected and a rewrite receipt, or a '
         'failure is recorded. The family expected is stated by the kind: one list in the right binary '
         'format; alias files matching their documents and their named databases; at least one index member; '
         'for profiles every volume with the rps, lookup, auxiliary and frequency parts, plus the weight and '
         'observation parts for delta or the blocks part for cobalt. Missing, unselected or conflicting '
         'facts either raise ContractError (identity of a copy differing from what was expected, an input '
         'nobody selected, an ambiguous materialization) or are recorded as failures (an incomplete input, '
         'an unavailable dependency, an incomplete family). Compatibility stays "unverified" and "validated" '
         'is refused. A profile input is marked excluded or failed only when the native diagnostics say so '
         'for exactly one entry, and otherwise stays unknown: nothing in the record says an entry was '
         'included. An index member is tied to its source volume only when its path is exactly a selected '
         'prefix plus ".idx"; otherwise its association is "unresolved".',
 'seen_in': ('tools/gene_context_evidence_blast_preparation_population.py',)}
