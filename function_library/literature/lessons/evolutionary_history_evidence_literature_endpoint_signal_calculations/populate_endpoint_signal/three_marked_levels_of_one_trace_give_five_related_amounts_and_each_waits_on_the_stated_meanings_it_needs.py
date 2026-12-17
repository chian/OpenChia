LESSON = {'topic': 'Three marked levels of one trace give a total change, the part a baseline accounts for, the '
          'remainder and two fractions, and each of them is made only when the meanings the Episode stated '
          'allow it, otherwise left empty with its reasons or kept apart as a conditional value',
 'use_when': 'splitting a measured change in a signal into a part explained by a baseline and a remainder (a '
             'corrected amplitude and an additional one, their fractions of the total), where the split is '
             'justified only under stated assumptions about the axis, the correction already applied and the '
             "baseline's extrapolation, and an assumption that is stipulated and not supported must not be "
             'taken for a finding',
 'files': ('task.py',),
 'with': ('endpoint_signal_cell_schema',),
 'says': 'Point: populate_endpoint_signal is a pure function from a validated extraction (the reading of '
         'three levels of one trace: a the initial level, b the baseline at the moment of addition, t the '
         'selected late level) to a sheet of cells, one for each component the parent asked for. In exact '
         'arithmetic it makes: total_amplitude s(a-t); corrected_amplitude s(a-b), what is kept under the '
         'baseline correction; additional_amplitude s(b-t), the remainder; retained_fraction (a-b)/(a-t); '
         'additional_fraction 1-(a-b)/(a-t); and the variance of each of the five (see the lesson on '
         'uncertainty). s is minus one where the ordinate increases upward, since pixel rows count downward, '
         'and plus one where it increases downward, so amplitudes are in direction-oriented pixels. It makes '
         'no threshold, grade, weight or credit: the pattern of a calculator that fills cells and judges '
         'nothing is in the lesson named below.\n'
         'The five amounts are views of one reading, not five measurements: total is corrected plus '
         'additional, corrected is the fraction times the total, the two fractions sum to one, and all share '
         'the initial reading. Every cell carries the same contribution key, made from the owners of the '
         "three points, and the returned rows say the views are not independent assays. The module's "
         'statement is that one shared native ordinate owns both numerator and denominator of a fraction.\n'
         'What each cell waits on. The Episode states nine relationships, each one value from a closed list '
         "with 'unknown' always allowed. Three apply to every cell: the axis scale must be a common affine "
         'one (so differences and ratios of positions mean something), the direction of the ordinate must be '
         'known, and the stage measured must be an endpoint amplitude and not, say, an initial rate. The '
         'total amplitude needs only these and its two points (initial and late). The other four cells also '
         'need the correction not already applied in the source (a source-corrected endpoint is not a new '
         'uncorrected one, and a correction applied twice would be counted twice, so those cells are left '
         "empty), the baseline to be the source's own displayed extrapolation (a matched control or a new "
         "fit is not what was read), and both the applicability of the baseline's extrapolation and the "
         'completion of the fast component to be supported or stated as explicit conditional scenarios. A '
         'missing point empties the cells that use it with a reason such as missing_late; a total of zero '
         'empties the two fractions. Every reason is one of a closed list, kept in the order found without '
         'repeats, and a cell that does not need the missing fact stays filled, so a valid total survives an '
         'unresolved baseline.\n'
         'Supported and stipulated are kept apart. Where baseline applicability or fast-component completion '
         "is only an explicit conditional scenario, the cell's number goes to conditional_value, not to "
         'value, its status is conditional_scenario, and its conditions name the stipulation; the total '
         'amplitude is never conditional. A stipulation is therefore never read as a supported physical '
         'correction. Two more relationships are kept without emptying anything: if the reading is said to '
         'be a nonnegative additive decomposition and an amplitude comes out negative, every cell of the '
         'sheet (the variances too) keeps its value and carries a qualification saying so; the arrangement '
         'of the contributors is returned with the sheet and no calculation turns on it. The conditions '
         'listed on a cell are those the relationships met, the same for the five amounts, not only those '
         'that cell used.\n'
         'Every cell says its formula, its meaning, its unit (direction-oriented pixels, dimensionless, and '
         'squared for variances), where its inputs came from, and what it may not be taken for (a manual '
         'reading is not a physical measurement; nothing here attributes the signal to a molecule). Exact '
         'fractions are given beside the floats. A float is the nearest to the exact value; for bounds the '
         'lower is rounded down and the upper up so the float interval holds the exact one; a value that '
         'underflows to zero or overflows has no float (value, or lower or upper, is null) and the cell '
         'lists numerical_projection_range, while its exact value stays and its status is unchanged. A '
         'malformed extraction raises; an unmet scientific condition never does, it empties cells and names '
         'why.\n'
         'Fixed numbers: the sign of one and the test for a zero total belong to the definitions; no '
         'decision of an Episode turns on any number here.',
 'shows': 'import hashlib\n'
          'from io import BytesIO\n'
          'from PIL import Image, ImageDraw\n'
          'from function_library.literature.evolutionary_history_evidence_literature_endpoint_signal_inputs '
          'import read_endpoint_signal_inputs, CONTEXT_FIELDS\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_endpoint_signal_calculations '
          'import populate_endpoint_signal\n'
          "text = b'common axis; rises upward; endpoint; not applied; source baseline; supported'\n"
          "picture = Image.new('RGB', (100, 80), (255, 255, 255))\n"
          'for y in (10, 30, 50):\n'
          '    ImageDraw.Draw(picture).rectangle([48, y - 1, 52, y + 1], fill=(20, 20, 20))\n'
          "buffer = BytesIO(); picture.save(buffer, 'PNG'); png = buffer.getvalue()\n"
          "sources = {('paper', 'original'): text, ('figure', 'original'): png}\n"
          "read_source = lambda ref, rep: {'artifact_ref': 'artifact_' + ref, 'content': sources[(ref, "
          'rep)]}\n'
          'def quote(word):\n'
          '    start = text.index(word.encode())\n'
          "    return {'source_ref': 'paper', 'representation': 'original', 'start': start, 'end': start + "
          "len(word), 'quote': word}\n"
          "def relation(value, word): return {'value': value, 'witnesses': [quote(word)], 'image_regions': "
          '[]}\n'
          "unknown = {'value': 'unknown', 'witnesses': [], 'image_regions': []}\n"
          'def point(y, meaning):\n'
          "    return {'x': 50, 'y': y, 'y_enclosure': [y - 1, y + 1], 'support_region': [45, y - 3, 56, y + "
          "4], 'maximum_rgb': 100,\n"
          "            'image_witness': {'region': [45, y - 3, 56, y + 4], 'meaning': meaning},\n"
          "            'semantic_witnesses': [quote('endpoint')], 'physical_estimate_owner': None}\n"
          "selection = {'version': 'a105_endpoint_signal_selection', 'source_ref': 'paper', 'source_kind': "
          "'primary_source',\n"
          "    'context': {name: None for name in CONTEXT_FIELDS},\n"
          "    'relationships': {'axis_scale': relation('common_affine', 'common axis'),\n"
          "        'ordinate_direction': relation('increases_upward', 'rises upward'),\n"
          "        'measurement_stage': relation('endpoint_amplitude', 'endpoint'),\n"
          "        'correction_stage': relation('not_applied', 'not applied'),\n"
          "        'baseline_basis': relation('source_displayed_extrapolation', 'source baseline'),\n"
          "        'baseline_applicability': relation('supported', 'supported'), "
          "'fast_component_completion': unknown,\n"
          "        'additive_interpretation': unknown, 'arrangement': unknown},\n"
          "    'image': {'source_ref': 'figure', 'expected_sha256': hashlib.sha256(png).hexdigest(), "
          "'width': 100, 'height': 80,\n"
          "        'panel_region': [0, 0, 100, 80], 'image_origin': 'published',\n"
          "        'points': {'initial': point(10, 'initial_trace'),\n"
          "                   'baseline_at_addition': point(30, 'displayed_baseline_at_addition'),\n"
          "                   'late': point(50, 'selected_late_trace')}},\n"
          "    'covariance_source_ref': None,\n"
          "    'requested_cells': ['total_amplitude', 'corrected_amplitude', 'retained_fraction']}\n"
          'def show(selection):\n'
          '    sheet = populate_endpoint_signal(read_endpoint_signal_inputs(selection, '
          'read_source=read_source))\n'
          "    for cell in sheet['cells']:\n"
          "        print(cell['component'], cell['status'], cell['value'], cell['conditional_value'], "
          "cell['unavailable_reasons'])\n"
          'show(selection)\n'
          "selection['relationships']['fast_component_completion'] = "
          "relation('explicit_conditional_scenario', 'supported')\n"
          'show(selection)',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_endpoint_signal_inputs.py',
              'read_endpoint_signal_inputs makes the extraction this function takes, and RELATIONSHIPS there '
              'is the closed list of the nine stated meanings'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              'the returned rows carry these cells with the relationships and the statements of what they do '
              'not establish'),
             ('literature/literature_endpoint_signal_prompt.py',
              'the instruction the Episode is given for this family: what to establish about the correction '
              'and the baseline before nominating marks'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_calculations.py',
              'the same code, made for the other kind of evidence; written in another layout, nothing '
              'differs in what it does')),
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern of the calculator of a family that this one follows: cells with reasons, and no '
               'threshold, grade or credit'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/populate_endpoint_signal/reading_error_in_a_graph_is_three_different_things_and_none_stands_in_for_another.py',
               'the reading bounds and the variances of these cells, and why both are kept apart from the '
               "experiment's own variability"),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               'how the three levels are marked on the trace and what code proves of each mark'),
              ('literature/lessons/evolutionary_history_evidence_literature_channel_calculations/populate_channel_components/a_derived_quantity_with_a_physical_meaning_is_filled_only_under_the_premise_the_source_states.py',
               'the three things an unmet premise can do to a cell (empty it, keep its number apart as '
               'conditional, or change only its label) and when a designer wants each'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/endpoint_signal_sheet_schema/a_sheet_holds_the_reading_it_was_calculated_from_and_is_checked_against_its_own_closed_form_before_it_is_returned.py',
               'the closed form of the sheet these cells go into, which the function checks its own output '
               'against before returning it'))}
