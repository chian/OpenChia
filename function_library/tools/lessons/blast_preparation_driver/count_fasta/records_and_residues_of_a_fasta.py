LESSON = {'topic': 'Counting the records and residues of a FASTA file',
 'use_when': 'a staged FASTA must be checked against the counts a plan stated for it',
 'files': ('task.py',),
 'says': "count_fasta(path) returns (records, residues): a record is a line starting with '>', and residues "
         'are the characters of every other non-blank line after stripping its ends. Undecodable bytes are '
         'replaced and counted, not refused.'}
