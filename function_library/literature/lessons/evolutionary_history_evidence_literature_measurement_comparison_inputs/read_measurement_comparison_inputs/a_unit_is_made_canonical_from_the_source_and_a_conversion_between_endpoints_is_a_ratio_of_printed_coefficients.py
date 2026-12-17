LESSON = {'topic': 'A printed unit is made canonical by an exact scale from the source, a unit the paper defines in a '
          'sentence is read from that sentence, and a conversion between two detected endpoints is the ratio '
          'of two coefficients printed in the source',
 'use_when': 'putting reported rates on one scale before comparing them: when papers print the same kind of '
             'rate in different units (nmol or umol, per mg or per ug), when a paper defines its own unit of '
             'activity in words, and when the two reports detect different species of one reaction so that '
             'one must be expressed as the other by a stoichiometric coefficient that the source must state',
 'files': ('task.py',),
 'says': 'Point: in read_measurement_comparison_inputs a unit and a conversion are never assumed. Each is '
         'read from the source through a quote the model names, turned into an exact fraction, and checked '
         'against the number it belongs to; what cannot be established is kept with a reason and empties '
         'only the cells that need it.\n'
         'Units of the rate roles. The model selects the unit as a quote (or as a source-defined unit, '
         'below). The shared rate-unit reader maps its printed form (micro, nano or milli amounts, per '
         'minute or per second, per milligram, a concentration per minute) to one of four canonical units '
         '(umol/min/mg, umol/min, uM/min, per_min) by an exact scale; a unit it cannot map is kept as '
         'unsupported_unit. Two forms are added here: a rate printed in nanomoles per minute per microgram '
         'is dimensionally one micromole per minute per milligram, so it takes that canonical unit with '
         'scale one and keeps its printed form; and the explicit unit printed with a number is checked '
         'against the unit selected for it. The unit chosen for the common quantity must equal the canonical '
         "unit of each estimate, and each estimate's normalization must be the one that unit expects (a rate "
         'per milligram is per protein mass), or the estimate is not put on the common scale.\n'
         "A unit the paper defines in a sentence. A source-defined rate unit is selected as the unit's own "
         'quote and the quotes of the clause that defines it (the bridge phrase, the amount, the amount '
         'unit, the time unit, the detected species and the entity the definition concerns, with the amount '
         'as a selected numeral). Its scale is amount times amount-unit scale times time scale, taken from '
         'those words. The shared reader of defined units accepts the grammars it knows; this reader adds '
         'one reversed wording (formation or reduction of a species was defined as one unit) once the shared '
         "reader's checks of amount, time, entity and gaps have all passed and it has refused only the "
         'bridge; any other bridge is refused (defined_unit_bridge_unsupported). No quote is rewritten to '
         'look like a sentence the shared reader supports. An extinction coefficient is read against its own '
         'unit table (only mM^-1cm^-1 is canonical) and may not be defined as an activity unit.\n'
         'A conversion between endpoints. When the two reports detect different species of one reaction, '
         'each side has a conversion in the common quantity. Its kind is identity, a fixed reaction scale, '
         'or unresolved; it carries the direction (same, opposite, unknown, conflicting) and a support '
         'status, each a listed value with quotes. An identity conversion has multiplier one when it is '
         'supported in the same direction, and must carry no coefficient (a selected coefficient raises). A '
         "fixed-reaction-scale conversion needs the reaction's own quote and two coefficients, the one for "
         'the detected species and the one for the common species, each either a numeral selected in the '
         'source or the implicit unit coefficient one (which must say so exactly and carry support quotes); '
         'the multiplier is the common coefficient over the detected coefficient, and both must be positive. '
         'A coefficient that is a bound, a range, approximate or unresolved is read and kept but not used, '
         'so no multiplier is made and the cells that need it say so (uncertain_conversion_unimplemented, or '
         'endpoint_conversion_unknown or conflicting). The coefficient keeps with it the whole visible field '
         'it was printed in, so qualifiers beside it stay in the record. An opposite direction is named '
         'unimplemented.\n'
         "Why: the comparison's task text tells the model to identify the reaction direction, the "
         'stoichiometric coefficients and the experimental support for a conversion, and never to divide '
         'silently by an assumed coefficient; here the number that does the dividing can only come from a '
         'printed numeral or from the stated unit coefficient, and the model has no field in which to type '
         'one.\n'
         'Fixed numbers: the scale of a source-defined unit divides by one million to express a picomole '
         'count as micromoles; it is the definition of the unit, not a choice. The unit the selection names '
         'for the common quantity is one of the four above (its schema lists no other). No decision of an '
         'Episode turns on them.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_comparison_calculations.py',
              'converted_left and converted_right multiply the canonical value by this multiplier and are '
              'empty if the unit differs from the common unit or the conversion was not made'),
             ('literature/evolutionary_history_evidence_literature_partner_defined_units.py',
              'the shared reader of a unit defined in a sentence, which this reader calls first and extends '
              'by one wording')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/a_rate_unit_is_one_the_table_knows_or_one_the_source_defines.py',
               'the rate-unit table and the check of the unit printed beside a number, which this reader '
               'calls for the rate roles'),
              ('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_rate_unit/a_printed_unit_is_one_whole_token_from_a_closed_table_converted_by_an_exact_scale_and_a_unit_with_no_fixed_size_only_through_its_printed_definition.py',
               'the shared reader of a unit a paper defines in a sentence, whose sentence shapes this reader '
               'extends by one wording'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/two_reports_of_one_quantity_are_put_on_one_scale_and_compared_in_steps_each_open_only_under_what_it_needs.py',
               'where the multiplier is used: the converted values and the comparison cells that open only '
               'on a conversion supported in the same direction'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_comparison_inputs/validate_measurement_comparison_extraction/a_saved_extraction_is_valid_when_every_value_unit_conversion_and_key_is_derived_again_from_its_own_selection.py',
               'how a saved unit scale and multiplier are checked later by deriving them again from the '
               'selection'),
              ('literature/lessons/experimental_activity_evidence_literature_measurement_comparison_calculations/populate_measurement_comparison/the_path_of_a_comparison_from_a_models_selection_to_a_cell_a_judge_reads.py',
               "the whole path of a comparison this reading is part of, from the model's selection to the "
               'saved cell a judge reads'))}
