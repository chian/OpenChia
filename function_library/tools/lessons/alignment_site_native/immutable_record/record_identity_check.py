LESSON = {'files': ('task.py',),
 'says': 'immutable_record(record) recomputes the id a record must have from its content and raises '
         "ContractError('site_record_identity_conflict') when the stored id differs. An input record and a read "
         "subject must also have origin 'caller'; an input record's id is the hash of its payload alone, a read "
         "subject's id is resolved from its library and member references, and every other kind's id is the hash of "
         'its kind with its origin and payload. Call it on each record read from the store that a grading rests on '
         '(the alignment, its source, each operand), so that a record altered or mislabelled after it was saved '
         'stops the grading as an error and never reaches a score. It returns nothing when the record is sound.',
 'topic': 'Record identity check',
 'use_when': 'confirming that a stored record is the one its id names before anything is graded from it'}
