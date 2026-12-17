LESSON = {'topic': 'read_workbook(path, operation, arguments, scratch) is the one call the spreadsheet process makes: '
          'the sheets of a workbook, or a page of one sheet',
 'use_when': 'reading a workbook inside a process of its own, where the sheet list is asked for first and a '
             'page of rows after it',
 'files': ('task.py',),
 'says': "operation 'sheets' gives back the layout (the sheets and whether each can be read); operation "
         "'rows' gives back Workbook.rows for the arguments you pass (sheet_key, offset, limit, and "
         'optionally where and header_row), with the shared strings kept in a SQLite file named '
         'shared-strings.sqlite inside the scratch folder, so the folder must be one the process may write '
         "to. Any other operation raises ValueError('xlsx_operation_unknown'). The workbook is closed "
         "whatever happens. Ask for 'sheets' first, since a page of rows needs a sheet_key the layout names; "
         'read_workbook does no limiting of its own, so call it through xlsx_native when the workbook is not '
         'trusted to be small.',
 'seen_in': ('tools/sequence_homology_evidence_spreadsheet_tools.py',)}
