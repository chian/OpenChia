LESSON = {'topic': 'Counting masked residues from the file a masking job produced',
 'use_when': "a masking job's output must be turned into counts of masked residues, records and residues "
             "without trusting the masking program's own account",
 'files': ('task.py',),
 'says': 'mask_facts(operation) reads the output file the operation names and returns None if it does not '
         "exist. In the 'interval' format it reads each record's 'first-last' lines and returns the masked "
         'residues as the union of the intervals per record; a line that is not an interval makes it return '
         "parsed False with no counts. In any other format it counts every lower-case letter, 'n', 'N', 'x' "
         "and 'X' of the sequence lines as masked, and also returns the record and residue counts. The "
         'counts are facts; judging them is not done here.'}
