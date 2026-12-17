LESSON = {'topic': 'measurements: the named values of one observation, built from keyword arguments',
 'use_when': 'building the measurements of an observation a tool publishes (a comparison, an alignment, a search hit) '
             'from values already wrapped by number, enum and ref',
 'files': ('task.py',),
 'says': "measurements(name=value, ...) gives a list of {'name': name, 'value': value}, in the order the keywords are "
         "written. The names have to be among the record schema's fixed list of metric names (reference_ref, "
         'bitscore, evalue, identity_fraction, query_coverage and so on): an observation holding another name is '
         'refused when it is saved, and measurements itself does not check. The tools of the library build one list '
         'and extend it with += as each value turns out to be available, so a value that was not computed is left '
         'out and not written as a zero.'}
