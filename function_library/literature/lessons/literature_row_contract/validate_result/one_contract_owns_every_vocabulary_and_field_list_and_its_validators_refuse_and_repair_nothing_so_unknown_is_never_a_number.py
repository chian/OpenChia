LESSON = {'topic': 'One contract file owns every vocabulary and field list of a scoring paradigm, and its validators '
          'refuse and repair nothing, so unknown can never pass as a number',
 'use_when': 'building steps of a scoring pipeline that are written apart and must agree (a converter, a '
             'merger, a sheet, an output), where a malformed record that slips through becomes a wrong score '
             'later with no trace',
 'files': ('task.py', 'credit.py'),
 'with': ('validate_partial_row',
          'validate_row',
          'validate_sheet_state',
          'validate_main_row',
          'validate_axis',
          'validate_features',
          'validate_identity',
          'validate_grader_ref',
          'validate_identity_compare',
          'validate_state_grader_fields'),
 'seen_in': (('literature/literature_row.py',
              'merge_row_state validates the prior state it is given and the state it returns; complete_row '
              'validates the complete row'),
             ('literature/literature_page_update.py',
              'the converted result is checked with validate_result before it reaches a row'),
             ('literature/literature_main_sheet.py',
              'validate_main_row and the row-level checks at the level above'),
             ('literature/literature_axis_output.py',
              'validate_axis: a scalar that is not tanh(net / 2) is refused'),
             ('literature/literature_identity.py',
              'validate_identity_compare and validate_grader_ref at the grouping of records into one '
              'experiment')),
 'leads_to': (('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               'the last record these validators guard: one bounded score tanh(net / 2) per candidate, with '
               'an unknown kept null and apart from a measured zero'),
              ('literature/lessons/literature_row/merge_row_state/a_row_is_rebuilt_from_all_it_holds_and_named_by_its_content_so_its_credit_is_the_change_of_its_resolution.py',
               'the step where these validators run at every update: the prior and the new state, the '
               'completed row with its score fields and its credit fields filled apart, and the main row'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               'the same refusal applied to what goes up: the features read from a row and checked by '
               'validate_features, an unknown left null and never 0')),
 'says': 'literature_row_contract holds in one place every vocabulary of the paradigm (the classes of '
         'evidence, the experiment types, target match, relevance, direction, row status, the status of a '
         'check, the qualitative statements), every field list of the records that pass between its steps '
         '(the converted result, the row, the sheet state, the main row, the axis output, the finding '
         'features, the identity features, the grader reference, the stated fields) and the constants of the '
         'rules. The steps import from it and redefine nothing. Records are closed: a field outside the list '
         'is refused, and no field may be prose; each field is a word of a vocabulary, a finite number in '
         'its range, a count, a record reference, a unit spelling, a molecule name (one line, at most 120 '
         'characters and 12 words) or a controlled map. What passes upward is numbers, counts, vocabulary '
         'values and references, never text.\n'
         'The validators raise ValueError naming the field at the first violation. They clip, convert and '
         'fill nothing: a record that breaks a rule is refused, never repaired.\n'
         'The rules that tie fields together carry the design. Unknown is never a number: a result whose '
         'direction is unknown has null log_ratio, null effect_support and null direction_field_support, and '
         'a result that is not on the row must be unknown; a row, a main row or an axis output whose status '
         'is unknown has null support, opposition and net. A measured zero stays scored: neutral means a '
         'log_ratio of exactly 0.0, and a row of status measured_zero has the three numbers exactly 0.0. A '
         'known direction needs the support class of the field that fixed it and an effect_support equal to '
         "that class's factor; net is support minus opposition; the scalar is tanh(net / 2); a measured "
         'effect needs its unit and its variance needs the effect; a qualitative result has the direction '
         'its statement fixes; a subject that is unresolved has no record, sequence or closeness; '
         'independent groups never exceed experiments; two identities that conflict on an identity-bearing '
         "feature are never 'same'.\n"
         'The limits written into fields (the 120 characters and 12 words of a name, the ranges of '
         'temperature and pH, the 200 characters of a reference) say what a value can be at all; they guard '
         'the form and no decision of an Episode turns on them.',
 'shows': "def result(ref, experiment, analyte, direction='supports', **more):\n"
          "    base = {'result_ref': ref, 'experiment_ref': experiment, 'assertion_ref': 'a1', 'target_id': "
          "'hsp90', 'experiment_type': 'spr',\n"
          "            'sheet': 'ligand_binding', 'target_match': 'same', 'relevance': 'relevant', "
          "'direction': direction, 'log_ratio': 1.0,\n"
          "            'weight': 0.9, 'effect_support': 1.0, 'source_ref': 's1', 'dataset_ref': None, "
          "'measured_effect': None,\n"
          "            'effect_variance': None, 'effect_unit': None, 'analyte_preparation_ref': analyte,\n"
          "            'immobilized_preparation_ref': 'i-' + experiment, 'surface_ref': 'sf-' + experiment, "
          "'direction_field_support': 'direct',\n"
          "            'statement': None, 'statement_support_refs': None, 'subject_record_ref': 'rec', "
          "'subject_sequence_ref': 'seq',\n"
          "            'subject_resolution': 'database_id', 'subject_match_count': 1, 'subject_closeness': "
          "1.0, 'comparison_ref': 'cmp'}\n"
          '    base.update(more)\n'
          '    return base\n'
          'from function_library.literature.literature_row_contract import validate_result\n'
          '\n'
          "good = result('r1', 'e1', 'prep1')\n"
          'assert validate_result(good) is good\n'
          "for bad in ({**good, 'direction': 'unknown'},          # unknown must carry no number\n"
          "            {**good, 'log_ratio': None},               # a known direction needs its size\n"
          "            {**good, 'note': 'free text'}):            # no open fields\n"
          '    try:\n'
          '        validate_result(bad)\n'
          "        raise AssertionError('a broken result must be refused')\n"
          '    except ValueError:\n'
          '        pass\n',
 'runs': 'python'}
