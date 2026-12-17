LESSON = {'topic': 'The jobs a parent holds and which are still outstanding',
 'use_when': 'a parent that launches jobs through a child and later commissions a continuation of any job still '
             'running',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': 'held_jobs(reader, binding) gives one row per handoff of this binding: its request, the identity the binding '
         "describes, the state its latest held check showed ('submitted' before any), whether it is closed, whether it "
         'is outstanding (no closure held and not shown failed or unknown), whether it is known ended, when it was '
         'launched, its record references and the estimate it was launched under. An outstanding job is the one a '
         "later commission continues with until set to 'extracted'. A failed or lost job is not outstanding, so a "
         'parent is not offered it to continue.'}
