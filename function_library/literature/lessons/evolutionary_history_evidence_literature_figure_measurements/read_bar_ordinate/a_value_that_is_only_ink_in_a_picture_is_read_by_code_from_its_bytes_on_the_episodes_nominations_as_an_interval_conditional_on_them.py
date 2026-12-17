LESSON = {'topic': "A value that exists only as ink in a picture is read by code from the picture's own bytes on what "
          'the Episode nominated, and comes back as an interval that holds only if those nominations are '
          'right, as an empty cell with its reason when the picture does not give it, and, for two readings, '
          'as a difference taken between their interval ends',
 'use_when': 'a quantity exists only in a figure (the height of a bar, a mean and its error caps, a level on '
             'a plotted trace) and a later calculation needs it as a number; digitizing a chart so that '
             "every value can be recounted from the image's bytes; choosing how much of the axis the Episode "
             'must quote, what stops the call and what is kept as a state, how transparency is treated, and '
             'whether code finds the edge or the Episode marks it',
 'files': ('task.py', 'episode.py'),
 'with': ('compare_ordinate_cells',),
 'says': 'Point. Where a value exists only as ink, nobody types the number. The Episode that has looked at '
         'the picture nominates where and what: the region, the colour of the bar (a lowest and a highest '
         "red, green and blue) or how dark ink must be, how large a share of the region's width a row must "
         'match, how many rows make a run, how many pixels the edge may be off by, which edge carries the '
         "value, two points of the axis, the unit and the scale. Code then reads the picture's own bytes: it "
         'decodes them strictly, counts pixels, finds the one edge and carries it through the straight line '
         'of the axis in exact fractions. What comes back is a value with an interval, marked as read off a '
         'picture (origin graph_derived, bound kind conditional_digitization_not_confidence_interval): the '
         'interval says how far the edge may be off by the nominated tolerance if the region, colour, ticks, '
         'unit and scale are what the Episode said, and nothing about how the experiment would vary between '
         'repeats. A request that does not hold is refused naming the field; a value the picture does not '
         'give is an empty cell with one reason, never a guess; a difference of two readings is taken '
         'between the opposite ends of their intervals.\n'
         'Why it is built so. The thresholds that decide what counts as the bar are fields of the request '
         'and never numbers of the reader, because the Episode is the one that has seen this figure. Where '
         'one colour range and one region do not isolate the bar, the reader gives no number and shows what '
         "it found (the runs and the reason); what to change is the Episode's next nomination, and the "
         'reader does not guess to get through. A reader belongs to a display, not to an experiment: a bar '
         'plot can carry a binding, an interaction or a rate result, so the reader holds no threshold or '
         "grade, and a cell that goes on to grading is judged by the grader of the experiment's own kind "
         "(the modules' own words: selections, calibration and tolerance are the caller's digitization "
         "assumptions, and no experimental or biological inference is made); the recipe reader's cells, "
         "literature_figure_cells, are a namespace no grader's inputs take. What the bars mean, how often "
         'they were repeated and what spread was printed are words the Episode supplies, never read from '
         'pixels.\n'
         'The same in every reader that finds an edge. For each row of the region the pixels whose three '
         'values all lie in the nominated ranges are counted; a row qualifies when that count is at least '
         "the nominated share of the region's whole width (compared as exact fractions); a run is a maximal "
         'stretch of qualifying rows at least the nominated number long. Exactly one run is a bar: none '
         'gives no number (no bar pixels), several give ambiguous, and no reader picks the tallest or the '
         'first. Because a row is judged against the whole width, the region should hold the one bar, and '
         "the share is set for the region's width, not the bar's. A run that reaches the region's end on the "
         'measured side has no visible end and gives no number. Row y covers y to y+1, so a top edge sits at '
         'y+1/2 and its bounds are y minus the tolerance and y+1 plus it. The value and its bounds are the '
         'axis line at those rows, worked in exact fractions and turned to floats only at the end, the value '
         'to the nearest, the lower bound down and the upper up, so that the float interval always holds the '
         'exact one; a number too large for a float empties the cell with its reason. Every reader decodes '
         'the same strict way: PNG or JPEG, one frame, grey, RGB or RGBA, an orientation tag of 1 (no '
         'rotation is applied, so the stored rows are the rows), a PNG that ends with its whole closing '
         "chunk (the code's comment: the decoder's own check stops before that chunk's check value and can "
         "accept a truncated one), and a decoder's size warning taken as a failure. The image's sha256 is "
         'kept with every reading. In every reader a region, a box or an axis row that does not lie inside '
         'the picture is a wrong request and is refused, never kept as a state.\n'
         'What was adjusted, member by member, and when a designer wants it.\n'
         'The bare digitizer, read_bar_ordinate (two copies, differing only in where the error class is '
         'imported). Every nomination is a plain number, the axis included: two calibration points, each a '
         'pixel row and the value there, that differ in both, and a unit from a closed list of three '
         '(relative_turnover_percent, arbitrary_signal, nanomolar). It reads only the top edge, the edge of '
         "a mean drawn as a bar that grows upward: a run that starts on the region's first row is "
         "truncated_mean_edge, and a run that reaches the region's bottom passes unremarked. It drops the "
         'alpha channel and counts the colours as stored. It refuses, naming the field, a malformed '
         'selection and any picture it cannot decode as stored (malformed_image, unsupported_image_format '
         'and the like). It does not check that the tolerance bounds stay inside the image, and it cannot '
         "see the axis, so that the axis is linear is its caller's statement. Use it where the axis numbers "
         'are already settled and kept, and a failure of the file should end the call.\n'
         'The difference, compare_ordinate_cells (same file). Each cell is checked as the digitizer could '
         'have made it, and the two must carry one unit name (ordinate_unit_mismatch is raised otherwise; '
         "nothing is converted). The value is first minus second, the lower bound the first's lower minus "
         "the second's upper, the upper bound the first's upper minus the second's lower: the widest "
         'difference the two intervals allow, assuming nothing about how their errors relate. A difference '
         'of two relative_turnover_percent is written relative_turnover_percentage_points. A missing reading '
         "gives missing_ordinate and nothing is computed from the one that remains; the result's origin is "
         'derived, so it cannot be fed back in as a reading. Whether the two bars share an axis, a figure or '
         'a condition is left to the caller.\n'
         'The reader from a recipe file, read_figure_inputs. The selection of each picture, its plain-number '
         'calibration included, lives in a retained JSON file that the request names (data_source_ref); the '
         'request itself holds only references and quoted words and no number (figure_population_schema). '
         'The file is parsed from its bytes with no duplicate key and no number that is not finite, its axis '
         "must be 'linear' (nothing else is accepted), and it gives up to two pictures, each read by the "
         'bare digitizer, and their difference. A second picture not given leaves the second bar and the '
         'difference empty with second_ordinate_unreported; two different units leave the difference empty '
         'with ordinate_unit_mismatch instead of raising. The design (how the two arms stand, what is '
         'contrasted, the endpoint, the normalization, whether the two bars are one physical measurement, '
         "each repeat's count, kind and the kind of spread printed) is in closed words, each list with a "
         "member for not knowing, and the spread's number has no field at all, so a pixel interval can never "
         'be read as a printed spread. Each quoted word is re-found at its bytes, and whatever the source '
         'callback refuses passes through and stops the call. Use it where the picture selections are fixed '
         'in a file kept as a source and the Episode supplies only what the bars mean.\n'
         'The reader of a mean and its error caps, read_summary_figure. It runs each of three features (the '
         'mean, required; the upper and the lower cap, each optional) through the bare digitizer with a '
         'calibration that maps pixels to themselves, keeps only the runs, and calibrates once itself, so '
         'one pair of ticks applies alike to the mean and both caps. A feature of kind top_edge takes a '
         "bar's top edge; run_center takes the middle of one horizontal cap, halfway between its run's top "
         'and bottom, with limits half a pixel either side plus the tolerance. Its axis may be drawn '
         "'linear' or 'log10' (the ticks must then be positive, and the line runs between their logarithms); "
         'its docstring keeps that display apart from whether the statistic itself lies on a log scale. It '
         'adds two reasons: truncated_error_cap for a cap whose run reaches the bottom of its region, and '
         "pixel_tolerance_outside_image; a cap whose run starts on its region's first row is reported "
         'truncated_mean_edge, as the digitizer underneath says it. The arithmetic is in decimals of 100 '
         'digits, handed back as decimal text and as floats, the value to the nearest and the limits pushed '
         'one step outward. Units come from a closed list of eight. Whether a cap is a standard deviation, a '
         'standard error or an interval end is not read from the picture; its caller says it. Use it where '
         'an error bar is read with its mean, or the axis is logarithmic.\n'
         'The fuller reader of a bar, read_controlled_response_rate_figure. No fact of the axis is a bare '
         'number: each tick and the unit is a quotation with a state the Episode chooses (exact, ambiguous, '
         'unreadable or conflicting, with its candidates, and the request is refused if state and candidates '
         "disagree), taken either from the paper's text, re-found at its byte span and passed through the "
         "family's text reader of numbers, or from a region of the image, the Episode's own transcription, "
         "authenticated only by the image's bytes and the region's geometry. Only an exact label is parsed; "
         "a tick must be a plain number; the unit must be a rate unit of the reader's table, and a "
         'multiplier written in or around it (x10^3) is refused; the scale must be known and linear, resting '
         'on text that is exactly one of a closed list of phrases, whole and not negated, or on an image '
         'region; a logarithmic or nonlinear axis is recorded and gives no number; two ticks at one row or '
         'of one value give none either. It reads either edge (upper or lower) and only notes a run clipped '
         'on the side not measured. It measures a region only if every pixel of it is fully opaque, in the '
         'stored image and in its original (graph_nonopaque_roi), and only if the bounds lie inside the '
         'image. It keeps custody: a crop must equal its stated region of the original (a crop that does not '
         "is a wrong request and stops the call), each source is read once through the caller's callback, "
         'and only a file that is not there or cannot be reached (no such file, an input or output failure, '
         'a timeout) is kept as unavailable; any other callback error, a refused permission among them, '
         'stops the call. A picture that fails the strict decoding is kept as a state of that image, its '
         'byte hash stays in the record, and the nominations that rest on text are still read. The reading '
         'takes the first state that applies of dependency unavailable, conflicting, ambiguous, unreadable, '
         'unsupported and graph digitized, and only the last carries a number. The operand is marked '
         'approximate and graph_derived in the native rate unit, a value in the base unit of its dimension '
         "is added for display, and the reading's identity is a hash of the whole record. Use it where the "
         'axis facts must themselves be read off the source and could be misread, so that a misread tick, a '
         'hidden multiplier or a log axis withholds the number instead of becoming a confident wrong one, '
         'and where one unusable picture should be one more fact among several readings rather than the end '
         'of the call.\n'
         'Its two copies differ in one line: the approximate tick. In the copy for evidence of experimental '
         "activity, a tick quoted from the text with an approximation word directly before it ('about 9') "
         'calibrates the axis at its printed number: the text reader is called with approximate_point=True, '
         'a parameter that exists for figure axis ticks only, and the check on the approximate flag is gone. '
         "No diagnostic names the word and the interval is not widened, so the error of 'about' is one the "
         'interval does not hold. The copy for evidence of evolutionary history refuses such a tick '
         '(graph_tick_literal_unsupported) and the axis stays uncalibrated. Both refuse a bound, an '
         'interval, a negated or composite comparator and an approximation word after the number, and both '
         'hold an image-region tick to the plain-number form. A designer chooses by whether an approximate '
         'tick may stand as a known point of the axis: taking it lets such a figure be read and carries the '
         'unrecorded error into the value; refusing it withholds every number from that figure. The code '
         'gives no reason for it: its only comment says the parameter is for figure axis ticks only.\n'
         'A level on a plotted trace, read_endpoint_signal_inputs and then populate_endpoint_signal (two '
         'copies of each, the same code). Here code does not look for the edge: the Episode marks each of '
         'three points of one trace (initial, baseline at addition, late) as a pixel x and y, with an '
         'optional enclosure of y (the reading error it allows itself), a support box and a darkness '
         'threshold (maximum_rgb). Code proves only that the picture is the one named (its sha256 and size '
         'must equal those given), that every mark lies inside the panel and its boxes, and that ink is '
         'there: a pixel counts when its largest channel is at most the threshold, a picture with alpha is '
         "first composited on white, and a fully transparent pixel never counts (the code's comment: "
         'dropping alpha would let an invisible dark pixel authenticate an alleged visible trace). A box '
         'with no ink makes that point unavailable. Every failure of one part (the picture, a point, a '
         "quotation, the covariance, a source the callback refuses) is kept as that part's error and the "
         'other parts stay read; the store that supplies the callback raises a refused access afterwards. A '
         'malformed form, or a mark or box outside its panel, still stops the call before any source is '
         'read. The form has integers that are positions and no field for the quantity. The owner of each '
         'point is made from the picture, its artifact and the pixel, so two roles marked at one pixel are '
         'one reading; each of the nine stated relationships (the axis scale, the direction of the ordinate, '
         'the stage measured, the correction, the baseline and others) needs its quotations or image boxes, '
         "none for 'unknown', two distinct for 'conflicting', one for any other value. No axis is "
         'calibrated: the amounts are differences of pixel rows, in direction-oriented pixels, and their '
         'ratios are dimensionless; every one of the amounts waits on the axis being stated common affine. '
         'The bounds come from the enclosures, over every corner with one reading for a level used twice, '
         'under the bound kind manual_reading_enclosure_not_confidence_interval, and a variance comes only '
         'from a covariance a source supplied. Use it where the level is a point on a curve, not the end of '
         'a filled bar.\n'
         'Three choices run through the members. Transparency: dropped (the bare digitizer and the two '
         'readers built on it), required to be absent (the fuller bar reader), or composited on white with '
         'invisible pixels never counting as ink (the trace). A picture that cannot be decoded: a refusal '
         '(the bare digitizer and the readers built on it) or a state of one part among several (the fuller '
         'bar reader and the trace). The axis: plain numbers trusted as given, quotations withheld unless '
         'each is exact, or no axis at all, the amounts staying in pixels.\n'
         'Fixed numbers: none takes a decision. The half pixel is the geometry of rows; 255 is the top of an '
         '8-bit channel and the white of the composite; 274 is the number of the orientation tag; the twelve '
         'closing bytes of a PNG are what a whole file ends with; the 100 digits and the one outward step '
         'only keep the arithmetic sound. The colour range, darkness threshold, share of width, rows, '
         "tolerance, region and edge are the Episode's, in the request. The closed lists of units, phrases "
         "and reasons are what each reader can state exactly, and a state other than exact is the request's "
         'field for anything outside them.',
 'shows': 'from io import BytesIO\n'
          'from PIL import Image, ImageDraw\n'
          'from function_library.literature.evolutionary_history_evidence_literature_figure_measurements '
          'import (\n'
          '    compare_ordinate_cells, read_bar_ordinate)\n'
          'from function_library.literature.literature_summary_figure_reader import read_summary_figure\n'
          'from function_library.literature import '
          'evolutionary_history_evidence_literature_controlled_response_figure_inputs as refusing_copy\n'
          'from function_library.literature import '
          'experimental_activity_evidence_literature_controlled_response_figure_inputs as '
          'approximating_copy\n'
          '\n'
          'def png(picture):\n'
          '    buffer = BytesIO()\n'
          "    picture.save(buffer, 'PNG')\n"
          '    return buffer.getvalue()\n'
          '\n'
          'def bar(top):\n'
          "    picture = Image.new('RGB', (20, 40), (255, 255, 255))\n"
          '    ImageDraw.Draw(picture).rectangle([5, top, 14, 39], fill=(200, 30, 30))\n'
          '    return png(picture)\n'
          '\n'
          '# the bare digitizer: every nomination is a plain number in the selection\n'
          "selection = {'roi': {'left': 0, 'top': 0, 'right': 20, 'bottom': 40}, 'rgb_min': [150, 0, 0], "
          "'rgb_max': [255, 80, 80],\n"
          "             'minimum_row_fraction': 0.4, 'minimum_run_rows': 3, 'edge_tolerance_pixels': 1,\n"
          "             'calibration': {'first': {'pixel': 39, 'value': 0}, 'second': {'pixel': 0, 'value': "
          '100},\n'
          "                             'unit': 'relative_turnover_percent'}}\n"
          "tall = read_bar_ordinate(bar(10), selection)['cell']\n"
          "short = read_bar_ordinate(bar(25), selection)['cell']\n"
          "assert tall['lower'] < tall['value'] < tall['upper']\n"
          "assert tall['bound_kind'] == 'conditional_digitization_not_confidence_interval'\n"
          '# a bar cut off by the top of its region gives no number, only its reason\n'
          "cut = read_bar_ordinate(bar(0), selection)['cell']\n"
          "assert cut['value'] is None and cut['unavailable_reason'] == 'truncated_mean_edge'\n"
          '# the difference of two readings is taken between the opposite ends of their intervals\n'
          "difference = compare_ordinate_cells(tall, short)['cell']\n"
          "assert abs(difference['lower'] - (tall['lower'] - short['upper'])) < 1e-9\n"
          "assert difference['unit'] == 'relative_turnover_percentage_points'\n"
          "assert compare_ordinate_cells(tall, cut)['cell']['unavailable_reason'] == 'missing_ordinate'\n"
          '\n'
          '# the same counting, for a mean and the centre of one error cap, on a logarithmic axis\n'
          "picture = Image.new('RGB', (30, 60), (255, 255, 255))\n"
          'ImageDraw.Draw(picture).rectangle([5, 30, 24, 59], fill=(200, 30, 30))\n'
          'ImageDraw.Draw(picture).line([10, 20, 19, 20], fill=(30, 30, 200))\n'
          'def feature(kind, top, bottom, low, high):\n'
          "    return {'kind': kind, 'roi': {'left': 0, 'top': top, 'right': 30, 'bottom': bottom}, "
          "'rgb_min': low, 'rgb_max': high,\n"
          "            'minimum_row_fraction': 0.2, 'minimum_run_rows': 1, 'edge_tolerance_pixels': 0.5}\n"
          'summary = read_summary_figure(png(picture), {\n'
          "    'calibration': {'scale': 'log10', 'unit': 'CFU_per_mL', 'first': {'pixel': 59, 'value': 1}, "
          "'second': {'pixel': 0, 'value': 1000}},\n"
          "    'mean': feature('top_edge', 25, 60, [150, 0, 0], [255, 80, 80]),\n"
          "    'upper_error': feature('run_center', 10, 25, [0, 0, 150], [80, 80, 255]), 'lower_error': "
          'None})\n'
          "mean, cap = summary['features']['mean'], summary['features']['upper_error']\n"
          "assert mean['status'] == cap['status'] == 'populated' and cap['value'] > mean['value'] > 1\n"
          '\n'
          "# the fuller reader: ticks, unit and scale are quoted; one copy takes a tick printed 'about 9', "
          'the other withholds the number\n'
          "picture = Image.new('RGB', (60, 100), (255, 255, 255))\n"
          'ImageDraw.Draw(picture).rectangle([10, 40, 29, 89], fill=(30, 60, 200))\n'
          "paper = b'The upper tick of the axis is labelled about 9 in the legend.'\n"
          "sources = {('@page', 'original'): png(picture), ('@paper', 'text'): paper}\n"
          "read_source = lambda ref, representation: {'artifact_ref': 'artifact-' + ref, 'content': "
          'sources[ref, representation]}\n'
          "mark = lambda region, quote: {'kind': 'image', 'image_id': 'fig', 'region': region, 'quote': "
          'quote}\n'
          "exact = lambda region, quote: {'status': 'exact', 'candidates': [mark(region, quote)], "
          "'fragments': []}\n"
          "nine = paper.index(b'9')\n"
          "request = {'version': 'controlled_response_rate_figure_selection',\n"
          "    'images': [{'image_id': 'fig', 'source_ref': '@page', 'original_source_ref': '@page', "
          "'mapping': None}],\n"
          "    'measurement': {'kind': 'linear_bar', 'image_id': 'fig', 'terminal_edge': 'upper',\n"
          "        'bar_selection': {'roi': {'left': 5, 'top': 20, 'right': 35, 'bottom': 90}, 'rgb_min': "
          "[0, 0, 150], 'rgb_max': [80, 120, 255],\n"
          "                          'minimum_row_fraction': 0.5, 'minimum_run_rows': 3, "
          "'edge_tolerance_pixels': 1},\n"
          "        'axis': {'first': {'pixel': 89, 'tick': exact([0, 85, 8, 95], '0')},\n"
          "                 'second': {'pixel': 20, 'tick': {'status': 'exact', 'fragments': [], "
          "'candidates': [\n"
          "                     {'kind': 'text', 'source_ref': '@paper', 'representation': 'text', 'start': "
          "nine, 'end': nine + 1, 'quote': '9'}]}},\n"
          "                 'unit': exact([40, 0, 60, 8], 'umol/min'),\n"
          "                 'scale': {'status': 'known', 'kind': 'linear', 'basis': "
          "'image_episode_interpretation',\n"
          "                           'witnesses': [mark([0, 15, 8, 95], 'linear')]}}}}\n"
          'taken = approximating_copy.read_controlled_response_rate_figure(request, '
          'read_source=read_source)\n'
          "assert taken['measurement']['reading_status'] == 'graph_digitized'\n"
          "assert taken['operand_projection']['origin'] == 'graph_derived' and "
          "taken['operand_projection']['approximate'] is True\n"
          'withheld = refusing_copy.read_controlled_response_rate_figure(request, read_source=read_source)\n'
          "assert withheld['measurement']['reading_status'] == 'unsupported' and "
          "withheld['operand_projection']['value'] is None\n"
          "assert 'graph_tick_literal_unsupported' in [d['code'] for d in withheld['diagnostics']]\n",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_figure_measurements.py',
              'read_bar_ordinate and compare_ordinate_cells: the plainest form of the count of rows, the row '
              'geometry, the exact line and the outward floats, and the difference between interval ends'),
             ('literature/experimental_activity_evidence_literature_figure_measurements.py',
              'the same two functions; only the import of ContractError differs. This is the copy '
              'literature_figure_inputs calls'),
             ('literature/literature_summary_figure_reader.py',
              'read_summary_figure: each feature through the bare digitizer with a calibration of pixels to '
              'themselves, top_edge and run_center, one calibration for all three, the log10 axis, '
              'truncated_error_cap and pixel_tolerance_outside_image, the 100-digit decimals'),
             ('literature/literature_figure_inputs.py',
              'read_figure_inputs: the selection read from a retained recipe file, only a linear axis '
              'accepted, two bars and their difference, second_ordinate_unreported and '
              'ordinate_unit_mismatch kept as empty cells, the design in closed words; '
              'figure_population_schema, the request with no number'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_figure_inputs.py',
              "read_controlled_response_rate_figure: _validate (each label's state and candidates), "
              '_count_bar_runs, _strict_decode, _Context (custody; only no such file, input or output '
              'failure and timeout kept as unavailable), _literal (an approximate tick refused), _scale, '
              '_graph_unit (a multiplier refused), _pixels (either edge, the opaque region, bounds inside '
              'the image) and the order of the states'),
             ('literature/experimental_activity_evidence_literature_controlled_response_figure_inputs.py',
              'the same reader; the one difference is in _literal, where _number is called with '
              "approximate_point=True and the approximate flag is no longer checked, so 'about 9' calibrates "
              'the axis at 9'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_inputs.py',
              "read_endpoint_signal_inputs: the Episode's marks taken as the reading, the sha256 and size of "
              "the picture checked, ink counted by darkness with alpha composited on white, each part's "
              "failure kept as that part's error"),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_inputs.py',
              'the same code for the other kind of evidence; only imports differ'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_calculations.py',
              'populate_endpoint_signal: amounts as differences of marked rows with no calibration, bounds '
              'over every corner of the enclosures, the bound kind '
              'manual_reading_enclosure_not_confidence_interval'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_calculations.py',
              'the same code for the other kind of evidence; only imports differ'),
             ('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              '_number: approximate_point, False by default, for figure axis ticks only'),
             ('literature/evolutionary_history_evidence_literature_rate_native_inputs.py',
              '_number without that parameter: an approximation word before a quoted number is refused'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_source_inputs.py',
              '_read_graph hands the fuller bar reader only the sources the Episode selected and keeps its '
              'whole result; _validate_graph works the ordinate, the bounds, the projection and the identity '
              "out again from a saved reading's exact fractions and refuses one that differs"),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'BarSelection, AxisLiteral, AxisScale and GraphMeasurement: the form the Episode fills for the '
              'fuller bar reader, each nomination a closed field'),
             ('literature/literature_controlled_response_prompt.py',
              'what the Episode is told of this route: keep the uncertainty of reading a graph apart from '
              'sampling uncertainty and invent no numerical precision; nominated linear mean-bar images, not '
              'text recognition, gels or other graph types'),
             ('literature/literature_perturbation_summary.py',
              "_entry, called by read_summary_measurements, calls read_summary_figure with an entry's "
              "selection, refuses a trace whose unit differs from the entry's, and takes what the caps are "
              'from the entry'),
             ('literature/literature_figure_storage.py',
              'LiteratureFigureRepository.populate calls read_figure_inputs with a callback that authorizes '
              'each source, and compares the sources the reader touched with the ones it expected'),
             ('literature/literature_figure_prompt.py',
              'FIGURE_TASK, what the Episode is told before it chooses pixels: find the mean fill edge, the '
              'axis scale and the units first; keep conditional digitization bounds apart from a printed SD, '
              'SEM or confidence interval; return the raw plotted values and the signed difference without '
              'renormalizing percentages'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              'populate supplies the callback to the trace reader and raises a refused access after the '
              'reading')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern these readers vary: the Episode says where and what, code reads the number from '
               "the source's bytes; here the source is a picture with no text span to take"),
              ('literature/lessons/literature_figure_inputs/figure_population_schema/the_request_holds_references_and_quoted_words_and_the_design_is_in_closed_words_that_each_allow_not_knowing.py',
               'the request of the recipe reader, which holds no number, and its design words, each list '
               "allowing 'not known'"),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/populate_endpoint_signal/three_marked_levels_of_one_trace_give_five_related_amounts_and_each_waits_on_the_stated_meanings_it_needs.py',
               'what the three marks of a trace become, and which stated meanings each amount waits on'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/populate_endpoint_signal/reading_error_in_a_graph_is_three_different_things_and_none_stands_in_for_another.py',
               "the trace's reading bounds, a supplied covariance and the experiment's own variability, kept "
               'as three things'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_owner_calculations/populate_controlled_response_owner/a_controlled_response_is_summed_over_the_physical_measurements_its_arms_are_and_one_pair_of_arms_is_the_same_sum_cut_to_two.py',
               'where a digitized interval goes next: it stays a range through the sum of a controlled '
               'contrast'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_population/populate_controlled_response/every_reading_and_every_nominated_way_of_reading_the_experiment_is_worked_out_apart_and_a_cell_is_unaffected_only_when_all_agree.py',
               "how the fuller bar reader's reading sits beside an arm's text readings, and why a bar is "
               'never the reading designated to stand for the arm'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'what a row of a bar reading carries up to a parent: fixed fields saying its bounds are '
               'digitization and not a confidence interval, and no region or pixel'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               'the reader of a picture where a printed cell is transcribed by the Episode instead of '
               'measured, and the custody of images, crops and quotations that the fuller bar reader builds '
               'on'),
              ('literature/lessons/evolutionary_history_evidence_literature_gel_inputs/read_gel_inputs/a_gel_is_measured_from_boxes_the_episode_nominates_and_worked_out_into_display_fractions_that_say_nothing_about_molecules.py',
               'a picture read by the darkness of nominated boxes instead of by an edge'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_inputs/read_assay_inputs/a_printed_number_is_a_point_only_if_its_surroundings_say_so.py',
               'where the value is printed in the text: the same refusal of bounds and approximations for a '
               'printed number'))}
