LESSON = {'topic': 'Reading band intensities from a gel image: the Episode nominates the boxes and what each lane '
          'holds, code cuts the boxes from the original 8-bit pixels and corrects each band for its own '
          "lane's background, a calculator gives exact display fractions and lane contrasts over each "
          'alternative set of boxes, and the cells leave in a closed form that says nothing about molecules',
 'use_when': 'a quantity exists only as the darkness of bands in a gel or blot picture (no printed number, '
             "no table) and must become exact numbers traced to the picture's own bytes; measuring band "
             'intensity in regions of a grayscale image an Episode chose; comparing lanes of one picture '
             '(alone, with a binding protein, with the protein and a competitor) when a baseline lane may be '
             'missing and what the lanes hold may be unknown or in conflict; designing the request form, the '
             'reader, the calculator and the closed cell form of any measurement made on a picture',
 'files': ('task.py', 'episode.py'),
 'with': ('gel_arguments_schema', 'validate_gel_selection', 'validate_gel_extraction'),
 'says': 'Point. A gel is measured by splitting judgment from counting. The Episode that looked at the '
         "figure fills one closed request: where each lane's background, whole lane and bands are (as boxes, "
         'in one or several complete alternative sets), what each lane holds (each meaning with a state and '
         'the quotes that support it), and which lanes play the baseline, the protein and the competitor. '
         'Code then cuts those boxes from the original 8-bit pixels, corrects every band by the background '
         'of its own lane, and works out exact display fractions per lane and per set of boxes, contrasts '
         'between lanes, and the range of each contrast across the sets. Every number is a function of pixel '
         'bytes that the record keeps; none is typed by the model, and none is said to be an amount of '
         'molecules. The pieces: gel_arguments_schema and validate_gel_selection (the selection), '
         'gel_comparison_schema (the comparison), gel_population_schema and validate_population_arguments '
         '(the one request made of the two), read_gel_inputs (the reader), validate_gel_extraction (the '
         'check of a saved reading), populate_gel_components and validate_gel_sheet (the calculator and the '
         'check of a saved sheet), gel_cells_schema (the closed form of what leaves).\n'
         'When it is the right design. When the measure is the relative darkness of bands within one '
         'picture, as in a mobility shift or a competition between lanes. A reader belongs to a display, not '
         'to an experiment: one gel can show a binding, a competition or an activity read from a band, so '
         "the reader says nothing of which experiment it is; the lanes' meanings are nominated beside it and "
         'the grader of the experiment judges. A number printed in the text or a table is read by the '
         'printed-number reader; a bar whose height is the only record of a value needs the bar reader, '
         'which calibrates an axis from its ticks, and a gel has no axis. A quantity that needs an amount (a '
         'concentration, an occupancy) needs a detector calibration, which this measurement states it does '
         'not have.\n'
         'The request. The selection names the image (source, artifact, sha256 of the original bytes, width, '
         'height, and whether it is a primary source, a retained extraction or a synthetic fixture), eight '
         'context meanings (experiment, organism, genotype, subject, construct, system, endpoint, intended '
         'variable) and, for each lane, subject, construct, endpoint, condition and control role. Each '
         'meaning is a state (known, unknown, conflicting), a value and its quotes (source, original or text '
         'representation, start, end, the words); a known meaning needs a value and at least one quote, any '
         'other holds no value, and a control role is known only from protein_free, protein_present, '
         'competitor, reference, other. One passage is enough to keep a conflict: no minimum number of '
         'independent sources is required to retain that fact. The boxes are a list of ROI assignments, each '
         'naming afresh, for every lane of the roster in order, a background box, a whole-lane box, the '
         'bands (an id, a role of shifted, free or other, a box) and the background method, mean or median, '
         "which is the Episode's choice. A box is four integers or null; the only other integers are the "
         "picture's size and the quote spans, so no field can hold a measured value. A meaning and a box are "
         'separate nominations: the boxes carry no meaning, so they are measured whatever the lanes turn out '
         'to be. Several assignments are alternative choices of the boxes for one measurement, never '
         'repeated experiments. The comparison names the protein lane (required) and the baseline and '
         'competitor lanes (each may be null) by lane ids that must be in the selection. '
         'validate_population_arguments checks the joined request against its schema, requires finite '
         "canonical JSON, and runs the selection's own check and the comparison's own check, so the rules of "
         'each piece stay where they are made; any failure leaves as one ContractError, '
         'gel_native_arguments_invalid, with the first failure chained as its cause, so the inner code and '
         'field reach a caller only through that cause. The store runs it first when it populates, before '
         'the evidence profile is checked or any source is read, and again on the arguments saved in a '
         'payload when it reads one back.\n'
         'The reader. read_gel_inputs takes the selection and a callback read_source(ref, representation) '
         'that authorizes a source and returns its artifact reference and bytes. Every source the selection '
         'names, the image first and then each quoted passage, is read through the callback before the image '
         'is decoded, and what the callback refuses propagates as it is: a refusal of custody never becomes '
         'a finding. The bytes must hash to the stated sha256 under the stated artifact, the decoded size '
         'must be the stated size, and each quote must be found again at its span; otherwise the call is '
         'refused. Quotes authenticate that the words are at their place in the source, not that the meaning '
         'the Episode gave them is right, so a meaning stays attached to its quotes and is reported as '
         'nominated. Only an original PNG or JPEG in 8-bit grayscale mode L, one frame, upright, is '
         'measured, and no geometric or contrast transform is applied. Any other image is not refused: it is '
         'kept with status unsupported and its reason, and every box reads as unavailable with that reason, '
         'so the failure travels as data. A box that is null, empty or outside the picture is unavailable '
         'with its reason; a box that can be cut keeps its raw pixel bytes (base64), their sha256, the pixel '
         'count, the sum of gray, the sum of darkness (255 minus gray, per pixel), the minimum and maximum '
         "gray and the count of pixels at gray 0. A band's corrected signal is its darkness sum minus its "
         "pixel count times its lane's background darkness per pixel (the mean, or the median, which for an "
         'even count is the mean of the two middle values), as an exact fraction; below zero it stays below '
         'zero. The reading is stamped with a digest of itself, the interpretation basis '
         'investigating_episode_nominations, the intensity meaning selected_display_darkness_255_minus_gray, '
         'an origin (synthetic for a synthetic fixture, otherwise graph_derived) and nulls for the '
         'independent preparation count, the sampling uncertainty and the calibrated molecular occupancy. It '
         'acquires nothing and infers nothing.\n'
         'The check of a saved reading. Because each box keeps its own pixels, validate_gel_extraction '
         'recounts everything with no source and no image: the digest, the selection field by field, the '
         'image identity and the identity transforms, the decode state, the roster of sources (original '
         "first, one byte identity per artifact), the quotes, every box's summary from its pixels, that two "
         'boxes covering one pixel hold the same gray there, and the corrected signals; then the whole '
         'reading is rebuilt and must equal the saved one as canonical JSON, where 1, 1.0 and True differ. '
         'This shows consistency, not custody: a record rebuilt so that pixels, sums and a new digest agree '
         'passes, since the digest is made from the record itself; only a digest kept where an editor could '
         'not reach (expected_digest) shows these are the bytes first read. populate_gel_components runs '
         'this check on the reading before it calculates; validate_gel_sheet runs it, recomputes the sheet '
         "and refuses a saved sheet that differs (saved_gel_sheet_mismatch). The store's own read does not "
         'call either: it authenticates by digests and rebuilds the rows from the saved payload.\n'
         'The calculator. Per lane and per assignment: the shifted and the free darkness (each the sum of '
         'the corrected bands of that role; bands of role other are left out), their total, and the shifted '
         "display fraction, shifted over total; the off-band display fraction, the share of the whole lane's "
         'corrected darkness outside every declared band (only when every band lies inside the whole-lane '
         'box and none overlap; marked as a display diagnostic, not a calibrated recovery); the display '
         'black-pixel fraction, pixels at gray 0 among the selected band pixels (marked as not establishing '
         "saturation); and each lane's total relative to the protein lane's. A cell whose input is missing "
         '(overlapping bands of a role, no band of the role, a total of zero or less, a box that could not '
         'be measured) is empty with its reason, and the cells that do not need that input stay filled. '
         'Nothing is clipped: a negative corrected band, a background box that overlaps a band and a '
         'fraction outside 0 to 1 are kept and marked. Every value is an exact fraction; its float is empty '
         'with numerical_projection_range when it is not finite or rounds to zero while the fraction is '
         'not.\n'
         "The contrasts between lanes, from each lane's shifted fraction F (P protein, B baseline, C "
         "competitor): the protein-associated shift F(P) minus F(B); the competitor's residual fraction "
         '(F(C) minus F(B)) over (F(P) minus F(B)); the displaced fraction, one minus that; the factorized '
         'competitor-sensitive shift, shift times displaced fraction; and the direct competitor-sensitive '
         'shift, F(P) minus F(C). The two competitor-sensitive forms are equal wherever both exist, since '
         'F(B) cancels, and the sheet records whether they came out equal. The direct form rests only on the '
         'protein and competitor pixels, so it survives a baseline that is not named or cannot be measured, '
         'while the factorized form is then empty with its reason; the direct cell is always marked '
         'baseline_cancels_from_direct_form and, when a baseline was named, '
         'cancellation_does_not_establish_baseline_measurement, since cancelling a term is not measuring it. '
         'Protein and competitor reads that rest on the very same pixels are marked '
         'same_physical_display_measurement_reused_nondiscriminating; a protein-associated shift of exactly '
         'zero empties the ratio cells; the residual, displaced and factorized cells are marked as shared '
         'measurements, not independent evidence, and a displaced fraction outside 0 to 1 is kept and '
         'marked. A designer comparing arms where the reference arm may be missing takes the direct '
         'difference as the cell that survives, and writes the decomposition through the reference beside '
         'it.\n'
         'What the lanes mean travels beside the numbers and never stops them. Each assignment carries an '
         "interpretation: descriptive_only when every named lane's five meanings are known, each lane's "
         'control role is the one its place needs (protein_free, protein_present, competitor) and the '
         'protein and competitor lanes do not name different subjects, constructs or endpoints; unknown when '
         'a meaning is unknown, a role does not establish the meaning its place needs, or a lane is not '
         'named; conflicting when a meaning is conflicting or the two lanes state different subjects, '
         'constructs or endpoints; every reason is listed, and comparability outside the intended change and '
         'isolation of the effect are always not_established_by_display_arithmetic. The cells are computed '
         'whatever the status is.\n'
         'Across the alternative assignments each comparison cell gets an explicit range: lowest and highest '
         'of the available values, which assignments are included and which are unavailable, a status of '
         'complete, partial or no_available_values, the kind '
         'explicit_available_roi_assignment_range_not_sampling_interval, a null confidence level, and no '
         'bound on the unavailable ones. Coherent alternatives of one measurement remain alternatives of '
         'that one measurement and are never counted as repeats. The sheet adds that sampling uncertainty '
         'and detector response calibration are not supplied, that the independent preparation count is '
         'null, that one image is behind every number and independence is not established, lists '
         'calibrated_molecular_occupancy and binding_observation_likelihood as not implemented, and holds '
         'annotation_credit null. The fractions are neither molecular occupancy nor binding constants, '
         'sampling probabilities or credit; the arithmetic has no threshold and judges nothing.\n'
         "As the code stands, the per-lane step builds the black-pixel cell's dependencies with "
         '_region_dependency(image, lane, band, None), one argument fewer than that function takes (the '
         'background method), so populate_gel_components and validate_gel_sheet raise a TypeError for any '
         'lane with a shifted or free band; a lane with only bands of role other is calculated. The cells '
         'above are those the calculator is written to give.\n'
         'What leaves. gel_cells_schema is the one closed form (JSON Schema, an array of rows) of every cell '
         'a parent can receive: one row is one of nineteen components (six raw counts of a box, the '
         'corrected band darkness, seven lane cells, five comparison cells) in one of five views '
         "(raw_region, corrected_band, lane, comparison, sensitivity), with its place, its cell, the lanes' "
         'meanings as value and witness references, its numerical dependencies, its dependence, its '
         'background methods, its origin and where its numbers lie in the picture or the text. Every object '
         'requires all its fields and allows no others; units, formulas, statuses, reasons and '
         'qualifications are closed lists, and the units are only display fractions, darkness sums, pixel '
         'counts and gray levels, never an amount or a concentration; an exact value is a numerator and a '
         "denominator in text. What the numbers never claim is fixed by constants: a cell's sampling "
         'uncertainty and confidence interval can only be null; the intensity meaning, the interpretation '
         "basis, 'not supplied' calibration and sampling uncertainty, a null preparation count, the two "
         'not-implemented quantities, the not-established comparability and isolation, the same image with '
         'independence false and a baseline coefficient of 0, and the range that is not a sampling interval. '
         'A row that claims an interval, an independence, a calibrated occupancy or an isolated effect is '
         'not of the form. One form serves four uses: the report-form check admits a field bound to '
         'literature_gel_component_cells only if its schema equals this one as whole JSON; the store checks '
         'every row it projects and every set of cells returned to it against it and keeps its hash in the '
         "implementation descriptor, which is part of each saved operation's signature; the grader's inputs "
         "name it as the source of the gel namespace; and the calculator's cells are what the rows project. "
         'At the grader every gel cell gains the qualifications '
         'display_measurement_not_calibrated_molecular_occupancy and '
         'display_roi_alternatives_are_not_sampling_variance. Taken as the effect of a grading, a gel cell '
         'goes to the protein-signal grader (the corrected band darkness and the darkness sums as '
         'band_display_darkness, the lane fractions and the contrasts as band_display_fraction; the six raw '
         'counts of a box have no quantity there), except that the shifted display fraction and the five '
         'contrasts may be graded as ligand binding under the quantity band_display_fraction. The '
         'experimental-activity grader declares no protein_signal kind, so through it only that '
         'ligand-binding crossing can be graded.\n'
         'The two copies. Each file is held twice, once for each kind of evidence, and the code is the same '
         'apart from the modules its error class, plain and canonical functions and source reader come from; '
         'the comments that give reasons (a single passage keeps a conflict, the off-band diagnostic needs '
         'every band inside the whole lane, only the protein and competitor pixels are dependencies of the '
         'direct result) are written only in the evolutionary-history copy. The gel store imports the '
         'experimental-activity copies; the report-form check imports the evolutionary-history cells form; '
         "each kind's grader inputs name its own copy. The forms are equal, so nothing differs in what they "
         'do.\n'
         'Fixed numbers: 255 is what makes darkness of an 8-bit pixel; the median of an even count averaging '
         'its two middle values is the definition of a median; 0 and 1 are the zero shift that cannot be '
         'divided by and the ends of a fraction; a box is four integers and a hash 64 hexadecimal digits; '
         'the formats, the mode, the background methods, the states, roles and reasons are closed '
         'vocabularies of what the reader and calculator can state. There is no threshold, weight or cut, '
         'and out-of-range values are kept rather than repaired. Where the boxes are, which background '
         "method is used and what each lane means are the Episode's own nominations, so no number here takes "
         'a decision from it.',
 'shows': 'import hashlib\n'
          'from io import BytesIO\n'
          'from PIL import Image\n'
          'from function_library.literature.evolutionary_history_evidence_literature_gel_inputs import (\n'
          '    read_gel_inputs, validate_gel_extraction)\n'
          'from function_library.literature.evolutionary_history_evidence_literature_gel_native_contracts '
          'import (\n'
          '    gel_cells_schema, validate_population_arguments)\n'
          '\n'
          "picture = Image.new('L', (10, 20), 255)\n"
          'for x in range(10):\n'
          '    for y in (4, 5):\n'
          '        picture.putpixel((x, y), 100)\n'
          '    for y in (7, 8):\n'
          '        picture.putpixel((x, y), 200)\n'
          'buffer = BytesIO()\n'
          "picture.save(buffer, format='PNG')\n"
          'content = buffer.getvalue()\n'
          "unknown = {'state': 'unknown', 'value': None, 'witnesses': []}\n"
          "lane = {'lane_id': 'P', 'observation_id': 'oP', 'subject': unknown, 'construct': unknown, "
          "'endpoint': unknown,\n"
          "        'condition': unknown, 'control_role': unknown}\n"
          "boxes = {'lane_id': 'P', 'background': [0, 0, 10, 2], 'whole_lane': [0, 0, 10, 10], "
          "'background_method': 'median',\n"
          "         'bands': [{'band_id': 's', 'role': 'shifted', 'region': [0, 4, 10, 6]},\n"
          "                   {'band_id': 'f', 'role': 'free', 'region': [0, 7, 10, 9]}]}\n"
          "selection = {'version': 'gel_lane_selection',\n"
          "    'image': {'source_ref': 'img', 'artifact_ref': 'art', 'byte_sha256': "
          'hashlib.sha256(content).hexdigest(),\n'
          "              'width': 10, 'height': 20, 'source_kind': 'synthetic_fixture'},\n"
          "    'context': {name: unknown for name in ('experiment', 'organism', 'genotype', 'subject', "
          "'construct', 'system',\n"
          "                                           'endpoint', 'intended_variable')},\n"
          "    'lanes': [lane], 'roi_assignments': [{'assignment_id': 'a1', 'lanes': [boxes]}]}\n"
          "comparison = {'version': 'gel_competition_comparison', 'baseline_lane_id': None, "
          "'protein_lane_id': 'P',\n"
          "              'competitor_lane_id': None}\n"
          "request = validate_population_arguments({'selection': selection, 'comparison': comparison})\n"
          "extraction = read_gel_inputs(request['selection'], read_source=lambda ref, representation: "
          "{'artifact_ref': 'art', 'content': content})\n"
          "band = extraction['assignments'][0]['lanes'][0]['bands'][0]\n"
          "print(band['measurement']['pixel_count'], band['measurement']['sum_darkness'], "
          "band['corrected_signal']['exact'])\n"
          "print(extraction['image']['status'], extraction['intensity_meaning'])\n"
          'print(validate_gel_extraction(selection, extraction, '
          "expected_digest=extraction['extraction_digest']) == extraction)\n"
          "band['measurement']['sum_gray'] += 1\n"
          'try:\n'
          '    validate_gel_extraction(selection, extraction)\n'
          'except ValueError as error:\n'
          '    print(error.code)\n'
          "print(gel_cells_schema()['$defs']['Cell']['properties']['confidence_interval'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_gel_inputs.py',
              'the selection form and its check, the reader and the check of a saved reading; the comments '
              'on keeping a conflict from one passage live here'),
             ('literature/experimental_activity_evidence_literature_gel_inputs.py',
              'the same reader and checks for the other kind of evidence, differing only in the imported '
              'source reader and error class; the copy the gel store uses'),
             ('literature/evolutionary_history_evidence_literature_gel_calculations.py',
              'gel_comparison_schema, the per-lane cells, the contrasts with the direct form that survives a '
              'missing baseline, the interpretation written beside the cells, the range over assignments, '
              'validate_gel_sheet; and the _region_dependency call with one argument too few'),
             ('literature/experimental_activity_evidence_literature_gel_calculations.py',
              'the same calculator for the other kind of evidence, without the comments; the copy the gel '
              'store uses'),
             ('literature/evolutionary_history_evidence_literature_gel_native_contracts.py',
              'gel_population_schema and validate_population_arguments (one request, one refusal code) and '
              'gel_cells_schema (the closed form of what leaves); REQUEST_COMPONENTS, REQUEST_VIEWS and '
              'REQUEST_KEYS, the fields of an assignment by which the store hands up only the components, '
              "views or keys asked for; the copy the report-form check and this kind's grader inputs name"),
             ('literature/experimental_activity_evidence_literature_gel_native_contracts.py',
              'the same request check and cells form, differing only in imports; the copy the gel store and '
              "this kind's grader inputs use"),
             ('literature/evolutionary_history_evidence_literature_assay_inputs.py',
              "_Sources: the callback's authorization of each source and the check that a quote matches its "
              'span, used by the reader for the image and every quote'),
             ('literature/literature_gel_storage.py',
              'populate runs the request check, the reader and the calculator and saves once; read checks '
              'the saved arguments again and authenticates by digests without recounting; only the requested '
              'components leave'),
             ('literature/literature_gel_prompt.py',
              'what the Episode is told to nominate and what this reading never is'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'the gel namespace at the grader: the two qualifications added to every gel cell, the route to '
              'protein signal and the ligand-binding exception for band display fractions'),
             ('forms/evolutionary_history_evidence_communication.py',
              'a report field bound to literature_gel_component_cells must carry gel_cells_schema as whole '
              'JSON')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern of a reader that this is the picture form of: the model says where, code reads '
               'the number'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the pattern of a request form with places, quotes and meanings and no field for a measured '
               'number'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'the pattern of a calculator of a family: cells with reasons, no threshold, and how a cell '
               'meets the grader'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the pattern of the check of a saved sheet; the gel check differs in that it recounts from '
               'the pixels the record keeps'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "how deep each family's store goes when it reads a saved sheet back; the gel store "
               'authenticates by digests and does not count the pixels again'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'what a parent asks for and receives of these cells, and how each row gives a box as a region '
               'of the picture'),
              ('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               "what the Episode is told before it nominates the boxes and the lanes' meanings"),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'where a gel cell goes next: the grader of the quantity it measures'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'how a kind of recorded fact is registered so that a report field must carry this cells form '
               'as whole JSON'),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               'the reader of another display kept in pixels, for a value that needs an axis calibrated from '
               'ticks'))}
