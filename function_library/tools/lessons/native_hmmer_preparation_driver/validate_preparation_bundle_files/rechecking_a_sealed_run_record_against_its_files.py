LESSON = {'topic': 'rechecking_a_sealed_run_record_against_its_files',
 'use_when': 'trusting a retained run record only after every claim in it is checked against the files kept beside '
             'it, so that a record and its files cannot disagree unnoticed',
 'files': ('task.py',),
 'says': 'validate_preparation_bundle_files(value, directory) checks a sealed record against the folder holding the '
         'files and returns the record; it reacquires nothing. It requires the exact shape of every field; the '
         'command, environment and operation to be those the request compiles to; the times to be ordered; each '
         'input, working copy and output to have the size and digest the record states, measured now from the files; '
         'and every difference between what was staged and what was found at the end, every nonzero return code and '
         'every missing output to be explained by a failure of the right code, stage and detail, and no failure to '
         'be recorded for a thing that did not go wrong (a size over the bound that is under it, a return code that '
         'is not the recorded one, a digest mismatch that did not occur). A folder that has been moved still passes, '
         'because only the folder it is now in is read, and the original location is taken from the recorded '
         'environment. Use it on a record read back from storage, and the run uses it on its own record before '
         'sealing, so a record that would not pass is never written. It raises on the first thing that does not hold '
         'and corrects nothing.'}
