LESSON = {'topic': 'Turning the output of a sequence extraction from a prepared database into records that keep every request '
          'and every doubt',
 'use_when': 'an Episode extracts chosen sequences from a prepared sequence database and needs each returned row '
             'tied to what was requested, with missing requests, malformed rows and partial capture kept as recorded '
             'failures',
 'files': ('task.py',),
 'says': 'parse_blastdbcmd_sequences(content, *, occurrence, operation, database_binding, outcome, '
         'record_bindings=None) reads the bytes of one extraction output, whose rows are tab-separated in the fixed '
         'order oid, identifier, accession, full length, sequence, and gives back a validated SequenceExtraction. It '
         'does no file access, no command run and no scoring: the bytes, the output occurrence, the operation, the '
         'database binding and the native outcome are all supplied. It raises ContractError when the operation is '
         'not an extraction by that program, the occurrence is not an output of the expected kind, the database or '
         "molecule does not match, or the bytes do not match the occurrence's recorded size and digest. Everything "
         'else is recorded and nothing is thrown away: a row that is not five fields or has an empty or spaced '
         'identifier gives a native_row_invalid failure and no record; a row whose identifier or accession equals no '
         'selector is kept with association "unresolved"; a row whose symbols or length disagree is kept with '
         'failures and completeness "partial"; a failed or unavailable native outcome is a failure, not an error. A '
         'selector joins a row only on exact equality of its value with the identifier or accession; any other alias '
         'joins only through record_bindings (row ordinal to selector ordinals), which must include the exact '
         'matches or the call raises. The length column is the full stored length even for a ranged request, so the '
         'effective range is recorded only when the returned symbol count equals the requested range clipped to that '
         'length. A row with no closing newline is complete only if the capture is known complete. Rows sharing an '
         'oid must agree on sequence and length. The result says which selectors went unmatched and whether the '
         'population is a complete selection, a partial one, or unknown. Use it when what was asked for must be told '
         'apart from what came back.'}
