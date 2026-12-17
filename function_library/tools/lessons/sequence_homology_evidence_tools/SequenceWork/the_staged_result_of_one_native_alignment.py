LESSON = {'topic': 'SequenceWork: where one finished native sequence job left its result, and how the job ran',
 'use_when': 'reading how the registry carries a native pairwise alignment from the local job that ran it to the step '
             'that publishes it, so that publication can fail without losing what the job did',
 'files': ('task.py',),
 'says': 'SequenceWork is a frozen record of output_path, the file holding the result the native job wrote, and '
         'metadata, the account of the job (its return code, limits and timing). The registry runs the alignment as a '
         'separate local job while no store transaction is open, then publishes from this file inside one '
         'transaction; the file is kept only when the job completed, and lies in a scratch directory removed when the '
         'call ends. The registry makes it and an Episode never sees it: an Episode sees the outcome record.'}
