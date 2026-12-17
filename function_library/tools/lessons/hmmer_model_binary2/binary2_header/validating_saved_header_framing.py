LESSON = {'topic': 'Checking a saved older-format binary record\'s header against its own bytes before reading a cell',
 'use_when': 'a calculation is about to reinterpret a native number of a saved binary record and must first be sure '
             'the saved header describes the bytes it claims to, without opening the original file',
 'files': ('task.py',),
 'says': 'binary2_header(record) walks the record\'s saved native fields in the order the older binary layout '
         'writes them, and for every field checks its span, its raw hex, the value read from the hex and the '
         'state it was given (present, unused, invalid, missing). It gives back {"length", "width", "fields", '
         '"body_start"}: the model length, the alphabet width (4 or 20), the map of field name to saved field, and '
         'the byte where the probability body begins. It gives back None for anything that does not hold, and '
         'raises nothing on a malformed record. For a record that ended properly it also requires the declared '
         'body to end exactly at the record\'s end. Nothing is parsed from a file, calculated or normalized: it '
         'only relates the saved record to its bytes. Use it as the gate before a native cell is read; the shared '
         'calculator does so and treats None as the record being incompatible.'}
