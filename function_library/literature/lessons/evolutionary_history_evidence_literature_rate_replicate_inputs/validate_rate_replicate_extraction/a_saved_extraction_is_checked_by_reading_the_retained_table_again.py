LESSON = {'topic': 'Checking a detached extraction of a table: read the retained table text again and require the '
          'whole record to be identical, so no operand can differ from what the table says',
 'use_when': 'accepting an extraction that has travelled away from its source (saved, passed on, edited by a '
             'store) and must still be exactly what the retained source gives, with no trust in the fields '
             'beside the text',
 'files': ('task.py',),
 'says': 'validate_rate_replicate_extraction takes an extraction in the form the reader returns, refuses it '
         'if its fields are not exactly version, subject, experiment, table and rows or its version is not '
         'the one it knows, then runs the reader again on the table text the record itself retains, with the '
         'subject and experiment it states, and requires the two records to be equal as canonical JSON '
         '(sorted keys, no NaN). Any difference, in any row, value, status, unit, source line or retained '
         'text, is detached_source_operand_mismatch; a record that cannot be written as plain JSON is '
         'invalid_detached_json_record. What it returns is the freshly read record, never the one it was '
         'given, and the calculator works from that.\n'
         'Why it is built so: the entire input is retained so that a detached record can be checked without '
         'reacquiring its source. The check is equality with a fresh reading of that text, so a changed '
         'operand, a dropped row or a different unit is refused whatever the change was, and the check lists '
         'no particular faults. Nothing outside the record is read.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_replicate_calculations.py',
              'summarize_rate_replicates begins by calling this, so every calculation is made on a record '
              'that has been re-derived'),),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'the reader this check runs again'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_storage/LiteratureRateReplicateRepository/a_saved_raw_rate_sheet_is_checked_against_its_table_by_counts_and_hashes_and_returns_only_the_requested_components.py',
               "the store's read of the saved sheet, which checks the retained table only by its hash and by "
               'counts and parses nothing again'),
              ('literature/lessons/evolutionary_history_evidence_literature_amount_inputs/validate_amount_extraction/a_saved_extraction_is_checked_by_deriving_again_from_what_it_kept.py',
               'the other way to check a kept record: derive each field again from the parts the record '
               'kept, instead of reading a retained text again'))}
