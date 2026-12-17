LESSON = {'topic': 'Finding the exact byte where a saved probability cell begins, from the record alone',
 'use_when': 'a saved cell of a binary record of the older format must be joined to its native slot, to read its '
             'four bytes again, without access to the raw file',
 'files': ('task.py',),
 'says': 'binary2_probability_start(record, field, position_ordinal, cell_index) gives the byte offset of one '
         'cell, or None. For field match, insert or transitions (also written "positions.match" and so on) the '
         'position ordinal is the zero-based position and the cell index the symbol or transition (seven '
         'transitions); the body holds all match rows first, then the insert rows, then the transition rows, and '
         'insert and transition rows exist for every position but the last. For the legacy fields it gives the '
         'start of the named native slot (null emissions, the eight special transitions, the null transition, the '
         'begin transition, and for entry_exit cell 0 the begin and cell 1 the end of position ordinal + 1). '
         'It first validates the header through binary2_header and returns None when that fails, and None for any '
         'position or cell out of range. The 4, 7 and 8 are the layout\'s own widths.'}
