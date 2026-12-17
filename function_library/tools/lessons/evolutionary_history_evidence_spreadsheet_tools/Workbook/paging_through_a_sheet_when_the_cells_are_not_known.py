LESSON = {'topic': 'Workbook.rows pages through a sheet with a literal filter and says when its count is incomplete',
 'use_when': 'looking through a sheet of unknown layout for the rows that hold some text, a page at a time, '
             'and being told whether the count can be trusted',
 'files': ('task.py',),
 'says': 'rows(layout, connection, sheet_key=, offset=, limit=, where=None, header_row=None) streams one '
         'sheet row by row and gives back a page: the rows that match where (a literal filter {column, match '
         "'equals' or 'contains', value, case_sensitive}, column a capital-letter column name or None for "
         'any column; no filter means every row), counted from offset for limit rows, with the header row '
         'kept whichever page was asked for. Use it to look through a sheet whose layout you do not know. '
         'total_matches and next_offset are None unless the whole sheet read without a parse failure, an '
         'unresolved shared string or a bad row number, so a partial page never claims to have counted all; '
         "status is 'completed', 'partial' (some rows or the header came back) or 'failed'. The error "
         'records are kept only for the rows and header that are returned, with a count of all that were '
         'seen, so that a sheet full of failed cells does not fill the record. A bad offset, limit, '
         "header_row, filter or sheet_key raises ValueError. Offset and limit are the caller's page, not a "
         'fixed size. When you already know which cells you want, as a source that names them by address, do '
         'not page: call layout, open the worksheet part, index_strings and cell on just those addresses.',
 'seen_in': ('tools/sequence_homology_evidence_spreadsheet_tools.py',)}
