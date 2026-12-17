LESSON = {'topic': 'The record kept for a statistic is checked again without the source: each number is re-found from '
          'its raw text, its relation and reason must follow from that text, each reading must have the '
          "quotes it needs, and the pair's reasons are worked out again",
 'use_when': 'a calculator may be handed a record that was kept earlier (a retained extraction, a fixture, a '
             'saved sheet) and must refuse one that no longer agrees with itself, where the record holds '
             'printed statistics that were kept with a relation (point, bound, approximation, range) and a '
             'reason for what could not be computed',
 'files': ('task.py',),
 'with': ('measurement_validation_extraction_schema',),
 'says': 'This is the check of the record the reader returns (measurement_validation_extraction_schema is '
         'its closed shape), made again by the calculator before it does any arithmetic and again when a '
         'saved sheet is read back. It reads no source. The general idea is in the lesson on the recovery '
         "family's record; what this record adds is below.\n"
         'Each number is derived again from its raw printed text. The token inside the quoted passage at the '
         'selected positions must be the raw number kept; the byte positions and the measurement key follow '
         'from those positions and the artifact, and a key may be used by only one number (a second naming '
         'of the same number must be an alias at the same bytes with the same text). The relation must agree '
         'with the text: a range text only with relation range, an approximate marker only with approximate, '
         'NaN or Inf only as a point. The native value and its exact fraction are worked out from the raw '
         'text again (none for a range or a non-finite value), and the capability reason must be exactly the '
         'one the relation calls for (range, approximation, negated comparison, non-finite) and no other, so '
         'a record cannot hide a limit or invent one. The retained field of the number must contain the '
         'number at the same bytes.\n'
         "Each stated reading needs the quotes its value calls for: none for 'unknown', two different "
         "passages for 'conflicting', one for any other value; a unit's quote must give the unit declared. "
         "Each quotation's length must equal its span and its source must be among those touched; each "
         'context value must equal its quote; the origin must be the one the kind of source gives. A '
         "selection of an earlier sheet's cell must be the reference and component of the row kept with it, "
         "and the pair's reasons are computed again from the two rows and must equal the reasons written in "
         'the record. Any disagreement is refused with a code that says which '
         '(measurement_validation_number_record_mismatch, _capability_record_mismatch, '
         '_measurement_binding_mismatch, _pair_reason_mismatch and the like).\n'
         'What it cannot tell: whether a quotation is what the source holds. That was checked when the '
         'reader ran with the bytes. Reading a saved sheet back checks that its quotations name sources and '
         'artifacts the store holds, and does not read the bytes again.\n'
         'Circumstance: use a check of this kind where a reader keeps for each number both what is printed '
         'and what was concluded from it, so that the conclusion (relation, reason, value) can be derived '
         'again from the print and an edited record shows itself.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_measurement_validation_calculations.py',
              'populate_measurement_validation calls this check first on the record it is given'),
             ('literature/evolutionary_history_evidence_literature_measurement_validation_storage.py',
              '_validate_bindings checks, when a sheet is read back, that the saved extraction is what the '
              'saved selection would give; it too parses nothing and recalculates nothing'),
             ('literature/experimental_activity_evidence_literature_measurement_validation_inputs.py',
              'the same code for the other kind of evidence')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_calibration_recovery_inputs/calibration_recovery_extraction_schema/the_record_the_reader_keeps_can_be_checked_again_by_the_calculator_without_the_source.py',
               'the general design this check follows: a record that keeps each number with its native and '
               'converted values, byte positions and key, so that the calculator can refuse an edited '
               'record'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/read_measurement_validation_inputs/a_printed_statistic_is_read_only_when_its_label_unit_and_column_agree_and_what_cannot_yet_be_computed_is_kept_with_its_reason.py',
               'the reader whose relations, reasons and keys this check derives again from the printed text'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               "what the pair's reasons are and how recovery_pair_reasons judges the two rows, which this "
               'check works out again'))}
