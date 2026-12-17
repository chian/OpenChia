LESSON = {'topic': 'How far the check of a saved sheet derives again: only that the saved parts belong together '
          "(kinetic, binding interaction), every value rebuilt from the saved text with the check's own "
          'table (optical), or rebuilt with the very arithmetic the reader and calculator use (ratio source)',
 'use_when': 'writing the check that a saved result of reading documents must pass when it is saved and '
             'every time it is read back, and choosing how much of it to derive again from what was saved: '
             'only the links between the parts, or each number that follows from saved text and a closed '
             "table; and whether the check shares the reader's rules or keeps its own copy",
 'files': ('task.py',),
 'says': 'Point: every family of measurement checks its saved sheet with one function over the saved parts '
         'alone: it opens no source, calls no reader, calculator or model, and refuses with an error naming '
         "the field; the family's store runs it before it saves and again on every read, and the store, not "
         'the check, keeps which operation, Episode and request made the sheet. What the check confirms as a '
         'whole is the lesson it leads to first. The families differ in one choice, how far the check '
         'derives again, and the choice decides which edits it can catch.\n'
         "Associations only (kinetic, binding interaction). The reader's rules are stated again in the other "
         'direction over the saved parts. Each saved meaning and quote equals the one selected; in kinetic a '
         "number's raw text is the slice of its quote that the selector names, and in binding an operand's "
         'expression is the quote of its first candidate; a status, flag, origin or reason must be the one '
         'the saved fields give (kinetic: an operand is conflicting, missing, point or censored by its '
         "qualification, reasons and relation; a count's reason follows from its status; binding: a meaning "
         'is source_unavailable when any of its witnesses failed). Identities are hashed again from where '
         "their passages lie (kinetic: the operand's source place and measurement id from the number's "
         'bytes, its physical id, the estimate keys; binding: the source cell id from its place in the '
         "original, each meaning's id from its dimension and passage, each physical fit id, the operand "
         'keys). No numeral or transcription is parsed again and no arithmetic is redone: a saved value is '
         'checked only for its form (a finite number; in binding also positive unless unreported), a derived '
         'cell only for its form (formula, unit, a status that agrees with its value, a reason exactly when '
         'empty), and a parameter cell must carry its operand. Both modules give the reason: the saved '
         "snapshot supplies the numeric truth and the check interprets nothing again (a count's grammar is "
         'not rerun). Binding ends by requiring the saved cells to equal native_cells of what it checked, '
         'the same function that built them. The lines below show what this depth lets through: a parsed '
         'value edited while its numeral is kept passes, where a changed numeral or a moved selector is '
         'refused.\n'
         'Rebuilt with its own table (optical). validate_optical_extraction derives again, from the saved '
         "quotes, spans, raw numerals and raw unit spellings, everything the reader derived: a number's "
         "value must equal its numeral as an exact fraction; a unit's canonical name and multiplier must be "
         "what the check's own copy of the unit table gives for that spelling; then each operand's value "
         '(numeral times multiplier), status, approximate flag, measurement, physical and owner keys, '
         'origins and reasons, the reuse groups, the converted covariance (symmetric, positive semidefinite) '
         "with its owners, the calculator's inputs and the roster of sources in order of first use, the root "
         'first. Equality is exact, and a boolean is never a number. It imports nothing of the reader: the '
         'module says it invokes no population reader, and its unit table is its own frozen copy. It also '
         'keeps books on the quotes: one artifact for each source and representation, and two quotes over '
         'the same bytes of one artifact must agree byte for byte. validate_optical_selection then projects '
         'the extraction back to the selection it must have come from (each quote without its artifact '
         'reference, which the model never named) and requires the selection kept beside it to equal that, '
         'so nothing is in the reading that the model did not select and nothing it selected is missing. '
         'What it cannot prove again it takes as saved and checks only for agreement: whether a printed '
         'value was a point or a limit, or approximate, was judged from neighbours in the paper that are not '
         "saved. The optical calculation is not in this module: the store's _validate_calculation checks the "
         'saved rate and its variance on read (formula, unit, conditions, a variance only with a known '
         'covariance) without recomputing them, and at population the module runs on the reading before the '
         'calculation is made.\n'
         'Rebuilt with the shared arithmetic (ratio source). Here the arithmetic lives in the validation '
         'module and the reader (_operand, _ratio_reading) and the calculator (_facts, _transform, '
         '_domain_transform) import it; the code says _facts is shared so that population and check cannot '
         'disagree. The check parses each kept literal again and requires the saved relation, value, exact '
         'fraction, ratio, domain, reading key and diagnostics to equal what the same functions give; every '
         "cell's value, candidates, domains, status and reason must be what the saved exact ratios give, yet "
         'no replacement sheet is built. A reading taken from prose keeps its paragraph text, so the check '
         "confirms it from that text alone, without parsing the source's markup: the expression lies inside "
         'the paragraph and holds the percentage and a label naming the variant, the subject is named in the '
         "paragraph, and the reference follows the 'of' after the expression. It goes further than the "
         'others in two places: it checks the saved outcome (closed fields, completed, the sheet among the '
         "records, the cells and flags equal the sheet's), and the sources and views it depended on (an "
         'artifact reference never carries two digests, and every view receipt comes from one run and one '
         'Episode). Its parts run at three moments: the reader validates its own output, the calculator '
         'validates its input, and the store runs the whole check inside its transaction and on every read.\n'
         "What all of them do whatever the depth: a text quote's end minus start equals the byte length of "
         'its quote; identities are hashed again from places; the cells that wait for a fitted model or a '
         'conversion not yet built are required empty with their reason (kinetic, binding, ratio source); '
         'and a meaning must hold as many distinct witnesses as its value needs, none for unknown, two for '
         'conflicting, one otherwise (kinetic, optical; ratio source asks one of a known, supported or '
         'different value; binding checks only that a failed witness made the meaning source_unavailable).\n'
         'When a designer wants which. Derive again whatever is a pure function of saved text and a closed '
         'table (a numeral, a unit spelling, an exact ratio): then an edit to the value alone is refused, as '
         'it is in optical and ratio source and is not in kinetic and binding. Take as saved, and check only '
         'for agreement, whatever needed something that is not saved (the neighbours in the paper, an image '
         "region, a count's grammar); every family does this for those parts. Share the rules with the "
         'reader and calculator, as ratio source does, when the three must never disagree: one change moves '
         'all of them. Keep a copy, as optical does, when the check is to call nothing of the reader: then a '
         "change made to the reader's table and not to the check's makes every new sheet that uses it fail "
         'the check before it is saved. Check associations only, as kinetic and binding do, when the saved '
         'snapshot is to be the numeric truth and the check is to confirm only that its parts belong to one '
         'another and to the request.\n'
         "Fixed numbers: optical's tolerance for a positive semidefinite covariance (64 x 4 machine epsilons "
         "on the matrix scaled by its largest entry) is the reader's; a reference of 24 to 64 hex characters "
         "is the shape of the library's references; a confidence level strictly between 0 and 1 and a count "
         "of at least 1 hold by the meaning of those quantities; ratio source's digits of precision belong "
         'to its arithmetic, whose lesson says them. No decision of an Episode turns on any of them.',
 'shows': 'import copy\n'
          'from function_library.literature.experimental_activity_evidence_literature_kinetic_inputs import '
          'read_kinetic_inputs\n'
          'from function_library.literature.experimental_activity_evidence_literature_kinetic_calculations '
          'import populate_kinetic_contrast\n'
          'from function_library.literature.experimental_activity_evidence_literature_kinetic_validation '
          'import validate_saved_kinetic\n'
          'from function_library.literature.experimental_activity_evidence_literature_experimental_contracts '
          'import ExperimentalContractError\n'
          '\n'
          "SRC = 'source_' + 'a' * 24\n"
          "TEXT = 'Km of the wild type was 12 mM here.'\n"
          "DATA = {(SRC, 'original'): {'artifact_ref': 'artifact_' + 'b' * 24, 'content': TEXT.encode()}}\n"
          '\n'
          'def span(piece):\n'
          '    start = TEXT.index(piece)\n'
          "    return {'source_ref': SRC, 'representation': 'original', 'start': start, 'end': start + "
          "len(piece), 'quote': piece}\n"
          '\n'
          'def meaning(value, *pieces):\n'
          "    return {'value': value, 'witnesses': [span(p) for p in pieces]}\n"
          '\n'
          "nothing = {'statistic': meaning('unreported'), 'magnitude': None, 'interval': None, 'unit': "
          'None,\n'
          "           'unit_relationship': meaning('unknown'), 'confidence_level': None, 'count': None,\n"
          "           'repetition_basis': meaning('unspecified'), 'estimate_basis': meaning('unknown')}\n"
          "operand = {'parameter_kind': meaning('Km', 'Km'), 'subject': {k: None for k in ('organism', "
          "'genotype', 'molecule', 'construct')},\n"
          "           'context': {k: None for k in ('substrate', 'preparation', 'experiment', "
          "'experimental_system', 'conditions', 'endpoint', 'normalization')},\n"
          "           'measurement_identity': None,\n"
          "           'measurement': {'number': {'witness': span(TEXT), 'number_start': TEXT.index('12'), "
          "'number_end': TEXT.index('12') + 2}, 'unit': span('mM')},\n"
          "           'qualification': meaning('reported_point', 'was 12'), 'uncertainty': nothing}\n"
          "selection = {'version': 'a105_kinetic_source_selection', 'source_ref': SRC, 'source_kind': "
          "'primary_source',\n"
          "             'numerator': operand, 'denominator': None,\n"
          "             'comparison': {k: meaning('unknown') for k in ('subject_relationship', "
          "'parameter_definition_relationship',\n"
          "                            'substrate_arrangement', 'comparison_scope', "
          "'nonintended_conditions_relationship')}}\n"
          'extraction = read_kinetic_inputs(selection, read_source=lambda ref, rep: DATA[(ref, rep)])\n'
          "calculation = populate_kinetic_contrast(extraction['calculation_inputs'])\n"
          'validate_saved_kinetic(selection, extraction, calculation)\n'
          "print('saved sheet accepted')\n"
          '\n'
          'def tried(what, change):\n'
          '    edited = copy.deepcopy(extraction)\n'
          "    change(edited['operands']['numerator'])\n"
          '    try:\n'
          '        validate_saved_kinetic(selection, edited, calculation)\n'
          "        print(what, '-> accepted')\n"
          '    except ExperimentalContractError as error:\n'
          "        print(what, '-> refused:', error.args[0])\n"
          '\n'
          "tried('printed numeral changed', lambda o: o['number'].update(raw_number='13'))\n"
          "tried('selector moved off the number', lambda o: o['number']['selector'].update(number_start=0))\n"
          "tried('parsed value changed, numeral kept', lambda o: o['number'].update(value=13.0))",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_validation.py',
              "associations only: _validate_saved_kinetic states the reader's rules again (expected_status, "
              'the count reasons in _count_selection, the hashed estimate keys) and checks a saved value '
              'only with _number; the model cells must be empty; the list of sources must be the selected '
              'source plus every source a saved quote names, once each'),
             ('literature/evolutionary_history_evidence_literature_kinetic_validation.py',
              'the same code for the other kind of evidence; only import lines differ'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_validation.py',
              "associations only: identities hashed again with _digest from places, the cells' form checked, "
              'no measurement parsed again; when the common parameter kind is not established there must be '
              'no inputs and no calculation at all; ends with the saved cells compared with native_cells'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_validation.py',
              'the same code for the other kind of evidence; only import lines differ'),
             ('literature/experimental_activity_evidence_literature_optical_validation.py',
              'rebuilt with its own table: _saved_number and _saved_unit against _units, _quantity '
              'recomputing each operand, _Witnesses keeping one artifact per source and comparing '
              "overlapping bytes, validate_optical_selection's projection"),
             ('literature/evolutionary_history_evidence_literature_optical_validation.py',
              'the same code for the other kind of evidence; only import lines differ'),
             ('literature/experimental_activity_evidence_literature_ratio_source_validation.py',
              'rebuilt with the shared arithmetic: _literal, _ratio_semantics, _facts and _transform are the '
              "reader's and the calculator's; _validate_cell compares each saved cell; "
              'validate_relative_signal_saved also checks the saved outcome'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_validation.py',
              'the same code for the other kind of evidence; only import lines differ'),
             ('literature/*_evidence_literature_kinetic_storage.py',
              'populate runs the check before saving and the read runs it on every read of the saved sheet'),
             ('literature/*_evidence_literature_binding_interaction_storage.py',
              'populate builds the cells with native_cells and checks all four parts before saving; the read '
              'checks them again'),
             ('literature/*_evidence_literature_optical_storage.py',
              "_validate_inputs runs the module's two checks; _validate_calculation checks the saved rate "
              'and variance, on read only'),
             ('literature/*_evidence_literature_ratio_source_storage.py',
              'populate runs the check inside its transaction, before the operation is saved; read runs it '
              'again'),
             ('literature/*_evidence_literature_ratio_source_inputs.py',
              'the reader imports _operand and _ratio_reading from the check and validates its own output '
              "with the check's parts"),
             ('literature/*_evidence_literature_ratio_source_calculations.py',
              "the calculator validates its input first and fills its cells with the check's _facts, "
              '_transform and _domain_transform'),
             ('literature/*_evidence_literature_optical_inputs.py',
              'the reader whose unit table, groups, covariance and reasons the optical check repeats from '
              'its own copy')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'what the check of a saved sheet confirms as a whole, and the other way in the library: '
               'comparing a saved copy with the lower sheet as its own read gives it'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_validation/witnesses/every_quoted_passage_of_a_saved_reading_is_found_by_its_shape_wherever_it_sits.py',
               'how the kinetic check and store find every saved quote without listing fields'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_interaction_validation/native_cells/an_empty_cell_has_two_reasons_why_it_is_empty_and_what_the_calculator_said.py',
               'the function that both builds the binding cells and is the standard the saved cells are '
               'compared with'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_validation/validate_relative_signal_saved/a_printed_literal_becomes_exact_bounds_and_a_ratio_of_bounds_widens_outward_to_floats.py',
               'the arithmetic the ratio source check shares with its reader and calculator'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/validate_relative_signal_source_selection/a_reading_state_must_agree_with_the_candidates_and_witnesses_the_episode_offers.py',
               'the rules of the selection, the first part the ratio source check validates'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "The custody the check leaves to the store, and the rate store's read, which derives only the "
               'interval trace and the binding records again and takes the fitted cells as saved.'))}
