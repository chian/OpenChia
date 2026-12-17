LESSON = {'topic': 'Workbook reads an xlsx file as the file wrote it: sheets, shared strings, cells with their formulas and '
          'cached values',
 'use_when': 'a spreadsheet in a source has to be read cell by cell without recalculating or reformatting anything, '
             'as when a value must be shown with the address, formula and style it came from',
 'files': ('task.py',),
 'says': 'Workbook(path) opens one xlsx file (a path, or a file object such as io.BytesIO over bytes already held) '
         'as a zip package and reads it without a spreadsheet program and without recalculating anything. layout() '
         "reads the package's relationships and gives back the sheets (sheet_key, name, state, worksheet_part, "
         "available, and a failure_code when a sheet's relationship is ambiguous, external or not a worksheet), the "
         "shared-strings part, and the date system ('1900' or '1904'). A sheet it cannot resolve is reported as "
         'available False and the rest still read; a package that has no single workbook relationship, or a part '
         'that is missing or named twice, raises ValueError. index_strings(connection, part) writes the shared '
         'strings into a table of the SQLite connection you give it (on disk, so a large workbook does not sit in '
         'memory) and must be called once per connection, because it creates the table. cell(element, connection) '
         'gives back one cell as it is written: its address, type, resolved value, raw value, style index, the '
         'formula text when there is one, and value_is_formula_cache True when the value is only what the formula '
         'had cached, with error set when a shared-string reference does not resolve. Dates and numbers stay as the '
         'file wrote them, unformatted. This copy has only the reader, with no process of its own: it is meant to be '
         'called in the same process on bytes already held, as the literature inputs do to take the cells at '
         "addresses a source names, and to refuse a formula's cached value as a number because "
         'value_is_formula_cache says what it is.',
 'shows': 'import io, sqlite3, zipfile\n'
          'from function_library.tools.experimental_activity_evidence_spreadsheet_tools import Workbook\n'
          'R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"\n'
          'buffer = io.BytesIO()\n'
          'with zipfile.ZipFile(buffer, "w") as z:\n'
          '    z.writestr("_rels/.rels", \'<Relationships '
          'xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="r1" Type="\' + R + '
          '\'/officeDocument" Target="xl/workbook.xml"/></Relationships>\')\n'
          '    z.writestr("xl/workbook.xml", \'<workbook '
          'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="\' + R + \'"><sheets><sheet '
          'name="Data" sheetId="1" r:id="rId1"/></sheets></workbook>\')\n'
          '    z.writestr("xl/_rels/workbook.xml.rels", \'<Relationships '
          'xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="\' + R '
          '+ \'/worksheet" Target="worksheets/sheet1.xml"/></Relationships>\')\n'
          '    z.writestr("xl/worksheets/sheet1.xml", \'<worksheet '
          'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData><row r="1"><c r="A1" '
          't="inlineStr"><is><t>name</t></is></c><c r="B1" t="inlineStr"><is><t>rate</t></is></c></row><row r="2"><c '
          'r="A2" t="inlineStr"><is><t>alpha</t></is></c><c r="B2"><v>1.50</v></c></row></sheetData></worksheet>\')\n'
          'workbook = Workbook(io.BytesIO(buffer.getvalue()))\n'
          'layout = workbook.layout()\n'
          'sheet = layout["sheets"][0]\n'
          'with sqlite3.connect(":memory:") as connection:\n'
          '    page = workbook.rows(layout, connection, sheet_key=sheet["sheet_key"], offset=0, limit=10, '
          'header_row=1)\n'
          'workbook.close()\n'
          'print(sheet["name"], sheet["available"], page["status"], page["total_matches"], '
          'page["rows"][1]["cells"][1]["raw_value"])',
 'runs': 'python'}
