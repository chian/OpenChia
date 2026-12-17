LESSON = {'topic': 'Reading the output of a database integrity check so that unavailable checks are never reported as '
          'corruption',
 'use_when': 'an Episode runs the BLAST database integrity check and must say whether the database passed, '
             'failed, or could not be judged, and over what part of it',
 'files': ('task.py',),
 'says': 'parse_blastdbcheck_diagnostics(stdout, stderr, *, stdout_occurrence=, stderr_occurrence=, '
         'operation=, database_binding=, outcome=) reads both streams of blastdbcheck line by line and gives '
         "back one validated 'DatabaseIntegrity' record: a diagnostics list (each line categorised as a "
         "pass, a data failure, an execution failure or unknown), a scope ('all_sequences', "
         "'selected_sample' or 'unknown'), and one 'native_integrity' check that is 'pass', 'fail' or "
         "'unknown'. 'fail' needs evidence that data failed: a status line with FAIL for a bound volume "
         "path, a failed-oid line, or one of the database's own error messages. 'pass' needs the tool's "
         'success line for exactly the volumes it said it would test, complete capture, a succeeded run, no '
         "unrecognised line, and, for a full run, the tool's statement that every OID was tested. Everything "
         "else is 'unknown': a missing dependency is reported as 'dependency_unavailable', a caught "
         'exception or missing file is an execution failure and not a finding about the sequences, and a '
         'total-errors line does not say whether data or execution failed so it counts as neither. Sampling '
         'that was requested never supplies a count: the observed checked count and sampled OIDs are filled '
         'only for a single bound volume and come from the per-OID status lines; the population count is '
         "always None, because the tool's summary does not report it. The streams must be the operation's "
         "stdout and stderr; a stated mode that conflicts with the operation's 'full' setting is recorded as "
         "'original_attempt_conflict'. Use it for the check's evidence, and read an 'unknown' as 'not "
         "established', not as bad."}
