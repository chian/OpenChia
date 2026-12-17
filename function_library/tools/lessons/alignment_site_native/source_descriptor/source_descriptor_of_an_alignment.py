LESSON = {'files': ('task.py',),
 'says': 'source_descriptor(store, source, alignment) returns the record that names where an alignment came from: '
         'the alignment and source references, the retained native artifact, the provider, a format name, the native '
         'tool version and a locator inside the artifact. The format is chosen by the provider: a pairwise '
         'alignment, a phmmer result, one row of a minimap2 mapping file (locator: line number and the byte start '
         'and end of the row), or one high-scoring pair of a BLAST report (locator: report, hit and pair ordinals); '
         "a result of an Episode's own execution is checked against the pairwise pair view of the store and its "
         'descriptor taken from there. For phmmer the tool version is the engine version of the one retained search '
         'sheet of that source, and None when there is none. It raises a ContractError when the alignment names a '
         'BLAST database (no biological reference is available from it), when the provider has no mapping, when a '
         'locator is missing, or when the retained sheets are several, name another program or hold a bad version. '
         'Use it before reading any site of a retained alignment, so that every site is tied to the exact native '
         'bytes it came from.',
 'topic': 'Source descriptor of an alignment',
 'use_when': 'describing the retained native result an alignment was read from, with its format, tool version and '
             'where in the file the row lies'}
