LESSON = {'topic': 'The family scans an Episode already holds, read from its retained gradings',
 'use_when': 'an Episode must show or decide on the scans already made: which sequence was scanned against '
             'which database, the outcome and the families found, in the order of the sheet',
 'files': ('messages/internal_summary.py', 'task.py'),
 'says': 'rna_scan_inputs(reader) goes over the sources of the records the reader holds and, for each whose '
         "provider is the family scan's, reads its one retained grading and gives back {source reference: "
         "{query_ref, database, outcome, families}}, where families is the sheet's candidates in the sheet's "
         'order, each with accession, name and the value of its best hit. Sources of other providers are '
         'passed over. It expects each scan source to have exactly one grading entry and raises if it has '
         'none or more. Use it for the summary a parent or deciding Episode is shown of what was scanned, so '
         "that the summary comes from the graded records and not from a model's recollection. The library's "
         'feature calling Episode takes of each held scan only the sequence and the database: by those pairs '
         'it tells the scans it holds from those it can still make (rna_scans_made, open_rna_scans), and the '
         'calls the hits make reach it through keep_infernal_calls. A caller that decides which family an '
         'RNA belongs to takes the outcome and the families too.'}
