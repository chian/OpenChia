LESSON = {'topic': 'The identity of a held MetaCATS job, read from the handoff row only',
 'use_when': 'telling which analysis a held job is, from the records a parent holds, when comparing it to a '
             'commission',
 'files': ('task.py',),
 'says': "describe_identity(reader, handoff) returns what prepare kept in the handoff row's estimates: the group "
         'file the job was given and the alignment it was made from. It reads only that row, because a parent holds '
         "the row and not the job's input artifacts. Two held alignments of the same groups have one groups "
         'reference; the job continues for either, and is resumed with the alignment it was launched from.'}
