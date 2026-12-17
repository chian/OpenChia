LESSON = {'topic': 'Checking a saved record of sheets and their computed components, cheaply or by recomputing',
 'use_when': 'sheets and their components were saved by a job and are read back later, and a reader must know '
             'whether the record is well formed, or (when a result is admitted) whether the saved numbers are the '
             'ones the sheet gives',
 'files': ('task.py',),
 'says': 'validate_correspondence_artifacts(value, admission=False) checks a record {version, instances}, each '
         'instance holding a source_pointer (empty, or a JSON pointer starting with /), an axis_basis (direct, '
         'reported or qualified), a sheet and its components; the pair of pointer and basis may occur only once. It '
         'checks the shape, the schema names and that sheet and components have the same number of rows, and gives '
         'the record back, raising ValueError with a code and a path otherwise. With admission=True it also '
         'recomputes the components from each saved sheet with calculate_correspondence_components and refuses the '
         'record if any differs (saved_components_conflict). Use the default where a reader only needs custody of '
         'what was saved, and admission where a result is accepted into a record; recomputing costs a full '
         'calculation for each instance, which is why it is not the default.',
 'shows': 'from function_library.tools.alignment_correspondence import populate_correspondence_sheet, '
          'calculate_correspondence_components, validate_correspondence_artifacts, ARTIFACT_SCHEMA\n'
          'P = lambda a, b, i: {"query_start": a, "query_end": a + 1, "reference_start": b, "reference_end": b + 1, '
          '"identical": i}\n'
          'row = {"source_key": "a", "measurement_input": {"kind": "literal_columns", "query": "ACGT", "reference": '
          '"ACGA"},\n'
          '    "paired_lengths": {"query": 5, "reference": 5},\n'
          '    "span_inputs": {"query": {"interval": [0, 4], "length": 5}, "reference": {"interval": [0, 4], '
          '"length": 5}},\n'
          '    "geometry_available": True, "pairs": [P(0, 0, True), P(1, 1, True), P(2, 2, True), P(3, 3, False)],\n'
          '    "symbol_widths": {"query": 1, "reference": 1}, "reported_alignment_identity_fallback": None}\n'
          'sheet = populate_correspondence_sheet(\n'
          '    operands={"query": {"length": 5, "unit": "nt"}, "reference": {"length": 5, "unit": "nt"}, '
          '"alignment_unit": "nt"},\n'
          '    rows=[row], population={"original_rows_complete": True, "execution_state": "completed", '
          '"producer_state": "complete", "explicit_zero_result": False},\n'
          '    selected_intervals={"query": [0, 4], "reference": None})\n'
          'components = calculate_correspondence_components(sheet)\n'
          "record = {'version': ARTIFACT_SCHEMA, 'instances': [{'source_pointer': '/a', 'axis_basis': 'direct', "
          "'sheet': sheet, 'components': components}]}\n"
          'assert validate_correspondence_artifacts(record, admission=True) == record',
 'runs': 'python'}
