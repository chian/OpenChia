LESSON = {'topic': "An amount is read from the source's bytes, its unit only if the whole unit was selected, and the "
          'two keys that say which printed number and which physical measurement it is',
 'use_when': 'building the reader of a reported concentration or mass amount from a document, where the '
             'model selects the passages and their meanings, code reads the number and converts the unit '
             'exactly, and a number that is printed twice or measured once must be known to be one '
             'measurement',
 'files': ('task.py', 'episode.py'),
 'with': ('amount_arguments_schema',),
 'says': 'Point: read_amount_inputs is the reader of the amount family (the pattern, the closed form with no '
         'field for a number and the reading of every number from the bytes, is in the two lessons on the '
         "reader and its request form; this lesson is what is particular to amounts). From the model's "
         "closed arguments and the sources it returns, for a numerator and a denominator, each amount's "
         "value in a canonical unit, its status, bound, approximation, origin and keys, the model's meanings "
         'each tied to its quotes, and the inputs the calculator takes.\n'
         'The form (amount_arguments_schema): every property is required and an unknown is a stated choice. '
         'A quantity may be null (the amount was not found). A quantity holds eight literals as quotes or '
         'null (subject, construct, preparation, stock, method, reported basis, condition, and the passage '
         'that identifies the measurement), one measurement (the numeral selected by its character positions '
         'and the unit selected as its own passage), and four meanings chosen from fixed lists with their '
         "quotes: the amount's role (a target mass estimate, a total protein mass estimate, a nominal "
         'molecule amount), its kind (measured, estimated, nominal), its qualification and its basis. The '
         'qualification says how the source reported the amount, never how exact the measurement is: a '
         "selection of 'reported point' cannot override a limit or an approximation the text itself shows, "
         "so the approximation flag is true when the number's own text or the source's qualification says "
         "so, and an unresolved qualification stays unknown. A meaning needs one quote, 'conflicting' needs "
         "two different ones and 'unknown' none. The reported uncertainty is a kind (sd, sem, ci, untyped, "
         'unreported, unknown) with the statement that shows it; an approximate estimate is not an error, '
         'and the kinds are never merged. Above the quantities: the source, its kind, the experiment, the '
         'intended change, the comparison kind, the pair relationship, the stock relationship and an '
         'optional retained covariance source.\n'
         'The number is read by the reader that rate families already use, for its guards (signed scalars, '
         'limits, approximation, an uncertainty taken for a point), without giving the amount any rate role; '
         "the meanings of the amount remain this reader's.\n"
         'The unit is converted only from a table of known spellings by exact fractions, into one canonical '
         'unit of each dimension: mg/ml (from mg/mL, g/L, ug/ml, mg/L, g/ml and written forms with a '
         'negative exponent) and uM (from uM, nM, mM, M), with micro written as u or the Greek letters. An '
         "amount's origin is 'derived' when its unit's multiplier is not 1 (g/L and mg/mL spell the same "
         "unit, so they stay 'reported'); a spelling not in the table leaves the value empty with "
         'unsupported_source_amount_unit, and a number with no unit with source_amount_unit_unreported, so '
         'nothing is converted by guess. A unit selected only in part is refused '
         '(partial_source_amount_unit): letters or unit symbols directly before the selected passage, or '
         "after it something that continues the unit (a slash, an exponent, a following 'per' and a physical "
         "unit such as mg or min). 'mg/ml per Bradford analysis' names a method, so it passes. If the number "
         'is followed on the page by a printed unit that differs from the selected one, the reader refuses '
         '(source_amount_unit_mismatch), and one that is not an amount unit it knows (a percent, a mole '
         'count) is refused too; a unit given once in a shared header stays an interpretation the model '
         'selects.\n'
         'Two keys, and why: the measurement key is made from the exact position of the numeral in the '
         'source, so the same printed number read twice is one measurement; the physical observation key is '
         'made from the passage the model named as identifying the measurement, so a measurement printed in '
         'two places can still be known to be one; an owner key joins the measurement key to the meanings. '
         'The calculator refuses a pair that shares either key as a reused observation, and a retained '
         'covariance must name these keys.\n'
         "The covariance: given only as a retained JSON source that names the amounts' order, measurement "
         'keys, physical keys, owner keys and the raw units, which must all equal what was read '
         '(amount_covariance_owner_or_unit_mismatch otherwise); its entries are converted to the canonical '
         "units by the product of the two amounts' scales, and the covariance's own origin and variance "
         'status are the ones the calculator receives. Without one, the status is unknown. Nothing composes '
         'a covariance or supposes zero dependence.\n'
         'Fixed numbers: none takes a decision. The unit table is equivalences; the quotes needed for a '
         'meaning (none, one, two) follow from what each choice claims.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_completion_time_inputs.py',
              "reuses this reader's _interpret, _saved_interpretation and _keys for its own meanings: the "
              'checks of a quoted meaning are the same piece in every family'),
             ('literature/evolutionary_history_evidence_literature_amount_calculations.py',
              "what the reader's calculation inputs become: the cells and the reasons that name each missing "
              'relationship')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the pattern of the reader that this one is built on'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'why the form has places and meanings and no number'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'what the calculator does with the amounts, their keys and covariance'),
              ('literature/lessons/evolutionary_history_evidence_literature_amount_inputs/validate_amount_extraction/a_saved_extraction_is_checked_by_deriving_again_from_what_it_kept.py',
               'how what this reader returned is checked later without reading a source'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/only_a_rate_may_be_a_limit_or_approximate_its_spread_and_count_must_be_plain_points.py',
               'the shared reader of one printed number that this reader uses for its guards: which '
               'qualifiers make a limit or an approximation, and what is refused as part of an expression, '
               'an interval or a cut token'))}
