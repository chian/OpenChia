LESSON = {'topic': 'Putting what was measured about alignments into one closed sheet that checks itself',
 'use_when': 'an Episode or tool has the facts of one or more pairwise alignments between the same two sequences '
             'from some program (counts or strings, residue-pair intervals, endpoint spans, whether the producer '
             'finished) and needs them in one common, checked form before any ratio is computed',
 'files': ('task.py',),
 'says': 'populate_correspondence_sheet(operands=, rows=, population=, selected_intervals=) takes only explicit '
         'facts and gives back a sheet: the two sequence lengths and units (nt or aa), one row per alignment (its '
         'source_key, a measurement of one of four kinds, the sequence lengths it paired, its endpoint spans, '
         'whether residue-pair geometry is available and the pairs, the symbol width of each side, and an optional '
         'reported identity fraction), the state of the population (are the original rows all supplied, did '
         'execution complete, did the producer finish, is zero hits an established result) and an optional selected '
         'interval on each side. The four measurement kinds are the literal aligned strings, saved counts (with a '
         'basis of traceback, native_reported or validated_saved), an explicit no alignment, and unavailable; an '
         'explicit no alignment gives every count as 0 and unavailable every count as None, so a program that found nothing is told apart from one whose '
         'result is unknown. Every field set is closed: a missing or extra field, a count that contradicts another '
         '(identities above paired columns, gaps and aligned positions not adding up to the columns), pairs whose '
         'number or identities differ from the counts, a pair whose width differs from the symbol width, or an '
         'explicit zero result beside a failed run or any hit raises ValueError with a code and a path. It never '
         "runs an aligner, opens a file or turns a native program's score into anything; the sheet is the same form "
         'whatever program the rows came from. The symbol width is 1 or 3 (one position per residue, or three '
         'nucleotides per amino acid), which is the geometry of the two units and not a decision of an Episode; the '
         'letters accepted in strings are letters, the stop symbol and the gap.',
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
          "assert sheet['schema'] == 'alignment_correspondence_sheet' and "
          "sheet['rows'][0]['measured_counts']['identical_positions'] == 3",
 'runs': 'python'}
