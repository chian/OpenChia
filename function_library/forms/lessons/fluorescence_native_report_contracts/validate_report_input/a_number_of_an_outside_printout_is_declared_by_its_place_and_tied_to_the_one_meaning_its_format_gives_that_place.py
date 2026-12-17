LESSON = {'topic': "A number of another program's printout is declared by its place and tied only to the one "
          'worked-out meaning its format gives that place; three printout formats differ only in the shape '
          'of the place and in that tie',
 'use_when': 'an Episode wants the numbers another program printed (a log, a table it wrote) set beside the '
             'values its own code works out from the same data, and must say, before anything is read, which '
             'numbers of the printout it wants, where each one sits, and what each one means, so that a '
             'count is never compared with a percent and one place of the printout is never claimed twice; '
             'or one form must serve several printout formats whose numbers sit in different kinds of place',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': 'The point. To compare an outside printout with worked-out values, declare each wanted number of '
         'the printout as a field: its own key, a locator (where in the printout it sits), and a component '
         'request (which worked-out value it means), or null when the number is only to be read and not '
         'compared. validate_report_input checks such a declaration as closed data and gives back a deep '
         'copy of it. It opens, decodes and calculates nothing: the printout is a reference (a hash, '
         "'artifact_' plus that hash, a size, a format) at an absolute path, its optional association file a "
         'reference of the same kind, and whether the bytes hold what was declared is left to the code that '
         "reads them (the function's docstring: association bytes are separate fallible data). The module's "
         'docstring states what the declarations are not: they never authenticate a past run or calculate a '
         'scientific component; association support refers to exact selected identities, and display labels '
         'are not join keys. So the condition label written in a table locator is matched to no declared '
         'sample or condition; which gate, domain, channel or control a number stands for is said only by '
         "the component request's keys.\n"
         'What every format shares. A component request must pass the same check as any requested result '
         'cell, with the declared records as its index: it may name only a gate, domain, channel or control '
         'that the definitions, event inputs and preparations declare (prepared domains included), because '
         'the function rebuilds that whole declared graph first (taught in the linked-graph lesson). The '
         "rebuilt graph holds no report key, so a field cannot itself be a native comparison: the printout's "
         "number is what a comparison is made against, and the definitions' own native_reports list must be "
         "empty because reports are declared here. The report's source key and its field keys are distinct, "
         'none of them is a source key of the declared graph, and no two fields carry the same locator '
         '(compared as one canonical text), so one place of a printout is claimed once. Wherever the tie is '
         'to a fraction, its denominator must be the parent, though a requested fraction elsewhere may also '
         "be of the evaluable events. A fault of the report's own form or ties is a ValueError with the code "
         'invalid_native_report, and so are the joins of the rebuilt graph, except that a sample association '
         'or a channel analyte naming a source the graph does not hold is refused as invalid_sample or '
         'invalid_channel; a bad path carries invalid_fluorescence_path, and a malformed event input, '
         'preparation, population, gate or control keeps its own code. Nothing is repaired. This function '
         'sees one report; that the keys of all reports of a job agree with each other and with every input '
         'and preparation key is checked by its caller.\n'
         'The variation: the profile of the report decides two things and only two, the shape of each '
         "field's locator (_locator) and which kind and metric of component a number at that place may be "
         'tied to (_metric_link).\n'
         '- A sorting log, where each quantity is printed on its own named line, perhaps more than once: the '
         'locator is the metric and which occurrence of it (counted from 0). Each metric has exactly one '
         "meaning: original_count is a population's parent_event_count; selected_count, "
         "lower_remaining_count and upper_remaining_count are a population's selected_event_count; "
         "selected_percent is a fraction's selected_percent; selected_mean and selected_median are the "
         "intensity's selected_intensity_mean and selected_intensity_median.\n"
         '- A log printed in blocks, one per condition, with one percent per marker: the locator is the '
         "condition's ordinal, the metric (parent_count, original_count, marker_percent) and, for "
         'marker_percent only, which marker occurrence; for the two counts the marker occurrence must be '
         'null, so a count cannot be addressed by a marker. The tie is looser here: either count may be tied '
         "to a population's parent_event_count or its selected_event_count; marker_percent is a fraction's "
         'selected_percent.\n'
         '- A table: the locator is a cell, row ordinal (from 0) and column ordinal (from 1) together with '
         "the condition's label and the column's label, the latter one of four closed column names. A plain "
         "column is a fraction's selected_percent. A column whose label ends in ' (background-subtracted)' "
         "may be tied only to a control's legacy_nonnegative_difference_percentage_points: that column is a "
         "difference against a control, so its only meaning is a control's difference.\n"
         "When a designer wants this. Use a report declaration where an outside program's printed numbers "
         "are to be checked against values the Episode's code works out; where nothing outside is compared, "
         'it is not needed. Choose the per-format adjustment by how the printout places its numbers: a named '
         "line that may repeat takes a metric and an occurrence; repeated blocks take the block's ordinal "
         'and the occurrence inside it; a grid takes row and column. Add a table of ties from place to '
         'meaning when the printout holds several kinds of number whose meaning is fixed by where they sit; '
         'a printout of one kind of number needs one locator and no such table. Where a printed number is '
         'derived (a background-subtracted percent), tie it to the worked-out value of the same derivation, '
         'never to the plain value it was derived from.\n'
         'Fixed values: the profile names, the metrics of each profile and the four column names are closed '
         'vocabularies of the printout formats the code can read; ordinals from 0 and the column from 1 are '
         "the form's way of writing a place. None of them takes a decision from an Episode that knows its "
         'situation.',
 'shows': 'from function_library.forms.fluorescence_native_report_contracts import validate_report_input, '
          'FACS_PROFILE, CYTOKINE_LOG_PROFILE\n'
          "sha = 'a' * 64\n"
          "file = {'artifact_ref': 'artifact_' + sha, 'sha256': sha, 'size_bytes': 10, 'format': 'text'}\n"
          "definitions = {'populations': [], 'gates': [], 'control_pairs': [], 'native_reports': []}\n"
          "locator = {'kind': 'facs_metric', 'metric': 'original_count', 'occurrence': 0}\n"
          "report = {'file': file, 'path': '/data/sort.log', 'source_key': 'sort_log', 'profile': "
          'FACS_PROFILE,\n'
          "          'association_file': None,\n"
          "          'fields': [{'key': 'sort_original', 'locator': locator, 'component_request': None}]}\n"
          'back = validate_report_input(report, definitions=definitions, event_inputs=[], preparations=[])\n'
          'print(back == report, back is report)\n'
          '# The same place claimed twice is refused.\n'
          "twice = dict(report, fields=report['fields'] + [{'key': 'sort_again', 'locator': dict(locator), "
          "'component_request': None}])\n"
          'try:\n'
          '    validate_report_input(twice, definitions=definitions, event_inputs=[], preparations=[])\n'
          'except ValueError as error:\n'
          "    print('refused:', error)\n"
          "# The profile decides the locator's shape: a block-log place is valid only under the block-log "
          'profile.\n'
          "block = {'kind': 'cytokine_log_metric', 'condition_ordinal': 0, 'metric': 'parent_count', "
          "'marker_occurrence': None}\n"
          "fields = [{'key': 'parent_0', 'locator': block, 'component_request': None}]\n"
          'as_block = dict(report, profile=CYTOKINE_LOG_PROFILE, fields=fields)\n'
          'print(validate_report_input(as_block, definitions=definitions, event_inputs=[], preparations=[]) '
          '== as_block)\n'
          'try:\n'
          '    validate_report_input(dict(report, fields=fields), definitions=definitions, event_inputs=[], '
          'preparations=[])\n'
          'except ValueError as error:\n'
          "    print('refused:', error)\n",
 'runs': 'python',
 'seen_in': (('forms/fluorescence_native_report_contracts.py',
              'validate_report_input: the closed report and its fields, the component request checked '
              'against the rebuilt graph, keys new, no locator twice; _locator: the three locator shapes; '
              '_metric_link: the table from place to the one kind and metric a number there may mean, and '
              'the parent denominator for every fraction; _context: the declared graph rebuilt with no '
              'report key in it'),
             ('forms/fluorescence_event_contracts.py',
              '_cell_request: the kinds (population, fraction, intensity, control, native_comparison) and '
              'their metrics that a tie chooses among; _expected_requests turns each report field key named '
              'in native_comparison_requests into a native_value and a native_minus_calculated request, and '
              "a result cell of that kind must carry the report's unit"),
             ('forms/native_fluorescence_prepared_contracts.py',
              'validate_report_declarations: calls this for each report input of a job, then requires the '
              'source and field keys of all reports to be new against every input, preparation and earlier '
              'report key, and returns the field keys a comparison may name; validate_selected_software: a '
              'job that chooses any report profile must pin the report modules among its implementation '
              'files'),
             ('forms/native_fluorescence_contracts.py',
              'REPORT_INPUT_SCHEMA and _REPORT_LOCATORS: the same three locators as the closed form shown to '
              'whoever fills the job; the form leaves out native_comparison as a kind of tie, and what only '
              'the code adds includes the tie from place to meaning with its parent denominator, a marker '
              'occurrence present exactly for marker_percent, new keys and the single claim of a place; '
              '_definitions: a comparison may name only a returned field key, and native_reports must be '
              'empty; fluorescence_output_files: the printout is kept as it came (report_input) and what is '
              'read from it is a report_batch of its own; _required_support: an association file must be '
              'among the support inputs, the printout itself must not')),
 'leads_to': (('forms/lessons/native_fluorescence_contracts/validate_fluorescence_job/a_bundle_of_declarations_is_checked_as_a_linked_graph_before_any_data_is_read.py',
               'the graph this declaration is checked against, and how _context rebuilds it with one refusal '
               'code'),
              ('forms/lessons/protein_conservation_result_contracts/validate_conservation_arguments/one_request_with_modes_each_closed_over_its_own_fields.py',
               'the general pattern the report profile is a case of: one request keyed by a mode, each mode '
               'closed over its own fields, with what a schema cannot say checked after it'),
              ('forms/lessons/fluorescence_event_contracts/validate_event_input_request/one_module_holds_the_check_of_every_record_a_family_of_forms_passes_and_each_form_adds_only_its_own.py',
               'the result cell a tied number is finally compared in, which carries its question and its '
               'unit'),
              ('forms/lessons/fluorescence_preparation_contracts/validate_preparation_request/a_derived_measurement_set_is_requested_by_its_parent_position_and_a_closed_recipe_and_checked_for_lineage_never_for_its_result.py',
               'the declared chain of prepared data a field may be tied to before it exists'))}
