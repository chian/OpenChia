LESSON = {'topic': 'What a damaged or unrecognized binary model stream gives back: kept bytes, an issue, a population state',
 'use_when': 'a file of binary models may be cut short, damaged or of an older format, and what could be read must '
             'be kept and what could not must be named rather than guessed',
 'files': ('task.py',),
 'says': 'When a field is cut short, a length or flag is invalid, or a string is not terminated, decoding of that '
         'record stops at the first boundary it cannot establish, the record is kept with everything read so far '
         'and terminated false, and a record_unterminated issue holds the rest of the bytes (their span and hex): '
         'they are not assigned to an invented next model, and the next magic is read only at an established record '
         'end, never searched for in damaged data. The population says how it went: "decoded" when no issue, '
         '"partial" when some records came back with issues, "unsupported" when the first bytes are a recognized '
         'older format (an issue decoder_unavailable) or an unknown layout, "invalid" otherwise; decoded_count is '
         'the number of records returned, partial ones included, and complete is false when any issue was raised. '
         'A design that has to act on a partial file reads the issues and the kept fields; one that needs a whole '
         'model checks complete.'}
