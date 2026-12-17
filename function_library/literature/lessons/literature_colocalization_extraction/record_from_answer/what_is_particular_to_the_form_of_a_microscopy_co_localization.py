LESSON = {'topic': 'The form of a co-localization experiment: where the fluorescence lies as one yes or no result and '
          'four readout numbers with their own ranges, the controls and validity checks as facts, and the '
          'system as two facts',
 'use_when': 'designing the form a model fills for a method whose result is where something lies (found '
             'together, recruited, lost without a partner) rather than how strongly it binds, where each '
             'number has its own range, look-alike numbers of controls and of other methods must be kept '
             'out, and a plain choice could not be cited by a later check',
 'files': ('credit.py',),
 'seen_in': (('literature/literature_colocalization_record.py',
              "FACTS, QUANTITIES, UNITS, IMAGING_MODES and PREPARATION_KEYS: the grader's input form the "
              'extraction is derived from'),
             ('literature/literature_colocalization_extraction.py',
              'MEANING (the fields that look alike, kept apart), RANGES, NOT_EXTRACTED, STATABLE and '
              'validate_answer'),
             ('literature/literature_leaf_extraction.py',
              'COLOCALIZATION_INSTRUCTIONS: what the method is, what it is not, and which experiment to take '
              'when a text reports several')),
 'leads_to': [('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               'how the form is derived from the record, which this lesson takes as given'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               "how a stated value's quote is checked against the text and a failing form refused"),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               'the grading side of a method whose own result is that something was seen: the '
               'colocalization_observed fact gives the direction and the numbers beside it are judged on a '
               'scale of ratios')],
 'says': 'The form asks for one experiment, in which two labelled proteins are followed by fluorescence '
         'microscopy (a fluorescent fusion, a dye-labelled purified protein or an immunofluorescence stain) '
         'and one is found where the other is, or is recruited to a site the other makes, in the native '
         'host, in a heterologous host that has neither protein, or as purified proteins in droplets, on '
         'beads or on a membrane. Its one result is the fact colocalization_observed (yes: found together or '
         'recruited; no: it stayed diffuse). Unlike the methods that report a constant it has no constant '
         'field; a fraction, a coefficient or an enrichment is never offered as one.\n'
         'Quantities and what keeps them apart. objects_counted is the number of cells, foci or droplets '
         'scored for the test condition, a whole number above 0; images, fields, embryos, wells and '
         'experiments are not this field. fraction_colocalized is a percent from 0 to 100, and 0 is allowed '
         'and means the text says that none showed it; a proportion of 1 is not converted, the field is left '
         'unavailable with the reason unit_not_in_vocabulary. pearson_coefficient is a ratio from -1 to 1; '
         'the Manders coefficients, the overlap coefficient and the intensity correlation quotient are not '
         "it. enrichment_ratio is the signal at the partner's site over the signal elsewhere (a partition "
         'coefficient or recruitment ratio), above 0, a ratio and never a percent. replicate_count is the '
         'number of independent experiments, a whole number above 0; cells and images of one experiment are '
         'not it. The fraction, the coefficient and the enrichment are each the number of the TEST '
         'condition: the same number of a control, a mutant or a deletion strain is not offered (the control '
         'enters as a yes or no fact). validate_answer adds two refusals to the shared ones, '
         'number_must_be_in_its_range (with the range) and number_must_be_above_zero. Design a form so that '
         "each number's own range is declared and refused loudly when broken, and so that the look-alike "
         "numbers a text will contain are named in the field's meaning, since a model fills what it is told "
         'the field means.\n'
         'Facts. Four are the controls: unrelated_protein_not_recruited (an unrelated protein or the tag '
         'alone), lost_without_partner (the whole partner absent: a deletion, a depletion, beads or droplets '
         'without it), lost_with_binding_region_removed (a mutant or truncation that lacks only the proposed '
         'region) and follows_partner_when_moved (the protein follows a partner that is put somewhere else). '
         "The first three are easy to mix, and each field's meaning says which look-alike is the other one. "
         'Six more are validity checks: heterologous_host and purified_proteins (stated only when the text '
         'says in what cells, or with what purified proteins, it was done), expressed_near_native_level '
         '(purified proteins have no expression level, so a statement about them is not this fact), '
         'fusion_functional, quantified_over_many_cells (one representative image is the no) and '
         'independent_experiments. Each is answered yes or no only when the text says so; silence is '
         'unavailable.\n'
         'The system is two facts and not a choice because the merged record holds no span for a plain '
         'choice, so no later check could cite one; the facts each carry the span of their quote and the '
         'directness check reads them. The imaging mode (widefield, confocal, total internal reflection, '
         'super-resolution) is a plain choice kept for the reviewer, and no check rests on it. A form should '
         'put into a fact or a quantity, with its own quote, anything a later check must read.\n'
         'What is not extracted: the two proteins and the dataset (preparations) are references to records '
         'that no passage states, so they stay unknown; the first protein later serves as the analyte key of '
         'the merger and the second as the other partner, and there is no surface. Other methods that look '
         'alike are named as not this one: resonance energy transfer, proximity ligation, split reporters, '
         'and the mobility of one protein alone; the localization of one protein with no statement about the '
         'partner is not the fact. When a text reports several co-localization experiments, the instructions '
         'take the one that tests whether the two proteins the text is about are found together.',
 'shows': 'from function_library.literature import literature_colocalization_extraction as extraction\n'
          '\n'
          "chunk = 'In E. coli expressing both proteins, 85 percent of 40 cells showed polar foci of the "
          "second protein.'\n"
          "answer = {name: {'status': 'unavailable', 'value': None, 'quote': None, 'support': None, "
          "'reason': 'not_stated_in_passage',\n"
          "                 **({'unit': None} if name in extraction.UNITS else {})} for name in "
          'extraction.field_names()}\n'
          "answer['fraction_colocalized'] = {'status': 'stated', 'value': 85, 'unit': 'percent', 'quote': "
          "'85 percent of 40 cells', 'support': 'direct', 'reason': None}\n"
          "answer['heterologous_host'] = {'status': 'stated', 'value': 'yes', 'quote': 'In E. coli "
          "expressing both proteins', 'support': 'direct', 'reason': None}\n"
          'extraction.validate_answer(answer, chunk)\n'
          "record = extraction.record_from_answer(answer, chunk, 1000, 'e1', 's1', 'a1')\n"
          '# what was not stated stays unknown; the two proteins are never extracted\n'
          "assert record['facts']['colocalization_observed']['answer'] == 'unknown'\n"
          "assert record['facts']['heterologous_host']['answer'] == 'yes'\n"
          "assert record['quantities']['objects_counted']['status'] == 'unavailable'\n"
          "assert all(ref is None for ref in record['preparations'].values())\n"
          '# a percent beyond its range is refused loudly\n'
          "answer['fraction_colocalized']['value'] = 140\n"
          'try:\n'
          '    extraction.validate_answer(answer, chunk)\n'
          "    raise AssertionError('should have been refused')\n"
          'except extraction.ExtractionRefused as refused:\n'
          "    assert 'number_must_be_in_its_range' in str(refused)",
 'runs': 'python'}
