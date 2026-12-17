LESSON = {'topic': 'Writing a JSON file so that a reader sees it whole or not at all',
 'use_when': 'a result file is read by another process that may look for it while the job is still running',
 'files': ('task.py',),
 'says': "write_receipt(path, value) writes the value as JSON with sorted keys to path plus '.writing', "
         'flushes it to disk, and then renames it onto path in one step, so the receipt never exists half '
         'written. The driver writes it last.'}
