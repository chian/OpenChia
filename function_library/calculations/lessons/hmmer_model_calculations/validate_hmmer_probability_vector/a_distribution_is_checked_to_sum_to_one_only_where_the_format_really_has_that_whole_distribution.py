LESSON = {'topic': 'Judging a saved distribution by the states its format really has: a group of cells is checked to '
          'sum to 1 only where that format makes it a whole distribution, a state the format lacks is '
          'reported as not in its topology, and a group that also leaves through an exit that is not zero is '
          'a part of a distribution, whose sum check does not apply',
 'use_when': 'checking that groups of stored probabilities each add to 1, across variants of one format '
             'whose states differ (a variant lacks some states, or lets a probability leave the model by an '
             "exit kept elsewhere), so that 'sums to 1' is tested only where it is true of that variant and "
             'is reported as not applicable elsewhere instead of failing',
 'files': ('task.py',),
 'says': 'The point: a closed check is made only where it is true of the variant at hand. '
         'validate_hmmer_probability_vector(distribution, record=, field=, position_ordinal=, symbols=, '
         'indices=, required=True) is the one place that turns a saved distribution (symbols, cells, line) '
         'into the probabilities at the asked indices and says whether those indices are a whole population '
         "of the model's actual topology. It returns {values, state, issue_code, qualification, inputs}, "
         "never raising; the values are None unless the state is 'present'. Each asked cell is validated "
         'against its own source (validate_hmmer_probability_cell), and the first cell that is not present '
         'gives the vector its state and issue. The calculator (_Calculator.distribution) sums what comes '
         "back into a mass and a residual, and makes the 'probability_mass' check 'not_applicable' for the "
         'two qualifications that say the cells are not a whole population.\n'
         '\n'
         'What it refuses before any cell: a record of an unknown encoding; a distribution whose fields are '
         "not exactly symbols, cells and line, whose symbols are not the record's, whose cells are more than "
         'the symbols, or whose asked indices are not whole numbers inside the alphabet '
         "('distribution_invalid'). An absent distribution is 'incomplete' when required and 'missing' when "
         "not; the composition is the one asked with required=False, so a model without one gives 'missing' "
         'and its mass check is then not_applicable. A distribution with fewer cells than the indices reach '
         "is 'incomplete' with 'distribution_incomplete'.\n"
         '\n'
         'What was adjusted for the older version of the program. Its configured topology has no insert '
         'state before the first position, no initial transitions, and no insert state or transitions at the '
         "last position: those distributions are reported as 'incompatible' with the issue "
         "'distribution_not_in_topology' and the qualification 'hmmer2_state_absent', and their mass check "
         "is 'not_applicable', so a state the format lacks is not mistaken for a broken distribution. Its "
         'match transitions (to match, insert, delete) are a whole population only when the state cannot '
         "leave through the exit, whose probability is the second cell of that position's entry-exit row: "
         'unless that exit is validated as exactly 0 and the transition labels were read without fault, the '
         "vector is given with the qualification 'hmmer2_core_subvector' and the issue "
         "'transition_population_excludes_exit', and its mass check is 'not_applicable'. With the exit "
         "exactly 0 the three cells are checked to add to 1 like the newer version's. For the newer version "
         'every group is a whole population and is checked.\n'
         '\n'
         "When a designer wants this. Where one closed check ('these add to 1') holds for one variant of a "
         'format and not for another, the validator carries the topology of each variant, so each is checked '
         'against the states it has, and a group that is not a whole population is marked by its '
         'qualification and its check says not_applicable rather than fail.\n'
         '\n'
         'Fixed numbers: none takes a decision from an Episode. The three transition populations, the place '
         "of the exit cell and which states each version has are the formats' own.",
 'shows': 'import math\n'
          'from function_library.calculations.hmmer_model_calculations import '
          'validate_hmmer_probability_vector\n'
          "record = {'format_tag': 'HMMER3/f', 'record_key': 'k'}\n"
          "symbols = list('ACGT')\n"
          "cell = {'token': '1.38629', 'negative_log_probability': 1.38629, 'probability': "
          "math.exp(-1.38629), 'state': 'finite'}\n"
          "whole = validate_hmmer_probability_vector({'symbols': symbols, 'cells': [cell] * 4, 'line': 3}, "
          "record=record, field='match',\n"
          '    position_ordinal=0, symbols=symbols, indices=(0, 1, 2, 3))\n'
          "assert whole['state'] == 'present' and len(whole['values']) == 4\n"
          "short = validate_hmmer_probability_vector({'symbols': symbols, 'cells': [cell] * 2, 'line': 3}, "
          "record=record, field='match',\n"
          '    position_ordinal=0, symbols=symbols, indices=(0, 1, 2, 3))\n'
          "assert short['state'] == 'incomplete' and short['issue_code'] == 'distribution_incomplete' and "
          "short['values'] is None\n"
          "none = validate_hmmer_probability_vector(None, record=record, field='composition', "
          'position_ordinal=None, symbols=symbols,\n'
          '    indices=(0, 1, 2, 3), required=False)\n'
          "assert none['state'] == 'missing' and none['issue_code'] is None\n",
 'runs': 'python',
 'seen_in': (('calculations/hmmer_model_calculations.py',
              "validate_hmmer_probability_vector with the entry-exit lookup for the older version's match "
              'transitions; _Calculator.distribution calls it for every distribution and makes the mass, the '
              "residual and the 'probability_mass' check from what it returns"),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              "receives these mass checks among the model's checks, forwarded as 'model_components'"),
             ('tools/hmmer_model_legacy.py',
              'the reader of the older text version, whose entry-exit rows and missing states this validator '
              'accounts for'),
             ('tools/hmmer_model_binary2.py',
              'the reader of the older binary version, the other encoding with the older topology')),
 'leads_to': (('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_cell/a_saved_cell_is_accepted_only_if_rebuilding_it_from_its_own_source_gives_exactly_the_saved_cell.py',
               'how each cell of the vector is rebuilt from its own source and compared'),
              ('calculations/lessons/hmmer_model_calculations/calculate_hmmer_model_components/a_model_s_numbers_are_worked_out_from_saved_cells_a_number_made_of_others_takes_the_worst_state_of_its_parts_and_a_reference_the_data_lacks_is_supplied_never_assumed.py',
               'the calculation that sums the validated values into masses and residuals, never normalising '
               'them, and reports a mass that is off as a failed check'))}
