LESSON = {'files': ('task.py',),
 'says': 'paf_row_bytes(store, source, locator) opens the retained mapping output of the source and returns the '
         "bytes of the one row at the locator's byte start and end. It does not trust the locator: the span must lie "
         'inside the file, the row must start at a line start, the number of line ends before it must make it the '
         "recorded line number, it must end at a line end unless it is the file's last, and it must hold no other "
         "line; otherwise it raises ContractError('native_minimap2_row_locator_conflict'). The file is read in "
         'pieces of at most one mebibyte up to the row, a size that only bounds memory, since mapping files can be '
         'large and no decision of an Episode turns on it. Use it to take one row of a large file without reading '
         'the whole of it.',
 'topic': 'Exact row of a mapping file',
 'use_when': 'reading one retained row of a minimap2 mapping file by its saved byte span and checking it is the row '
             'that was recorded'}
