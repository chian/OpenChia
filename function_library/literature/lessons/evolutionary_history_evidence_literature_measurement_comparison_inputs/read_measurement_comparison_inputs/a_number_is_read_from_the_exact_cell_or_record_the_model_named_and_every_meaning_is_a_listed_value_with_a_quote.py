LESSON = {'topic': 'The reader of a comparison: five named estimates, each number read from the cell or record the '
          'model pointed at, each meaning a value of a closed list with its quote, and what cannot be used '
          'as a point kept with its reason',
 'use_when': "turning a model's selection of two (or more) published estimates from tables or labelled "
             'records into controlled operands for a comparison, where the same printed number must not be '
             'mistaken for another, where a table row or a record must really contain the number, its label '
             'and its unit, and where non-detections, ranges, bounds and unknown meanings must stop '
             'arithmetic rather than be guessed',
 'files': ('task.py',),
 'with': ('measurement_comparison_selection_schema',
          'measurement_comparison_extraction_schema',
          'measurement_comparison_calculation_inputs_schema',
          'measurement_comparison_covariance_schema'),
 'says': 'Point: read_measurement_comparison_inputs(selection, read_source=...) is the reader of the '
         "comparison family. The model's part ends at saying where and what: for each of five roles it "
         "selects a quantity; code reads the number, its unit and its meaning from the source's own bytes. "
         'The reader/calculator/store split, the form with no field for a number, and the cell fields are in '
         'the pattern lessons on the reader and on the form of a reader request; this lesson is what is '
         'particular to a comparison.\n'
         'The five roles. left and right are the two estimates compared. epsilon_signal, epsilon_nuisance '
         'and nuisance are used only by the optical correction (two extinction coefficients and the measured '
         'amount of an interfering species); a role not selected is null and only the cells that need it are '
         'empty. Beside the roles the selection holds the assertion the comparison bears on, fourteen '
         'relationships between the two estimates (construct, preparation, protocol, endpoint, denominator, '
         'sampling, validity of each side and so on), the common quantity with a conversion for each side, '
         'an optional common model and optical model, the references of any covariance documents, and the '
         'list of cells wanted.\n'
         "Every meaning is a value of a closed list in which 'unknown' is a choice (and 'conflicting' in "
         "nearly all; the printed statistic of a spread has 'unspecified' and 'unreported' instead), given "
         'with the quotes that support it: the kind of quantity, the scale of the estimator (a direct rate, '
         'a fitted asymptote, a reported mean...), the semantics (a reported point estimate, a '
         'non-detection, a negligible value), the qualification (a reported point, rounded after a fit, '
         'approximate in the source), the normalization (per protein mass, per assayed molecule...), each '
         'relationship, each model declaration. Every quote is checked against the source at the offsets it '
         'gives, and a quote that does not match raises: a bad quotation is never repaired. A quote '
         'establishes custody of the text, not the meaning; the meaning is the chosen value.\n'
         'How a number is bound. The model gives the passage, the character positions of the numeral inside '
         'it, and the labels (a row label, a quantity label, a unit), each as a quote. Code turns the '
         'positions into byte positions, refuses a span that lies inside markup or half an entity (a printed '
         'statistic only), and reads the token: a non-detection mark (ND, not detected) is kept as '
         'unresolved with the reason native_nondetection_not_point, a range as a range with '
         'range_arithmetic_unimplemented, a bound (less than, at most, more than, at least) as a bound with '
         'bounded_arithmetic_unimplemented, and an ordinary numeral as an exact fraction. A numeral too '
         'large or too small to show as a finite float is kept unresolved (numerical_model_range). The same '
         'printed numeral always has the same owner key, made from its artifact and byte span, so two '
         'selections of one number are one measurement; and the model can name a physical identity and '
         'dependency quotes that join owners, so two roles that are one physical estimate are known to be '
         'one (if two roles with the same owner or physical identity read as different values, units or '
         'meanings, the read raises physical_owner_value_conflict).\n'
         'Where it must sit. In a table layout the numeral must lie in one cell, the row label in a cell of '
         'the same row and in an earlier column, and the quantity label and unit must be associated with '
         'that cell by the shared table rules; otherwise the read raises comparison_source_row_mismatch. In '
         'a labelled-record layout the whole record must hold the numeral, the labels and the unit, and once '
         'those are blanked out no other unassigned number may remain in the record '
         '(ambiguous_comparison_record_numbers): a narrow record cannot borrow another magnitude. Labels '
         'must come from the same retained source and representation as the numeral, and the quantity label '
         'is required.\n'
         'What stops arithmetic without raising. A non-detection or negligible semantics, an unknown or '
         'conflicting semantics, an unresolved qualification, a unit that cannot be made canonical '
         '(unsupported_unit), and a normalization that does not belong to the unit (a unit per milligram of '
         'protein with a normalization other than protein mass gives denominator_not_common) are reasons '
         'written on the quantity. Later steps empty exactly the cells that use it. An extinction '
         'coefficient whose quantity kind is not an extinction coefficient is given '
         'source_semantics_unknown.\n'
         'The printed spread. The reader keeps a reported SD, SEM or interval, its unit, confidence level '
         'and count of repeats, each with its meanings and quotes, and raises on a spread whose statistic '
         'and representation disagree (a magnitude or interval where none is reported, a magnitude for an '
         'interval statistic, an interval or confidence level for a statistic that is not an interval). Its '
         'stated meaning is always that it is a reported spread and not a joint covariance of estimates; the '
         'comparison cells never turn it into one.\n'
         'Fixed numbers: none. The unit scales and the recognition of the non-detection marks are the '
         "reader's definition of what a printed token means, not a choice of an Episode.",
 'seen_in': (('literature/literature_measurement_comparison_prompt.py',
              'the instruction under which the model fills this selection; it states that an identical unit '
              'does not establish an identical estimand and that an assumed coefficient is never divided by '
              'silently'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'the request form of the store wraps this selection and adds the windows of context the caller '
              'wants returned')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               'the whole path this reader is the second step of, from the model filling the selection to '
               'the saved cell a judge reads'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'what every reader of a family does, which this lesson does not repeat: witnesses checked '
               'against the bytes, meanings from closed lists, a key for each measurement read'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'why the selection holds places, quotes and listed meanings and has no field where a measured '
               'number could be typed'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/read_measurement_comparison_inputs/a_unit_is_made_canonical_from_the_source_and_a_conversion_between_endpoints_is_a_ratio_of_printed_coefficients.py',
               'how the unit of each estimate is made canonical and how a conversion between two detected '
               'endpoints is read from coefficients printed in the source'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/read_measurement_comparison_inputs/a_covariance_document_is_read_exactly_and_kept_only_if_it_fits_the_estimates_it_names.py',
               'how the covariance documents the selection names are read, and when one is kept as an '
               'unavailable block with its reason'))}
