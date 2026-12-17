LESSON = {'topic': 'Reading the commission and fixing the credit target',
 'use_when': 'a parent commissions a job child with credit units and where the commission ends, and the child must '
             'work out what is still obtainable',
 'files': ('messages/read_from_parent.py', 'credit.py'),
 'says': 'read_common(assignment, name, with_model=True) reads the part of read_from_parent that every job child '
         'shares: the credit units (handoff, information, graded and, with a model, model; each must be finite and '
         'positive or it raises), until, the references of a job passed back, whether the commission is resumed, '
         'whether the end is known and whether a model was passed. The target is the credit still obtainable under '
         'until: the model unit (unless one is passed or a handoff is passed back), the information unit for the '
         'estimate and the handoff unit for the launch (not when a handoff is passed back), and, for until '
         "'extracted', the graded unit and the information unit of the job known ended (not when already known). It "
         "raises for until 'launched' with a handoff passed back, and for a model passed together with a handoff, "
         'since a continuation reads its model from the handoff. The target is finite and counts each unit once, so '
         'the Episode ends when what the commission could obtain has been obtained.'}
