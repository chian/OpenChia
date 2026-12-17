LESSON = {'topic': 'A received sheet of reported entries or of curve precision is shown as tables that put each '
          'number beside its count basis and its limits, mark reuse with local numbers, and state what the '
          'numbers do not establish',
 'use_when': 'showing a deciding Episode the numbers a measurement sheet returned so that it reads each with '
             'the counts it rests on, the limits that apply and which source entries or estimators were used '
             'twice, without being shown internal identities',
 'files': ('task.py', 'messages/read_from_child.py'),
 'says': 'The point. render_received(parts, rows, section=..., table=...) turns the rows a parent received '
         'for the entry reading into tables, and render_grid_received does the same for the curve reading. '
         "The display is fixed text beside the rows' own fields: each number appears with the count it rests "
         'on and the limits that apply, and a fixed table says what the numbers are not.\n'
         'Which rows. is_row is true for a mapping with a component whose evaluation_scope is '
         'source_reported_rate_observations (the entry reading) or source_reported_curve_precision (the '
         'curve reading). rows_from_values finds such rows at any depth of nested mappings and lists; '
         'rows_from_reports finds them only in the top-level lists of each report. is_grid_row separates the '
         'curve rows, which render_received passes to render_grid_received first.\n'
         'Entry rows, grouped by sheet, each comparison with six tables: the subject, panel and endpoint '
         'with the native source convention and the origin of the inputs; the requested components with '
         'value, unit, status and the reason one is unavailable; the requested groups with the actual count '
         'basis (distinct entries, selected rows, known entries, available points, representations, whether '
         'complete, whether the association is unresolved); the source-labelled entries, each given a local '
         'name, source entry N; a fixed table of what is and is not established (arithmetic only in the '
         "source's convention; preparation grouping and independent n unknown; SD and CV descriptive across "
         'distinct entries, the SD with the count minus one; SE, pairing and between-preparation SD '
         'unavailable; physical unit conversion, assay method, blank, calibration and product attribution '
         'unknown; comparability and isolation of the effect not established by a common source, subject or '
         'units); and the calculation of each requested component. The entry numbers run across all '
         'comparisons of one call, so an original reference cell used by two comparisons is the same source '
         'entry in both.\n'
         'Curve rows, identical rows once, grouped by sheet, each sheet with: the source context and the '
         'input origins; the requested results, each with its ordinary value and its conditional-scenario '
         'value in separate columns beside unit, status and estimator; the named concentration coordinates '
         'with exact values and reported limits; the formula of each component with its numeric basis and '
         'three kinds of limit in separate columns (limits of source points or counts, of the model or '
         'relationship, of the implementation); the sampling and fixed-coordinate scope; the denominators of '
         'the chosen statistics, only those that exist; the shared dependencies, where sets of source '
         'quantities, estimators and declared scenarios are given local names (shared source set N, selected '
         'estimator N, declared scenario N) so that reuse shows and the identities stay hidden; and four '
         'fixed sentences of interpretation limits (sets and estimator labels identify reuse, not '
         'independent experiments; reporting columns and entry counts establish neither physical '
         'preparations nor a biological n; reporter precision establishes neither product identity, '
         'recovery, molecular attribution nor credit; only the requested scalars with their named '
         'concentration context are returned).\n'
         'What it matches. The instructions of the same family ask the model to keep entries apart from '
         'experiments, ordinary apart from conditional uncertainty, source limits apart from limits of the '
         'implementation, and to preserve reuse; the display shows the receiver the same distinctions beside '
         'the numbers. It reads no source, makes no model call and recomputes nothing, and it trusts the '
         'rows it is given: selection is the work of is_row and the two collectors, and a row missing a '
         'field raises KeyError. The display of the native source-rate sheet (lesson linked) refuses rows '
         'whose context differs; this one checks nothing.\n'
         'Fixed numbers: none; the labels, the qualification table and the four sentences are fixed text, '
         'and local numbers start at 1.',
 'shows': 'from function_library.literature.literature_rate_observation_prompt import is_row, is_grid_row, '
          'rows_from_values\n'
          "entry = {'evaluation_scope': 'source_reported_rate_observations', 'component': "
          "'rate_difference'}\n"
          "curve = {'evaluation_scope': 'source_reported_curve_precision', 'component': 'Km'}\n"
          "found = list(rows_from_values({'sheet': [entry, {'other': 1}], 'again': {'deeper': (curve,)}}))\n"
          'print(len(found), [is_grid_row(row) for row in found])',
 'runs': 'python',
 'with': ('is_row', 'rows_from_values', 'rows_from_reports', 'is_grid_row', 'render_grid_received'),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              'the closed sheets whose rows these tables show'),
             ('literature/*_literature_rate_observation_calculations.py',
              'the cells shown here: count basis, qualifications, formulas, and the conditional value kept '
              'apart from the ordinary one'),
             ('literature/*_literature_rate_source_render.py',
              'the display of the native source-rate sheet: the same idea with refusal of mixed rows and '
              'hidden records')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_source_render/render_received/numbers_are_shown_with_what_they_mean_from_exact_rows_only_and_a_view_with_one_more_field_adds_one_table.py',
               'the display of the native source-rate sheet, which checks the form of its rows'),
              ('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               'what the instructions of the entry, curve and raw-replicate readings tell the model, written '
               "in the one manner every family's instruction shares: what each reading is, the look-alikes "
               'to keep apart, and the numbers left to code'),
              ('literature/lessons/literature_rate_replicate_prompt/render_received/a_received_raw_replicate_sheet_is_shown_with_its_measurement_and_unit_counts_its_conflicts_and_its_pairing_beside_each_number.py',
               'the display of a raw-replicate sheet, where units keep their own identities instead of local '
               'numbers'),
              ('literature/lessons/literature_rate_observation_prompt/legacy_task_relevant/an_instruction_for_one_family_of_sheets_is_wanted_in_a_go_when_the_state_shows_the_family_requested_or_answered.py',
               "the test on the state that says whether this family's instruction belongs in a go, finding "
               'the same rows'))}
