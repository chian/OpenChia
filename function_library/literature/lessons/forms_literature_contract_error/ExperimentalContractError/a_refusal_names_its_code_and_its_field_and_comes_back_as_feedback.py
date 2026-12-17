LESSON = {'topic': 'A repairable refusal of an input names a fixed code and the field it concerns, keeps what is '
          'actually there as detail, and reaches the Episode as feedback',
 'use_when': 'code that reads or calculates from what a model or a source supplied must refuse an input that '
             'does not meet its contract, loudly, so that the Episode that supplied it can repair that one '
             'field and try again, or so that a reader can report what could not be read instead of guessing '
             'it',
 'files': ('task.py', 'messages/internal_summary.py'),
 'seen_in': (('literature/experimental_activity_evidence_literature_contract_error.py',
              'the same class for the experimental activity evidence; only its docstrings differ'),
             ('literature/literature_required_grading.py',
              'the commit boundary: it catches the experimental-activity copy of this error (not this class) '
              'together with the general ContractError and returns status failed, or invalid when nothing '
              'had been attempted, with feedback holding the category, the code, the field and the detail'),
             ('literature/evolutionary_history_evidence_literature_assay_inputs.py',
              'how it is raised: one small local _fail(code, field) at each place an input differs from its '
              'contract; source_quote_mismatch carries a detail'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_inputs.py',
              'the other use: a reader that can go on records the item as parse_status source_unavailable '
              'with the code and the field, rather than dropping it')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_contract_error/ExperimentalContractError/a_refusal_names_its_code_and_its_field_and_goes_back_as_feedback_never_as_a_grade.py',
               'the twin class that the commit boundary catches, how it comes back to the Episode as '
               'feedback on its next go, and which boundaries pass on the field and which only the code'),
              ('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the commit boundary itself: one answer that carries an interpretation and the gradings of '
               'its evidence, saved together or refused whole with the reason')],
 'says': 'ExperimentalContractError(code, field, *, detail=None) is a ValueError whose message is '
         "'code:field' and which keeps its parts apart: .code, a short fixed name of what is wrong "
         "('closed_fields_required', 'source_quote_mismatch', 'covariance_json_required'); .field, the path "
         "of the offending field ('extraction.selection', 'source.content'); and .detail, a deep copy of any "
         "mapping given, so a later change to the caller's object cannot alter the error. It is a failure of "
         'a field or of a relationship between fields, repairable by the one who supplied it. It repairs and '
         'guesses nothing: the readers and calculators raise it where an input is not what the contract '
         'requires and go no further.\n'
         'Where it goes. At the commit boundary of the grading its twin of the experimental-activity copy (a '
         'separate class; this one is not caught there) is caught beside ContractError, which has a code and '
         'a detail but no field, so a handler must name both classes; the boundary returns the failure as '
         'feedback holding the category, the code, the field and the detail, which is how the Episode that '
         'sent the grading learns which field to repair. A reader that can carry on turns it into a record '
         "of what could not be read (parse_status 'source_unavailable' with the code and the field).\n"
         'What the detail holds. Only what was observed, never a replacement: when a quoted span does not '
         'match the source, the error returns the text actually in the selected span, its length, the '
         'nominated length and the first mismatching byte, and nominates no replacement arguments and no '
         'interpretation, so the Episode sees the fact and decides.\n'
         'No fixed numbers.',
 'shows': 'from function_library.literature.forms_literature_contract_error import '
          'ExperimentalContractError\n'
          '\n'
          "detail = {'selected_span_text': 'abc'}\n"
          'try:\n'
          "    raise ExperimentalContractError('source_quote_mismatch', 'witness.quote', detail=detail)\n"
          'except ValueError as error:\n'
          "    assert (error.code, error.field, str(error)) == ('source_quote_mismatch', 'witness.quote', "
          "'source_quote_mismatch:witness.quote')\n"
          "    detail['selected_span_text'] = 'changed later'\n"
          "    assert error.detail == {'selected_span_text': 'abc'}\n",
 'runs': 'python'}
