LESSON = {'topic': 'A printed relative signal (a percentage of a reference, or a ratio printed in a figure) becomes a '
          'ratio only when it is printed as an exact point against the named reference; every reading of one '
          'comparison is kept as a candidate, and ratio, difference and log are one contribution that has a '
          'value only when every selected reading is resolved and they agree. Two variants: one stops at '
          'anything that is not a point, the other keeps it as a stated gap',
 'use_when': "turning a number a paper prints as a fraction or percentage of a reference (a variant's band "
             'or transcript signal against wild type, a response relative to a control) into numbers a later '
             'grader can take, when the same comparison may be printed in prose and in a figure, a printed '
             'figure may be a limit, rounded, or unreadable, readings may disagree, and nothing is known of '
             'amounts, responses or uncertainty',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. A percentage of a reference counts as a ratio only when it is printed as an exact point '
         "against the reference the Episode named: 'NUMBER% (label holding the variant)' followed, in the "
         "same sentence, by 'of REFERENCE' as the first 'of'. A limit, an approximation, the start of a "
         'range, a spread, or a different denominator is not that point. Every reading of the one comparison '
         'is kept, and three cells are worked out from them: reported_ratio (fraction), '
         'difference_from_reference (ratio less 1) and log_reported_ratio (natural log, positive branch; a '
         'ratio of zero has a ratio and a difference but no log, reason zero_reported_ratio). They are one '
         'comparison described three ways, one contribution and not three pieces of evidence. A cell has a '
         'value only when the set of readings is complete and exactly one distinct value remains; otherwise '
         'it is empty, its value_candidates hold every value read (sorted) so a receiver sees the '
         'alternatives, and its reason says why. Four more cells are always present and always empty, each '
         'naming what would fill it (calibrated_amount_ratio, amount_adjusted_effect with no unit, since a '
         'missing unit is not declared dimensionless, source_profile_log_ratio, and source_signed_index, '
         "named tanh(source_profile_log_ratio/2) and marked 'proposed'), so a reader sees what a signal "
         'ratio cannot supply. independent_preparation_count and annotation_credit are always null: several '
         'readings, or several displays of one result, never make a replicate count, and the sheet carries '
         'no grade, weight or credit.\n'
         "Why it is built so. The readers' own words: literal presence and parsing establish neither the "
         'experimental subject nor a calibrated amount, and the Episode that reads the paper owns those '
         'meanings (what the signal is, what the reference is, how the preparations were arranged); they '
         "travel beside the number as the Episode's stated, witnessed interpretation. A signal ratio is a "
         'comparability operand, not a molecular activity, a calibrated amount or a reliability grade, so '
         'judging it is left to the sheet that scores. A limit or an approximation is not an exact point, so '
         'it never passes as one. Several readings that disagree are a disagreement to show, not something '
         'code may settle by choosing: nothing downstream may average, pick a favourable reading or drop an '
         'unresolved one.\n'
         'Where it ends. Only the three calculated cells are routed to a grader, as a signal ratio, a signal '
         'difference and a log signal ratio of the protein-signal assay type; the four empty cells have no '
         'route.\n'
         'The variation: two forms of the same piece.\n'
         '1. The first form (ratio_reader and ratio_calculations) reads a paragraph and adds figure '
         'transcriptions made beforehand. read_jats_relative_percent takes the section, the zero-based '
         "paragraph among that section's own paragraphs, the subject word, the variant and the reference "
         'literal (no argument holds the number) and returns ONE reading or raises with the reason: '
         'censored_or_approximate_percent (a sign or word before the number such as less than, at most, up '
         "to, about, around, between, from, not, a tilde, plus-minus or dash, a range 'N to' or 'N and', or "
         "'or less' and 'at most' after the bracket), relative_percent_uncertainty_unsupported (plus-minus, "
         "SD, SEM, CI or 'confidence interval' in any case, between the bracket and the reference), "
         'ambiguous_comparison_reference (the reference named twice after it), '
         'relative_percent_expression_unavailable or ambiguous_relative_percent_expression (none or two that '
         "fit), a negative percentage, a subject not in the paragraph. A percentage whose first 'of' names "
         'something else is passed over, so a later percentage of the real reference can still be the one; '
         "but a qualified percentage stops the reader even when its 'of' names another thing, because the "
         'limit check comes first. The value is the percentage over 100 as a float; offsets are characters '
         "of the retained paragraph text. A sentence ends at '!', '?' or a point not followed by a digit (so "
         'a decimal stays whole): the code says it is not a general sentence parser. '
         'populate_relative_signal then takes the whole list (the prose reading and one reading for each '
         'transcribed figure label pair) and checks each against its own locator before any arithmetic: a '
         "text reading's offsets must lie in the kept paragraph and enclose exactly the expression; a figure "
         'reading needs the original image and two regions [left, top, right, bottom] that enclose '
         'something, plain printed labels, a reference label above zero, and its value must equal the '
         'numerator label over the reference label as the function divides them (visual_ratio_mismatch), so '
         'its number comes from the printed labels and not from a number typed beside them. Only whole '
         'copies of a reading collapse; two readings that differ in any field are both kept, which is how '
         "two different values read at one place show as a conflict (the code's comments: a text description "
         'cannot make two different readings of one exact locator independent, and one original image region '
         'is one reading location even if copied into different transcriptions). Its statuses: no reading '
         '(no_ratio_observations); a reading whose value is None (source_measurement_unavailable), which '
         "makes the status 'unavailable' even when the known values disagree "
         '(incomplete_conflicting_representations), because a set known to be incomplete cannot be shown as '
         "the whole set; a complete set that disagrees is 'conflicting' (source_representation_conflict). "
         'candidate_set_complete says which. This calculator does not check that the readings are of one '
         'comparison: its caller establishes that, so a reading of another quantity handed in would show as '
         "a conflict. The family's store never hands in a None reading: its prose reading has a value or the "
         'call stops, and a transcription always gives one. Values are compared as floats, so the same ratio '
         'printed two ways can disagree in the last digit (7% and labels 0.7 over 10 give the candidates '
         "0.06999999999999999 and 0.07). The empty cells' reasons are amount_calibration_unreported, "
         'response_model_unreported and uncertainty_model_unreported.\n'
         '2. The source form (ratio_source_inputs and ratio_source_calculations) reads, in one request, '
         'prose and printed figure values the Episode nominated from its own image view, and keeps every '
         'state as an answer instead of stopping. read_relative_signal_source_inputs reuses the first '
         "reader's patterns (_PERCENT, _LIMIT_PREFIX, _RANGE_PREFIX, _sentence_end, _contains_literal) for "
         'prose, but where the first form raises over what the paragraph or its sentence holds (a qualified '
         'or doubtful percentage, two of them, none, a missing subject or section, a paragraph that is not '
         'there, an article with entity declarations), this one keeps the representation with the diagnostic '
         'jats_expression_capability_partial, no reading and a parse status of partial: a limit of this '
         "reader's finite grammar is told apart from a source that could not be read at all "
         '(source_dependency_unavailable, when the callback raises a missing-file, input/output or timeout '
         'error) and neither is a finding that the paper lacks the number. Its prose grammar differs from '
         "the first reader in what it checks first: a percentage whose first 'of' does not name the "
         'reference once is passed over before any limit check, so a qualified percentage of another '
         'denominator does not stop it; and its spread check looks only for plus-minus and the upper-case '
         'SD, SEM and CI. The number is the printed digits as an exact fraction (a percentage divided by 100 '
         'exactly), so two printings of one ratio are compared exactly. A figure value is typed by the '
         "Episode as the quote of a region of its own view; code authenticates the view's bytes and the "
         "region's geometry and parses the literal, never the literal against the pixels; a printed limit "
         "('<5') is kept as a bound with a domain and no point (reason reported_limit_not_point); a pair of "
         'printed signals is divided only when the Episode states, with witnesses, that they share a scale, '
         'and the denominator is shown to be positive. The stated reading state (exact, ambiguous, '
         'unreadable, conflicting) must agree with the candidates offered. '
         'populate_relative_signal_from_source then decides from all selected representations together (the '
         'function _facts, which the check of the saved sheet calls too, so building and checking cannot '
         'disagree): the roster is resolved (selected_roster_resolved) only if every representation is '
         'stated, with an authenticated witness, to be the same single reported quantity, is exact (or '
         'prose), is parsed, and every reading has a domain; the point candidates are complete '
         '(point_candidate_set_complete) when, besides, no reading is a limit; a conflict '
         '(known_source_conflict) is a representation stated conflicting, or two certain representations '
         'whose exact ratios differ. A representation of a different quantity is not a conflict: it leaves '
         'the roster unresolved. A cell has a value only when the candidates are complete, there is no '
         "conflict and one exact ratio remains; otherwise it is empty, its reason the conflict's where there "
         'is one (incomplete_conflicting_representations when the roster is also unresolved) and otherwise '
         "the first cause found, and 'conflicting' only where the roster is otherwise resolved. Its "
         'value_candidates hold the exact ratios of the representations stated to be of this comparison '
         'only. reported_domains keeps, reading by reading, the interval each printed literal allows (a '
         'domain of reported values, not a confidence interval). A display read twice counts once, readings '
         'being told apart by where each was read, its exact ratio and its domain. Each calculated cell is '
         "conditional on the Episode's interpretation of the comparison, and on the nominated pair where a "
         'pair is used. The four empty cells say calibrated_amount_conversion_unimplemented, '
         'functional_response_conversion_unimplemented and observation_model_unimplemented: a capability '
         'this route does not have. When a zero is among conflicting readings, the first form names '
         "zero_reported_ratio on the log cell, this form keeps the conflict's reason; both leave the log "
         'empty.\n'
         'Which a designer wants. The first form where the sentence takes this one form, the whole reading '
         'must be an exact point or none, and any figure has been transcribed beforehand into a record code '
         'can check against the original image; there a figure only ever adds to a paragraph reading and a '
         'figure that differs from the text shows as a conflict, not a replacement. The source form where an '
         'Episode examines the paper and its figures itself, the number may be printed only in a figure, a '
         "limit, an ambiguous or an unreadable reading is itself worth returning (the family's instruction: "
         'unknown, censored, contradictory and partial outcomes remain useful), several representations may '
         'turn out to be of different quantities, and the same ratio printed in two forms must be recognised '
         'as one. Neither form reads a spread: the first refuses a sentence that states one, the source form '
         "keeps it as a partial row with no value (and, its check being narrower, takes 'sd 2' or a "
         'spelled-out confidence interval for an exact point), and both say numeric uncertainty is not read '
         'here.\n'
         'Copies. The experimental-activity copies of these four files are the same code as the '
         'evolutionary-history ones; only their import lines differ, and they carry no comments.\n'
         'Fixed numbers: the 100 of a percentage, the 1 of the difference, the natural log and the half in '
         'the index are definitions of the cells; the four coordinates of a region are the form of a region; '
         "the source form's digit limit of a parse (the interpreter's integer-string limit, 4300 when that "
         'limit is turned off) only reports an enormous exponent out of range instead of expanding it. No '
         'decision of an Episode turns on any of them.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_ratio_reader import '
          'read_jats_relative_percent\n'
          'from function_library.literature.evolutionary_history_evidence_literature_ratio_calculations '
          'import populate_relative_signal\n'
          'from function_library.literature.evolutionary_history_evidence_literature_ratio_source_inputs '
          'import read_relative_signal_source_inputs\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_ratio_source_calculations '
          'import populate_relative_signal_from_source\n'
          '\n'
          'def article(sentence):\n'
          '    return \'<article><body><sec id="s1"><p>\' + sentence + \'</p></sec></body></article>\'\n'
          '\n'
          'def first_form(sentence):\n'
          "    source = {'source_ref': 'src_paper', 'artifact_ref': 'a', 'xml': article(sentence), "
          "'representation': 'synthetic_fixture'}\n"
          "    return read_jats_relative_percent(source, section_id='s1', paragraph_index=0, "
          "expected_subject='D12A',\n"
          "                                      variant='D12A', "
          "reference_literal='wild-type')['observations'][0]\n"
          '\n'
          'def source_form(sentence):\n'
          '    xml = article(sentence).encode()\n'
          "    unknown = {'status': 'unknown', 'value': None, 'witnesses': []}\n"
          "    fields = ('subject', 'variant', 'reference', 'organism', 'genotype', 'construct_variant', "
          "'construct_reference',\n"
          "              'preparation_variant', 'preparation_reference', 'experiment', 'condition', "
          "'endpoint', 'normalization',\n"
          "              'signal_kind', 'reference_role', 'arrangement', 'signal_use')\n"
          '    quote = sentence.encode()\n'
          "    witness = {'kind': 'text', 'source_ref': 'src_paper', 'representation': 'original',\n"
          "               'start': xml.index(quote), 'end': xml.index(quote) + len(quote), 'quote': "
          'sentence}\n'
          "    selection = {'version': 'relative_signal_source_selection', 'source_ref': 'src_paper',\n"
          "        'comparison': {name: dict(unknown) for name in fields},\n"
          "        'representations': [{'representation_id': 'r1', 'kind': 'jats_percent',\n"
          "            'selection': {'source_ref': 'src_paper', 'section_id': 's1', 'paragraph_index': 0, "
          "'expected_subject': 'D12A',\n"
          "                          'variant': 'D12A', 'reference_literal': 'wild-type'},\n"
          "            'comparison_relation': {'value': 'supported', 'witnesses': [witness]},\n"
          "            'physical_measurement': dict(unknown), 'reference_measurement': dict(unknown)}]}\n"
          '    extraction = read_relative_signal_source_inputs(selection,\n'
          "        read_source=lambda ref, representation: {'artifact_ref': 'artifact_' + 'a' * 64, "
          "'content': xml},\n"
          "        read_view=lambda ref: None, evidence_origin='synthetic_fixture')\n"
          "    cell = populate_relative_signal_from_source(extraction)['cells']['reported_ratio']\n"
          "    return extraction['representations'][0]['parse_status'], cell['value'], cell['status'], "
          "cell['unavailable_reason']\n"
          '\n'
          "prose = first_form('D12A gave 45% (D12A) of wild-type signal.')\n"
          "cells = populate_relative_signal([prose])['cells']\n"
          "print(cells['reported_ratio']['value'], cells['log_reported_ratio']['formula'], "
          "cells['calibrated_amount_ratio']['unavailable_reason'])\n"
          "cell = populate_relative_signal([prose, dict(prose, value=0.5)])['cells']['reported_ratio']\n"
          "print(cell['status'], cell['value'], cell['value_candidates'])\n"
          "cell = populate_relative_signal([prose, dict(prose, value=None)])['cells']['reported_ratio']\n"
          "print(cell['status'], cell['value_candidates'], cell['unavailable_reason'])\n"
          'try:\n'
          "    first_form('D12A gave about 45% (D12A) of wild-type signal.')\n"
          'except Exception as error:\n'
          '    print(error)\n'
          "print(source_form('D12A gave 45% (D12A) of wild-type signal.'))\n"
          "print(source_form('D12A gave about 45% (D12A) of wild-type signal.'))",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_calculations.py',
              "the first form's calculator: _source checks each reading against its own locator (text "
              'offsets, figure labels divided again), _validate collapses only whole copies, '
              'populate_relative_signal keeps the sorted known values as candidates and names a value only '
              'for a complete set with one value; the four empty cells and their reasons'),
             ('literature/experimental_activity_evidence_literature_ratio_calculations.py',
              'the same calculator for the other kind of evidence; only the import lines differ'),
             ('literature/evolutionary_history_evidence_literature_ratio_reader.py',
              "the first form's reader: _PERCENT, _LIMIT_PREFIX, _RANGE_PREFIX and _sentence_end define a "
              'printed point; read_jats_relative_percent gives one reading or raises with the reason, the '
              'limit check before the denominator check'),
             ('literature/experimental_activity_evidence_literature_ratio_reader.py',
              'the same reader for the other kind of evidence; only the import lines differ'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_inputs.py',
              "the source form's reader: _jats_matches reuses the first reader's patterns but checks the "
              'denominator first; read_relative_signal_source_inputs keeps a paragraph it cannot read as '
              'jats_expression_capability_partial; _available_call turns a missing, failed or timed-out '
              "source into 'unavailable'; _image_locator and _view_bytes authenticate a view and a region; "
              '_reading_key names where a reading was read; _parse_status says parsed, partial or '
              'unavailable'),
             ('literature/experimental_activity_evidence_literature_ratio_source_inputs.py',
              'the same source reader for the other kind of evidence; only the import lines differ'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_calculations.py',
              "the source form's calculator: _component_facts gives each cell its value, candidates, "
              'domains, status and reason from the shared facts; populate_relative_signal_from_source adds '
              'the three flags'),
             ('literature/experimental_activity_evidence_literature_ratio_source_calculations.py',
              'the same source calculator for the other kind of evidence; only the import lines differ'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_validation.py',
              '_facts decides resolved, complete, conflict, the one point and the reason, for the calculator '
              'and the saved check alike; _literal, _operand and _ratio_semantics parse a literal into an '
              'exact fraction and bounds and divide a pair; _LIMITS gives the four empty cells their '
              'reasons; _validate_extraction checks a saved prose reading again from the saved paragraph '
              'alone, without opening the source: the expression at its offsets, the variant in its bracket, '
              "the subject, and the reference after the first 'of'"),
             ('literature/evolutionary_history_evidence_literature_ratio_storage.py',
              "the first form's store: populate reads the paragraph, builds one reading per transcribed "
              'label pair and hands the list to populate_relative_signal'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_inputs.py',
              'EFFECT_ROUTES: only reported_ratio, difference_from_reference and log_reported_ratio of both '
              'sheets reach a grader'),
             ('literature/literature_ratio_source_prompt.py',
              'the instruction the Episode is shown for the source form: establish the comparison before '
              'interpreting a ratio, keep limits and alternatives, never invent a value')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               "The whole path of the source form, from the Episode's form through the reader, the "
               'calculator and the saved check to the cell a grader takes.'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_restoration/the_calculator_of_a_family_fills_cells_and_judges_nothing.py',
               'What every calculator of a family does alike: a closed input, an explained empty cell, and '
               'no threshold, grade or credit.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_validation/validate_relative_signal_saved/a_printed_literal_becomes_exact_bounds_and_a_ratio_of_bounds_widens_outward_to_floats.py',
               'How the source form turns a printed literal into exact bounds and a ratio of bounds, with '
               'the floats rounded outward.'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_storage/LiteratureRatioRepository/one_call_saves_the_prose_reading_and_the_figure_readings_of_one_comparison_as_one_sheet.py',
               'The store of the first form: how one call saves the prose reading and the figure readings as '
               'one sheet and names the comparison by three records.'),
              ('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_number/a_printed_number_is_read_by_code_from_the_place_an_episode_named_and_the_text_around_it_decides_whether_and_as_what.py',
               "The paragraph intake both prose routes take from the article reader: how an article's "
               "declarations are checked, how a paragraph's own words are flattened with captions, figures "
               'and tables left out, and which markup is refused.')]}
