LESSON = {'topic': "A parameter printed as a limit ('> 500 nM') stays a limit in the contrast: the ratio carries the "
          'direction (inverted when the limit is on the reference), is marked as arithmetic on the printed '
          'threshold, and is never given a confidence bound',
 'use_when': 'dividing two reported parameters when one of them is only known to be above or below a printed '
             'value, so that a later judge can use the contrast for what it is and not as an exact number or '
             'an uncertainty interval',
 'files': ('task.py',),
 'says': "A row's relation is one of eq, gt, ge, lt, le (or unreported for 'n.d.'). With one limit and one "
         "exact value, the ratio test/reference and its log keep a relation: the test arm's own relation "
         'when the reference is exact, and the inverse relation when the reference is the limit (a reference '
         "of '> 10' with an exact test of 500 gives a ratio that is '<' 50, since the reference could be "
         "larger). The value is the printed threshold's arithmetic, and the cell's status is reported_limit "
         'with bound_kind reported_limit_arithmetic. Its confidence_bound and parameter_identification_bound '
         'are null on purpose: a printed limit is not the bound of an interval on the true parameter, and '
         "the threshold is not read as the largest concentration tested, as infinity, or as 'no binding'. "
         'Dividing a limit by an exact value is therefore description, not an uncertainty-aware bound.\n'
         'Two limits give no contrast: both ratio cells are empty with two_censored_operands_unsupported, '
         "and each arm's own parameter cell survives. A limit never has a spread: a printed '> 500 ± 20' is "
         "refused when the table is read and again when the sheet is validated, and a limit arm's spread "
         'cells are empty with reported_spread_requires_point_operand.\n'
         'Use it as the template when a measurement can be reported as a limit: carry the relation through '
         'the arithmetic, invert it where the quantity sits in a denominator, and refuse to combine two '
         'limits, instead of replacing a limit by an observed point or by zero.\n'
         'Fixed numbers: none. The inverse of each relation is fixed by the arithmetic (gt with lt, ge with '
         'le, eq with eq).',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_binding_calculations '
          'import populate_binding_contrast\n'
          'def row(value, relation, ligand, index):\n'
          "    source = {'source_ref': 's1', 'artifact_ref': 'a1', 'representation': 'primary_table', "
          "'table_id': 't1',\n"
          "              'row_index': index, 'locator': {'row_index': index, 'column': 'IC50'}, "
          "'expression': 'printed'}\n"
          "    return {'value': value, 'relation': relation, 'reported_spread': None, 'origin': 'reported', "
          "'source': source,\n"
          "            'subject': 'P', 'state': 'apo', 'experiment': 'competition', 'ligand': ligand}\n"
          'def sheet(reference, test):\n'
          "    return populate_binding_contrast({'version': 'binding_parameter_extraction', "
          "'parameter_kind': 'ic50', 'unit': 'nM',\n"
          "        'uncertainty_basis': 'unknown', 'minimum_experiment_count': None,\n"
          "        'reference_rows': [reference], 'test_rows': [test]})['cells']['native_parameter_ratio']\n"
          "print(sheet(row(10.0, 'eq', 'L1', 0), row(500.0, 'gt', 'L2', 1)))\n"
          "print(sheet(row(10.0, 'gt', 'L1', 0), row(500.0, 'eq', 'L2', 1)))\n"
          "print(sheet(row(10.0, 'gt', 'L1', 0), row(500.0, 'gt', 'L2', 1)))\n",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_reader.py',
              "the printed token's relation is read here ('>', '>=', '≥', '<', '<=', '≤'); a limit with a "
              "'±' spread is refused"),
             ('literature/evolutionary_history_evidence_literature_binding_storage.py',
              'binding_cells_schema keeps both bounds as null and allows only reported_limit_arithmetic as a '
              'bound kind')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'the same principle as exact interval arithmetic, which gives every value a difference or '
               'ratio of printed limits can take'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'how the binding row reaches the Episode that asked with its confidence and parameter bounds '
               'typed null, so a printed limit cannot be read as either'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'the comparison of two printed values across the families of measurement, of which the '
               "binding contrast is one variant, with what makes the two ligands' parameters comparable"))}
