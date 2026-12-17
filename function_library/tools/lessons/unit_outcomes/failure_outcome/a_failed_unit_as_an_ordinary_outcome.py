LESSON = {'topic': 'A failed operation as an outcome the tool returns, with its traceback kept as an artifact',
 'use_when': "a tool's operation raised inside a unit and the Episode, including a resumed one, must see the failure "
             'among its recorded outcomes with the exception kept, rather than the run stopping or the failure '
             'vanishing',
 'files': ('task.py',),
 'says': 'failure_outcome(store, error, category=, cause_code=) is called inside the except block that caught the '
         'error and returned from the tool. It stores the exception type and the traceback being handled as a JSON '
         'artifact in the Store and gives {status: failed, record_refs: [], changed_record_refs: [], feedback: '
         '{category, cause_code, code, exception_type, diagnostic_ref}}, where code is the error text or, if empty, '
         'the cause_code and diagnostic_ref points to the artifact. The runner records it with the unit, so the '
         'failure is an ordinary outcome the Episode sees with its own progress measurement and is fed back, which '
         'is how a failure is reported instead of being swallowed. It raises ContractError if error is not an '
         'exception or category or cause_code is not a non-empty string. It has no fixed numbers and takes no '
         'decision; the caller chooses the category and cause_code.'}
