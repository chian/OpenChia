LESSON = {'topic': 'enum: a named state, not a number, as the typed value of a measurement',
 'use_when': 'a tool you build must record a categorical fact about its own run (for example that a search was run under '
             'a protein model) beside its numbers',
 'files': ('task.py',),
 'says': "enum(value) gives {'type': 'enum', 'value': value}. The value has to be one of the record schema's fixed list "
         'of words (such as dna, rna, protein, present, absent); the store refuses any other when the record is saved, '
         'since enum itself does not check. Use it for a state a reader should compare by name, and number for '
         'anything that is a quantity.'}
