LESSON = {'topic': 'Checking a saved sequence-extraction record against its common contract',
 'use_when': 'an Episode holds a saved extraction record and must confirm its shape and relationships before using '
             'it',
 'files': ('task.py',),
 'says': 'validate_sequence_extraction(result) runs the common record validator for "SequenceExtraction" and gives '
         'back a detached copy of the record. It raises ContractError, with a blast_utility_ code, when the shape is '
         'wrong or the relationships between its parts do not hold. parse_blastdbcmd_sequences returns its result '
         'through it, so a record it built passes; call it again on a record read back from storage or passed '
         'between Episodes. It checks the record against its own contract only: it does not reopen the output or '
         'confirm that the sequences are those of the database.'}
