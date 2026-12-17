LESSON = {'topic': 'The record of an in-gel activity stain keeps a qualitative result with its controls as yes or no '
          'facts, three numbers, and two plain choices that no criterion reads',
 'use_when': 'designing the record a form is derived from for a method that gives no rate or constant and '
             'whose meaning is decided by controls and by how the result was assigned to its cause, where '
             'some details of the method are worth keeping for a reviewer though no check reads them',
 'files': ('task.py',),
 'with': ('unavailable', 'fact'),
 'seen_in': (('literature/literature_zymogram_record.py',
              'QUANTITIES with UNITS, CHOICES (GEL_KINDS, DETECTION_KINDS), FACTS, PREPARATION_KEYS, '
              'SUPPORTS; point, unavailable and fact'),
             ('literature/literature_zymogram_grader.py',
              'which fields are read by a question, and which only carried into the native values (the two '
              'choices, the preparations)'),
             ('literature/literature_zymogram_extraction.py',
              "the form is derived from this record: its fields, units and vocabularies are the form's")),
 'leads_to': (('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'the record shape every kind shares and how records merge'),
              ('literature/lessons/literature_spr_record/fact/the_experiments_stated_result_as_a_yes_or_no_fact.py',
               'how a yes or no fact is built and answered (no only when the text says so, silence unknown), '
               'and why every kind keeps its stated result as one'),
              ('literature/lessons/literature_zymogram_extraction/record_from_answer/the_form_for_an_in_gel_activity_stain_answers_a_control_by_its_outcome_and_keeps_look_alike_masses_apart.py',
               'how the form keeps the look-alike fields of this record apart'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_result_that_is_an_observation_fills_no_effect_and_travels_beside_the_sheet_at_its_full_value.py',
               "how the stated band becomes the direction at the in-gel stain's full value, with no effect "
               'filled and the reason for the empty effect given')),
 'says': 'One record holds one experiment, or replicate experiments reported as one result. Its result is a '
         'fact, not a number: whether an activity band was seen. The record has no field for a band '
         'intensity, a cleared area or a rate, because none is a rate, so none can be filled and later '
         'mistaken for one.\n'
         'What it keeps. Three quantities: band_mass and expected_mass in kDa and replicate_count as a '
         'count. Ten facts, each with an answer of yes, no, unknown or not_applicable, the references of its '
         'quote and a support word: the result (activity_band_detected), the controls '
         '(no_substrate_control_clean, inactive_sample_clean, positive_control_band_shown), the ways the '
         'band is assigned to the protein (deletion_sample_lacks_band, band_assigned_to_target, '
         'inhibitor_abolishes_band) and the three facts about what the band bears on (native_substrate, '
         'purified_enzyme, independent_replicates). No fact holds text: a controlled answer only. The facts '
         'about a control are answered by the outcome the passage states: yes is the standard met (the '
         'control lane free of the band, the positive control showing its band), no is the passage stating '
         'it was not met.\n'
         'Operands and facts as constructors. point makes a stated number with its unit, its measurement '
         'key, its references to quoted spans and its support word; unavailable makes a number the source '
         'did not give, with status unavailable, value None and a reason, never 0 and never left out; fact '
         'makes a yes or no answer, whose support is None when the answer is unknown or not_applicable, '
         'since there is no quote to support. The constructors default support to direct only for forms '
         "built by tests that do not go through the extraction; the extraction always passes the model's "
         "answer. The support word (direct, implied or about_something_else) is the extraction's fact about "
         'how well the quote supports the value; the grader keeps it unjudged and the converter judges it.\n'
         'What no criterion reads. gel_kind (an SDS gel from which the SDS is washed out so the enzyme folds '
         'back, or a native gel) and detection_kind (how the activity is made visible) are plain choices '
         'kept for the reviewer; a choice has its support word in choice_support but no span in the merged '
         'record, so no criterion could cite it. The enzyme preparation is the analyte_preparation_ref by '
         "the class's keys; the gel holds the enzyme but is not a surface reference, so "
         'immobilized_preparation_ref and surface_ref stay None, and no passage states a preparation '
         'reference, so the extraction leaves all four empty.',
 'shows': 'from function_library.literature.literature_zymogram_record import FACTS, QUANTITIES, UNITS, '
          'fact, point, unavailable\n'
          '\n'
          "mass = point(62, 'kDa', 'band_mass', ['span_band_mass'])\n"
          "assert mass['status'] == 'point' and mass['support'] == 'direct'\n"
          "missing = unavailable('kDa', 'expected_mass', 'not_stated_in_passage')\n"
          "assert missing['value'] is None and missing['status'] == 'unavailable' and missing['support'] is "
          'None\n'
          "assert fact('yes', ['span_a'])['support'] == 'direct'\n"
          "assert fact('unknown')['support'] is None and fact('not_applicable')['source_refs'] == []\n"
          "assert 'activity_band_detected' in FACTS and set(QUANTITIES) == set(UNITS)",
 'runs': 'python'}
