LESSON = {'topic': 'A refused input raises one error that names a fixed code and the field it concerns, keeps only '
          'what was observed as detail, repairs nothing and is no grade of the evidence; at the commit '
          'boundary it goes back to the Episode as feedback saying which field to repair',
 'use_when': 'code that reads, checks or calculates from what a model filled or a source supplied must '
             'refuse an input that does not meet its contract, loudly, so that the Episode that supplied it '
             'learns which one field to repair on its next go, or so that a reader that can go on records '
             'what could not be read instead of guessing it, and so that a refused form is never scored as '
             'weak evidence',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'seen_in': (('literature/experimental_activity_evidence_literature_contract_error.py',
              'the class: a ValueError holding .code, .field and a deep copy of .detail, with the text '
              "'code:field'; its docstring says what it is, a repairable failure of a field or of a "
              'relationship between fields and never an overall evidence grade. This copy is the one the '
              'experimental activity evidence binds, and the one both commit boundaries below catch'),
             ('literature/forms_literature_contract_error.py',
              'the same code line for line (only the docstrings differ), bound by the evolutionary history '
              "evidence's contracts module and by the shared perturbation reader. It is a separate class: an "
              'except clause that names one copy does not catch the other'),
             ('literature/experimental_activity_evidence_literature_experimental_contracts.py',
              'how it is raised: one small _fail(code, field), and the closed-field, text and number checks '
              'built on it (closed_fields_required, nonempty_source_token_required, finite_number_required), '
              "each given the path of the field it checks; the evolutionary history evidence's contracts "
              'module has the same _fail'),
             ('literature/experimental_activity_evidence_literature_assay_inputs.py',
              'what the detail holds: source_quote_mismatch returns the text actually in the selected span, '
              'its byte length, the nominated length and the first mismatching byte, and nominates no '
              "replacement; the evolutionary history evidence's assay inputs raise the same"),
             ('literature/experimental_activity_evidence_literature_binding_model_inputs.py',
              'read_binding_model names the field of the supplied model that is wrong '
              '(measurement_keys.<arm>, model.version, source.content); a source that is not JSON is turned '
              'into malformed_binding_model_source on source.content, and an error this class already raised '
              'passes through unchanged'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_inputs.py',
              'the reader that can go on: it catches the error and records the item as parse_status '
              'source_unavailable with the code and the field, rather than dropping it or putting a value in '
              "its place; the evolutionary history evidence's reader does the same"),
             ('literature/literature_required_grading.py',
              'the commit boundary of a reasoning unit: execute catches this error beside the fieldless '
              'ContractError and returns status failed (invalid when nothing had been attempted), result '
              'None, and feedback holding the category required_evidence_grading, the code, the field and '
              'the detail when there is one'),
             ('literature/literature_reasoning.py',
              'the other boundary, of a source lead: reason catches the same two classes and returns invalid '
              'with feedback holding the category source_lead and the code only'),
             ('gene_annotation_episode/domain.py',
              'ContractError, the sibling for a failure that has no field of its own: a code and a detail, '
              'kept as given'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              "how the feedback reaches the next go: the unit's outcome, feedback and all, is shown as "
              'last_local_outcome and in the page of own outcomes')),
 'says': "ExperimentalContractError(code, field, *, detail=None) is a ValueError whose text is 'code:field' "
         'and which keeps its parts apart: .code, a short fixed word for what failed '
         "('closed_fields_required', 'source_quote_mismatch', 'finite_number_required'); .field, the path of "
         "the offending field in what was read ('model.log_covariance[0][1]', 'source.content', "
         "'measurement_keys.<arm>'); .detail, a deep copy of any structure given, so a later change to the "
         "caller's data cannot alter what the error reports. The readers, checks and calculators raise it at "
         'each place an input is not what its contract requires, and go no further: mostly through one small '
         '_fail(code, field), which carries no detail, and directly where there is a detail to give or an '
         'outside error to turn into a code.\n'
         'Why a field is named: the refusal is not an end but feedback. At the commit boundary of a '
         "reasoning unit (literature_required_grading.execute) it is caught and returned as the unit's "
         'outcome, failed, or invalid when nothing had been attempted, with result None and feedback holding '
         'the category, the code, the field and the detail; the Episode is shown that outcome on its next go '
         'and so knows which field to repair. A reader that can carry on turns it instead into a record of '
         'what could not be read (parse_status source_unavailable with the code and the field). Not every '
         'boundary passes everything on: the source-lead boundary (literature_reasoning.reason) returns the '
         'code alone. A designer who wants the Episode to repair one field passes the field up, as the '
         'grading boundary does.\n'
         "It repairs and guesses nothing. No default is put in the refused field's place, and the detail "
         'holds only what was observed: a quote that does not match its span comes back with the text '
         'actually in the span, its length, the nominated length and the first mismatching byte, and no '
         'replacement, so the Episode sees the fact and decides.\n'
         'It is no grade. A refused form is a failure of a field or of a relationship between fields, which '
         "can be repaired; it says nothing about how good the experiment's evidence is, and is never scored "
         'as weak evidence: the refused unit has no result at all.\n'
         'A failure with no field of its own (the state of the whole store, an unsaved sheet, an '
         'interpretation left ungraded) is a ContractError, which has a code and a detail only, so a handler '
         "names both classes, and reads the code of either with getattr(error, 'code', str(error)) since "
         'ContractError carries its code as its text.\n'
         'Two copies, two classes. The library holds the class twice, the same code with different '
         'docstrings, one bound by each kind of evidence through its own contracts module. They are distinct '
         'classes: a handler catches only the copy it imports, and both boundaries above import the '
         "experimental activity evidence's. A designer who copies the pattern binds one class for every "
         'reader and boundary that must meet.\n'
         'Fixed numbers: none.',
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_contract_error import '
          'ExperimentalContractError\n'
          'from function_library.literature.forms_literature_contract_error import ExperimentalContractError '
          'as OtherCopy\n'
          '\n'
          "detail = {'selected_span_text': 'abc'}\n"
          'try:\n'
          "    raise ExperimentalContractError('source_quote_mismatch', 'witness.quote', detail=detail)\n"
          'except ValueError as error:\n'
          "    assert (error.code, error.field, str(error)) == ('source_quote_mismatch', 'witness.quote', "
          "'source_quote_mismatch:witness.quote')\n"
          "    detail['selected_span_text'] = 'changed later'\n"
          "    assert error.detail == {'selected_span_text': 'abc'}\n"
          '\n'
          'assert not issubclass(OtherCopy, ExperimentalContractError)\n'
          'try:\n'
          '    try:\n'
          "        raise OtherCopy('closed_fields_required', 'model')\n"
          '    except ExperimentalContractError:\n'
          "        raise AssertionError('caught by the other copy')\n"
          'except OtherCopy as error:\n'
          "    assert error.field == 'model'\n",
 'runs': 'python',
 'leads_to': [('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the commit boundary this error is caught at: an interpretation saved with its sheets or '
               'refused whole'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the readers of the measurement families, which raise this error wherever an input differs '
               'from its contract'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               "How the refused unit's outcome, its feedback included, is shown to the Episode on its next "
               'go.'),
              ('literature/lessons/experimental_activity_evidence_literature_experimental_contracts/validate_rate_extraction/a_record_of_reported_rates_is_closed_and_checked_for_how_its_fields_relate_and_never_for_whether_the_assay_is_true.py',
               'One check that raises this error, with the codes and field paths a record of reported rates '
               'is refused with.')]}
