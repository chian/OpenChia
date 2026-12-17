LESSON = {'topic': 'The calculator of a family of measurement: exact arithmetic on what the reader read, one cell per '
          'component, each cell saying its formula, its origin, what it rests on and why it is empty; no '
          'threshold, grade or credit',
 'use_when': 'turning measurements read from documents into derived numbers (differences, ratios, log '
             'ratios, fractions, variances) that a later scoring step will judge, so that a missing fact '
             'leaves an explained empty cell and the calculation itself decides nothing',
 'files': ('task.py', 'credit.py'),
 'says': "Every family's calculator (<evidence>_literature_<family>_calculations.py; here the intervention "
         "family's populate_source_restoration) is a pure function from the reader's output, and for some "
         'families a separately supplied model, to a sheet of cells, one per named component. A cell holds '
         'its value, its unit, its status (populated, unavailable; some families add conflicting or a '
         'reported limit), its formula, its origin (reported, derived, graph derived, synthetic, or proposed '
         "for a convention), its unavailable reason from the family's closed list, and the conditions it "
         "rests on (conditional_on, from the family's closed list); families with printed limits or "
         'approximations add the threshold, the relation and an approximate flag.\n'
         'What every calculator does alike. It validates its input into a closed, detached copy and refuses '
         'a malformed one loudly (an error with a code and the field). An unmet scientific prerequisite '
         'never raises (the one exception is the balance calculator of a fixed data file, which refuses the '
         'whole sheet when a quantity it divides by is not positive): it empties exactly the cells that need '
         'it and names why, and every cell that does not need it stays filled, so a valid single parameter '
         'survives a missing comparison arm. A comparison of two arms is made only when the stated '
         'relationships allow it (here a validated ratio scale, the same endpoint and two distinct '
         'measurements; in the kinetic family the same molecule and construct, the same parameter '
         'definition, separately assayed substrates and, where conditions are said to be common, matched '
         'conditions); the same measurement in both arms is a reused or conflicting observation, never a '
         'contrast. Arithmetic is exact on fractions of the printed numbers, and a result that cannot be '
         'shown as a finite float is unavailable with numerical_model_range. Derived representations of one '
         'comparison (the ratio, its log, an index made from them) are marked as one contribution, not '
         'separate evidence, in the kinetic family; the sheets of several families (active site, amount, '
         'binding and others) also carry an annotation credit and an independent preparation count, both '
         "null. The intervention family's sheet holds its version, a copy of the inputs it was given, the "
         'order of its primitive measurements and its cells, and no credit.\n'
         'What it never does: no threshold, no grade, no weight, no credit, no choice. Information about the '
         'experiment is extracted and worked out here; judging how good the experiment is belongs to the '
         'sheet that scores, so criteria and thresholds stay in one place where people can read them and fix '
         'them with experts. Credit is measured elsewhere.\n'
         'How it meets the next piece: the grader of an experiment takes one cell of a saved sheet as a '
         "received component (the family's cell namespace, the sheet reference, the component name). There a "
         'printed limit arrives as a bound, an approximate cell as unavailable until an uncertainty model is '
         "given, the cell's measurement keys travel so a shared measurement is not counted twice, and its "
         'conditions travel as qualifications. Only descriptive cells (a parameter, a ratio, a log ratio) '
         "are routed to stand as an experiment's measured effect; a likelihood or index cell is not a fresh "
         'measurement.\n'
         'This instance: the endpoints of a reference, a perturbed and a restored arm give the difference, '
         'the symmetric effect, how fully the effect was restored, whether the amount of the molecule was '
         "comparable, how isolated the effect is from the caller's bounds on other contributions, and one "
         "index that multiplies them; the index's two bound cells are always unavailable "
         '(joint_uncertainty_unreported). The summary form (populate_source_summary_restoration) adds the '
         "variances of the arms' means and of the two contrasts, and leaves those two cells empty too.\n"
         'Fixed numbers: the clips to 0 and 1, the minimum and the sign of plus or minus one belong to the '
         "definitions of these measures, and the kinetic family's switch to log1p when the two parameters "
         'differ by at most half the denominator, like the decimal precision of its square roots, only keeps '
         'the arithmetic accurate; no decision of an Episode turns on any of them.',
 'shows': 'from function_library.literature.literature_perturbation_calculations import '
          'populate_source_restoration\n'
          "inputs = {'values': {'W': 100.0, 'K': 20.0, 'R': 90.0, 'A_reference': 10.0, 'A_restored': 8.0, "
          "'B_pert': 8.0, 'B_rest': 7.0},\n"
          "          'measurement_keys': {'W': 'm1', 'K': 'm2', 'R': 'm3', 'A_reference': 'm4', "
          "'A_restored': 'm5', 'B_pert': None, 'B_rest': None},\n"
          "          'endpoint_unit': 'fraction', 'exposure_unit': 'molecules_per_cell', 'design': "
          "'native_deletion_restoration',\n"
          "          'measurement_status': 'validated_ratio_scale', 'same_endpoint_scope': 'yes', "
          "'amount_role': 'nuisance',\n"
          "          'origin': 'reported', 'orientation': 1}\n"
          "cells = populate_source_restoration(inputs)['cells']\n"
          "print(cells['restoration_agreement']['value'], "
          "cells['reference_index_lower']['unavailable_reason'])\n"
          "inputs['same_endpoint_scope'] = 'unknown'\n"
          "cells = populate_source_restoration(inputs)['cells']\n"
          "print(cells['reference_endpoint']['status'], "
          "cells['perturbation_difference']['unavailable_reason'])",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_perturbation_calculations/populate_source_restoration/a_restoration_index_is_the_product_of_factors_each_needing_a_fact_the_caller_supplies.py',
               "what this family's cells are and what each rests on"),
              ('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'the form that adds the variance of each mean and of each contrast'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'where its input comes from: the reader, in which the model says where each number is and '
               'code reads it from the bytes'),
              ('literature/lessons/literature_perturbation_storage/LiteraturePerturbationRepository/one_call_saves_the_sheet_and_every_name_the_experiment_quotes_as_records_identified_by_where_they_were_quoted.py',
               'the store that runs the reader and this calculator and saves the sheet once'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how a saved cell of this family becomes an operand of the experiment grader'))}
