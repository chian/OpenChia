LESSON = {'topic': 'How tabular and zip reports are cut into searches, and what a damaged one leaves behind',
 'use_when': 'an Episode reads a tabular BLAST report (with comment lines) or a zip of JSON files, and must know how '
             'searches are separated, what is kept of damaged rows, and which control line is not a row',
 'files': ('task.py',),
 'says': 'A tabular report is cut into sections at a new program header, a second Query line, an Iteration line, or '
         '(for tabular6 with declared fields) a change of query id; each section is one search, so a repeated query '
         'is never merged. A row whose column count does not match the fields, or which has no fields, is kept in '
         "the native rows and counted invalid, and the search's reported hit count is then None. The line 'Search "
         "has CONVERGED!' is skipped as a message and not as a row only in a tabular7 report whose every header is "
         'PSIBLAST or DELTABLAST version 2.17.0+; that is the report grammar of that program version, so elsewhere '
         "the line is an invalid row. A zip is read member by member, each member's hash kept; duplicate member "
         'names, a manifest that names a missing or repeated file, or a report not named in the manifest become '
         'issues on the searches they touch. A tabular6 report must declare its fields, and for a _vdb program a '
         "field list that contains 'std' is refused."}
