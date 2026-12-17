LESSON = {'topic': 'Workbook reads an xlsx file as the file wrote it: sheets, shared strings, cells with their '
          'formulas and cached values',
 'use_when': 'a spreadsheet in a source has to be read cell by cell without recalculating or reformatting '
             'anything, as when a value must be shown with the address, formula and style it came from',
 'files': ('task.py',),
 'says': 'Workbook(path) opens one xlsx file (a path, or a file object such as io.BytesIO over bytes already '
         'held) as a zip package and reads it without a spreadsheet program and without recalculating '
         "anything. layout() reads the package's relationships and gives back the sheets (sheet_key, name, "
         "state, worksheet_part, available, and a failure_code when a sheet's relationship is ambiguous, "
         "external or not a worksheet), the shared-strings part, and the date system ('1900' or '1904'). A "
         'sheet it cannot resolve is reported as available False and the rest still read; a package that has '
         'no single workbook relationship, or a part that is missing or named twice, raises ValueError. '
         'index_strings(connection, part) writes the shared strings into a table of the SQLite connection '
         'you give it (on disk, so a large workbook does not sit in memory) and must be called once per '
         'connection, because it creates the table. cell(element, connection) gives back one cell as it is '
         'written: its address, type, resolved value, raw value, style index, the formula text when there is '
         'one, and value_is_formula_cache True when the value is only what the formula had cached, with '
         'error set when a shared-string reference does not resolve. Dates and numbers stay as the file '
         'wrote them, unformatted. This copy is the reader that read_workbook calls inside the separate '
         'process xlsx_native starts; the same reader is kept without that process in another copy for a '
         'caller that reads bytes it already holds.',
 'seen_in': ('tools/sequence_homology_evidence_spreadsheet_tools.py',)}
