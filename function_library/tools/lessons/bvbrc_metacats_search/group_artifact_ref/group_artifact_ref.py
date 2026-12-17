LESSON = {'topic': 'The reference of the group file a plan would produce, known before launching',
 'use_when': 'recognising an analysis of exactly the same groups before it is launched, or matching a held job to a '
             'commission',
 'files': ('task.py',),
 'says': "group_artifact_ref(planned) is 'artifact_' plus the SHA-256 digest of the group file's text, which is how "
         "a stored artifact is named, so the reference can be computed without storing anything. It is the 'used' "
         "input of the report's reuse key and the identity of a held job's groups. Two alignments with the same "
         'groups give the same reference.'}
