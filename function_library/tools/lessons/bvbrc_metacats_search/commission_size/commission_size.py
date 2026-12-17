LESSON = {'topic': 'The size of the analysis a commission would run, from the held alignment alone',
 'use_when': 'an Episode that must forecast the cost of a MetaCATS job before it launches one, from a held multiple '
             'sequence alignment',
 'files': ('task.py',),
 'says': "commission_size(reader, arguments) plans the commission's alignment (arguments['alignment_ref']) and "
         'returns its size: sequences in groups, groups and columns. It opens no job and no alignment file, so an '
         'Episode can call it when it commits an estimate. Use it to give expected_job_seconds the size it needs. It '
         'raises ValueError if the alignment is not a held product of the right kind.'}
