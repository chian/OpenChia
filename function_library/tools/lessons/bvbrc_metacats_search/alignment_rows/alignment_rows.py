LESSON = {'topic': 'The rows of the held alignment, read from the artifact',
 'use_when': 'reading the aligned sequences once the alignment artifact must actually be opened, in the unit that '
             'holds it',
 'files': ('task.py',),
 'says': 'alignment_rows(reader, planned) reads the alignment artifact named in a plan, as ASCII, and parses it into '
         '(name, sequence) rows (distinct names, one length, or ValueError). Use it only where the artifact is held, '
         'at the launch and at the extract; the planning functions avoid it so that they can run where only records '
         'are held.'}
