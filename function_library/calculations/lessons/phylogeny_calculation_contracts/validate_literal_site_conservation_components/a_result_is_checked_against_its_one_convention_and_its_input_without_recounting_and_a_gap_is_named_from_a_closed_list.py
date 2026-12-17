LESSON = {'topic': 'What a calculation hands on says in closed words what it was made under and what it lacks: the '
          'result is checked against its one convention and the input it names without recounting, and a '
          'missing input is named from a closed list that fixes its kind and role and selects no work',
 'use_when': "accepting a calculation's result (the commonest symbol at each column of an alignment, its "
             'count, its share, a verdict against a threshold) from code you did not just run, before a '
             'decision or a parent reads it; keeping the definition a result was made under (threshold, '
             'rounding, tie rule) inside the result; reporting that a number is empty because something it '
             'needs was not supplied, in a form a reader can act on without prose',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. A result carries the convention it was made under and the gaps that left parts of it '
         "empty, both in closed words, and each check of them stays its own size: the result's check ties it "
         'to the convention and to the input it names but does not do the calculation again; the name of a '
         'gap says what is missing but does not choose what to do about it.\n'
         '\n'
         "The result's check (validate_literal_site_conservation_components). It takes the result, the "
         'alignment and the population, and returns a deep copy when all fit. What it holds fixed: the '
         'version and convention words (literal_site_conservation, modal_literal_all_rows_first_source_row); '
         'the threshold, exactly the strict comparison greater than 0.8 on the unrounded binary64 ratio; the '
         'display, exactly two decimal places, binary64 fixed with ties to even. They are compared for '
         'equality, with exact types, so 0.80 as text or 2.0 for the two places is refused: a result made '
         'under another threshold or rounding is not a result of this convention, so two results made under '
         'different definitions are never mixed. What it checks against the input: the same alignment and '
         "population; the ordered source rows are the population's rows sorted; one site for each of the "
         "population's columns, in its order; the modal symbol is real, that is the first source row it "
         "names is one of the result's ordered source rows, is long enough, and holds that very symbol at "
         'that column; a site with no modal symbol names no row; symbol counts are single characters, '
         'sorted, without repeats, each at least 1. Every quantity is a closed record with the population, '
         'the unit and method its place calls for, origin derived, a state from the shared list and a value '
         'exactly when available; counts are whole numbers, fractions lie between 0 and 1, the verdict is '
         'true, false or empty. What it does not check: that a fraction equals the modal count over the '
         'member count, that the verdict agrees with the fraction, or that the display is the rounding of '
         "the fraction. The module's words: it checks the closed convention without recounting source "
         'characters, and checks shape and supplied scope, not custody or native production; the shared '
         'quantities supply the counts and the fraction arithmetic.\n'
         '\n'
         "The gap's name (requirement, diagnostic). REQUIREMENT_REASONS is a closed table of missing-input "
         'reasons, each fixed to a kind (output_bytes, scientific_metadata, input_metadata) and a role '
         '(alignment, alignment_alphabet, original_member_length, native_tree, support_method, '
         'bootstrap_replicates, taxon_associations and the rest). The comment in the code says what it is: '
         'the ordinary missing-input vocabulary; it does not select or execute work. requirement(population, '
         "reason) builds one record whose id is the population's id, a slash and the reason, so the same gap "
         'of the same population is always the same requirement; a reason outside the table, or a kind or '
         "role that disagrees with the table's, is refused; source references are kept without repeats in "
         'order of first appearance. A quantity carries the ids of the requirements that explain why it is '
         "empty. diagnostic(code) builds a qualification of a result: the code, the phase 'association', the "
         "severity 'qualification', a path and evidence references without repeats.\n"
         '\n'
         'When to build it so: the result is read by a decision, or goes up to a parent, without the '
         'alignment in front of the reader. The check ties the one fact a reader could not see (which row '
         'the modal symbol came from) to the alignment and leaves the arithmetic to the calculation; the gap '
         'is named so that whoever reads it can decide what to do, and the name decides nothing for it.\n'
         '\n'
         'Fixed numbers: 0.8 and two decimal places are the convention of this calculation, a definition of '
         'what the number means; no decision of an Episode turns on them, and a different value would be a '
         'new convention. The least count of 1 and the bounds 0 and 1 of a fraction are the meaning of a '
         'count and a fraction. The reason table, the phase and the severity are vocabularies.',
 'with': ('requirement', 'diagnostic'),
 'shows': 'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          "alignment = {'alignment_id': 'a1', 'observed_column_count': 2, 'declared_column_count': None,\n"
          "    'rows': [{'sequence': 'AC'}, {'sequence': 'AG'}]}\n"
          "population = {'population_id': 'p1', 'alignment_id': 'a1', 'row_indices': [0, 1], "
          "'columns_0based': [0, 1],\n"
          "    'completeness': 'complete', 'evidence': []}\n"
          'def q(value, unit, method):\n'
          "    return c.quantity(value, population='p1', unit=unit, method=method)\n"
          'def site(column, counts, symbol, count, share):\n'
          "    return {'column_0based': column, 'symbol_counts': counts, 'modal_symbol': symbol, "
          "'modal_first_source_row_index': 0,\n"
          "        'modal_count': q(count, 'characters', 'literal_modal_symbol_count'),\n"
          "        'majority_fraction': q(share, 'fraction', 'literal_modal_all_rows_fraction'),\n"
          "        'strict_gt_0_8': share > 0.8,\n"
          "        'displayed_2dp_fraction': q(round(share, 2), 'fraction', "
          "'literal_modal_fraction_fixed_2')}\n"
          "value = {'version': 'literal_site_conservation', 'convention': "
          "'modal_literal_all_rows_first_source_row',\n"
          "    'alignment_id': 'a1', 'population_id': 'p1', 'ordered_source_row_indices': [0, 1],\n"
          "    'member_count': q(2, 'rows', 'selected_row_count'), 'site_count': q(2, 'columns', "
          "'selected_column_count'),\n"
          "    'threshold': {'comparison': 'strict_greater_than', 'value': 0.8, 'basis': "
          "'unrounded_binary64_ratio'},\n"
          "    'display': {'decimal_places': 2, 'rounding': 'binary64_fixed_2_ties_to_even'},\n"
          "    'sites': [site(0, [{'symbol': 'A', 'count': 2}], 'A', 2, 1.0),\n"
          "              site(1, [{'symbol': 'C', 'count': 1}, {'symbol': 'G', 'count': 1}], 'C', 1, 0.5)]}\n"
          'assert c.validate_literal_site_conservation_components(value, alignment=alignment, '
          'population=population) == value\n'
          "value['sites'][1]['modal_symbol'] = 'G'\n"
          'try:\n'
          '    c.validate_literal_site_conservation_components(value, alignment=alignment, '
          'population=population)\n'
          "    raise AssertionError('must be refused')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'phylogeny_literal_conservation_modal_identity_conflict'\n"
          '\n'
          "need = c.requirement('p1', 'alphabet_required', source_refs=['s1', 's1', 's2'])\n"
          "assert need['requirement_id'] == 'p1/alphabet_required' and need['source_refs'] == ['s1', 's2']\n"
          "assert (need['kind'], need['role']) == ('scientific_metadata', 'alignment_alphabet')\n"
          "empty = c.quantity(None, population='p1', unit='fraction', method='m', "
          "requirements=[need['requirement_id']])\n"
          "assert empty['state'] == 'missing' and empty['requirement_ids'] == ['p1/alphabet_required']\n"
          'try:\n'
          "    c.requirement('p1', 'alphabet_required', role='native_tree')\n"
          "    raise AssertionError('must be refused')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'phylogeny_requirement_meaning_conflict'",
 'runs': 'python',
 'seen_in': (('calculations/phylogeny_calculation_contracts.py',
              'validate_literal_site_conservation_components with LITERAL_CONSERVATION_VERSION and '
              'LITERAL_CONSERVATION_CONVENTION; REQUIREMENT_REASONS and its comment, requirement and '
              'diagnostic; the requirement_ids a quantity carries'),
             ('forms/protein_conservation_result_contracts.py',
              'conservation_public_value runs this check on the components before they are copied into the '
              'value that goes up; _site repeats the symbol and fraction relations on the page returned; '
              '_quantity checks each number'),
             ('forms/protein_phylogeny_result_contracts.py',
              'the quantity form of a stored tree carries requirement_ids, checked as distinct non-empty '
              'text')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'the relation checks of the value built from these components, which recompute its page and '
               "counts with the builder's own functions and check again the exact types of the threshold and "
               'the display'),
              ('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'where this check is run: on parts supplied to the value that goes up, never calculated '
               'there'),
              ('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'the quantity form every number of the result takes, and the empty number a requirement '
               'explains'),
              ('calculations/lessons/phylogeny_calculation_contracts/shape/a_validator_is_built_of_exact_small_checks_that_each_refuse_with_a_named_code.py',
               'the small exact checks this one is built of'))}
