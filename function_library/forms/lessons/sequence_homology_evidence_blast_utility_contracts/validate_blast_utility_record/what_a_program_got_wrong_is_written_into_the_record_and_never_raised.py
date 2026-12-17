LESSON = {'topic': 'What the outside program got wrong is written into the result as closed failure records and '
          'observations that say pass, fail, unknown or not applicable, and the validator raises only for '
          "the caller's own mistakes",
 'use_when': 'designing the result form of an outside program that can fail in many ways (does not start, '
             'exits non-zero, writes partial output, prints a line nobody can read), when the result must '
             'still be kept, read and judged later instead of being thrown away, and unknown must stay apart '
             'from failed',
 'files': ('task.py', 'credit.py'),
 'says': "The module's own statement is that native errors belong in qualified partial records, and a "
         "caller's schema or relationship errors raise ContractError. So there are two different kinds of "
         'fault and two different places for them. A fault of the caller (a key that is not in the schema, a '
         'returncode on a run that never started, two outputs with one identity) raises and nothing is kept. '
         "A fault of the program or of what it wrote is data: it becomes a failure record in the result's "
         "'failures' list and an observation in its 'checks' list, and the record stays valid.\n"
         '\n'
         'A failure record is closed: a stage (request, input, native, capture, parse, association, '
         'validation, projection), one code from FAILURE_CODES (input_identity_mismatch, '
         'native_nonzero_exit, output_missing, native_row_invalid, sampled_check_scope, '
         'native_integrity_failure ...), and where it was seen (occurrence_id, record_key, line_number, '
         'native_returncode). The code list is closed, so a reader of results can tell failures apart by '
         'code and never has to read prose. The validator ties the pieces together: a failure with a line '
         'number must name the occurrence it is in; native_nonzero_exit must carry a non-zero returncode and '
         'native_start_failed none; a failure that points at a record must point at one that exists, or at a '
         "row that could not be parsed (named by its position, '<occurrence>#/records/<n>', with the code "
         'native_row_invalid or native_document_invalid and a line number), so a row that could not be read '
         'is still reported and still located.\n'
         '\n'
         'An observation says what was checked and how: a name (custody, syntax, identity, selection, '
         'sequence_length, sequence_symbols, database_inventory, database_metadata, native_integrity, '
         'native_execution), a status of pass, fail, unknown or not_applicable, the method used, the '
         "subjects and the evidence occurrences. The status 'fail' or 'unknown' must carry a reason, which "
         'is one of the failure codes, so a check that could not be made is said as unknown with its reason '
         'and is never counted as a failure or a pass; integrity methods belong only to the native_integrity '
         'observation and the native execution outcome only to native_execution; an observation of the '
         "execution that says pass is refused when the recorded outcome is not 'succeeded'. Use this pattern "
         "when the result of a run is read by code that has to separate 'the program said it was fine', 'the "
         "program said it failed' and 'we could not tell'.",
 'seen_in': (('tools/sequence_homology_evidence_blast_database_extraction.py',
              '_failure, _check and _outcome_observations build the closed failure and observation records '
              'from what was read'),
             ('tools/blast_database_inspection.py',
              'reads database information and integrity reports into the same records; a parser success is '
              'never an integrity result')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_wrong_form_is_refused_and_a_fault_in_the_data_is_kept_as_a_coded_issue.py',
               'the same split across the other forms, with what each adjusts: whether the failure is '
               "required where the record's own facts show the fault, whether the list of codes is closed, "
               'and whether joining parts may lose an issue'),)}
