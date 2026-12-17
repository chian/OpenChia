LESSON = {'topic': 'When a text-model file counts as decoded, partial, invalid or unsupported',
 'use_when': 'an Episode must decide whether a decoded file of older-format text models can be relied on whole, '
             'or only in the models that came back',
 'files': ('task.py',),
 'says': 'The population gives decoded_count (the number of records returned, None when there were errors and no '
         'record), complete, and a state. Issues of the kind probability_underflow are not counted as errors, '
         'since a valid integer score whose nominal probability underflows is kept and its numerical '
         'qualification is left to the calculators; so a file with only those issues is "decoded" and complete. '
         'Any other issue makes complete false: the state is "partial" when records came back, "invalid" when none '
         'did, and "unsupported" when none did and the cause is another HMMER revision. Mixed alphabets across '
         'the records add an issue of their own. Read the issues, not only the state, when a design depends on a '
         'particular field being clean.'}
