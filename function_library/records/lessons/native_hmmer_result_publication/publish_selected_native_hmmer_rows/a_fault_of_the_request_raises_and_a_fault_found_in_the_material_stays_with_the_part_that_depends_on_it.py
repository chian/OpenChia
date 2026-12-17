LESSON = {'topic': 'In keeping a result, a fault of the request raises and keeps nothing, while a fault found in the '
          'material is kept as a failure beside all that could still be made, attached to the file, the row '
          'or the selected field that depends on it; one stance, set at three grains',
 'use_when': 'keeping and publishing what an outside program or a data service gave back, where some files, '
             'rows or fields will be missing, unbound or invalid and the rest must still be kept and handed '
             'on, each shortfall told with the part it belongs to, a missing number never read as zero and a '
             'row with no subject never read as evidence about one',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Two kinds of fault are kept apart. A fault of the request (what the caller handed in is malformed, '
         'contradicts itself or contradicts what is stored) raises and publishes nothing. A fault found in '
         'the material (a captured file that is missing or of the wrong digest, a program that ended badly, '
         'a row that cannot be bound, an invalid value) is kept as a failure with a stage and a code, beside '
         'everything that could still be made, and attached to the part that depends on it, so it spoils '
         "nothing else. The code's comment for one row: 'an absent association differs from a supplied "
         "association that failed validation. Keep each failure local to its row.'\n"
         '\n'
         'What raises. In the local preparation: a policy that is not a LocalJobPolicy, a selector not valid '
         'for the program, a bundle not of the expected kind (BLAST: one that differs from its stored copy '
         'or fails revalidation), a captured item of the wrong shape or matching no declared file or one '
         'twice, a bundle that declares a file twice, a folder that belongs to another request, an '
         'interrupted earlier preparation, and (BLAST) a failure on a repeat that the saved record did not '
         'have. In publication: every check of the source and the retained grading, and faults of the '
         'selected rows as a whole (HMMER: a record key twice, a row of another version or family, measures '
         'not exactly those asked; BLAST: a complete row named twice or not by its own key, a saved '
         "selection other than the one chosen again; both: a returned row that fails its family's closed "
         'form). In the BV-BRC publication: any supplied input that is not exactly what the selection names. '
         'In the UniProt binding: every conflict of a bound row, for the whole page.\n'
         '\n'
         'What is kept, at three grains.\n'
         '- The file and the run (native HMMER, native BLAST preparation). Failures are rows {stage, code, '
         "record_key}: 'custody' for each captured file missing, unreadable, of the wrong digest or not the "
         "original selected bytes; the failures the bundle already carries; 'native' when the program's "
         "return code was not 0; the grading process's stage when it ends non-zero or its launch fails with "
         "AcquisitionError, OSError or ValueError (the error's own code where it has one, its type, text and "
         "operational facts kept as the receipt); 'binding' for an operand the grading process could not "
         "bind; and the failures of the process's own manifest. They are merged without repeats by (stage, "
         'code, record_key). Every file that exists is kept as an artifact, the diagnostics too, and '
         'numerical_complete is true only when the process says its numbers are complete and no failure '
         'remains (BLAST also needs sheet, scores, selected rows and complete rows all kept). When the '
         'grading made no selected rows, publication still passes its checks and returns the source '
         "reference, no rows and the preparation's failures, so a failed grading reaches the receiver as "
         'failures and not as an absence.\n'
         '- The row (publish_selected_native_hmmer_rows, publish_selected_native_blast_rows). Every selected '
         "row comes back whatever became of it, first with status 'invalid' if the native row is marked "
         "invalid and 'unbound' otherwise. A binding already rejected while grading stays with its row under "
         "that rejection's code (HMMER finds it among the preparation's failures of stage binding by the "
         "row's record key; BLAST raises the operand's binding_error). A row with no subject binding stays "
         "'unbound': a measurement with no invented subject. Any other fault (the stored sequence does not "
         'match, the interval is outside the scope, a supplied reference has another accession) makes it '
         "'invalid'. Either way a failure of stage 'publication' with the code and the record key is added, "
         'an error that is not a plain refusal becoming *_row_publication_failed, and the next row goes on. '
         'The references and the observation of a row are made in one store transaction, which rolls back on '
         'any error, so a row publishes all its records or none. A number a row cannot give is listed as '
         'unavailable under its name with a reason, never filled with zero.\n'
         '- The selected field (requested_projection_failures, BV-BRC). The saved grading holds more than '
         'one receiver asked for; a failure counts only where what was asked depends on it. An accurate '
         'missing value, an unselected value and a zero are valid typed results, never failures, and the '
         'issues bvbrc_schema_observed_variant and bvbrc_input_unavailable are told as facts. An invalid or '
         'unrepresentable number, a conflicting metadata value, an ambiguous join, a sequence of the wrong '
         'type or an incompatible input is a failure when it lies in a field the projection selected, or in '
         'an issue that names no field. Always failures: issues of a page as a whole, a response body that '
         'is incomplete, and a parse that gave no sheet (which must say it failed and give its failures). '
         "The fields that matter follow the selection's family: for rows of a collection the chosen fields "
         "and the collection's unique key in the chosen rows; for features and sequences the chosen feature "
         "metadata and the identifying, hash, sequence and length fields in the rows the join's edges point "
         'at, an edge in conflict or of the wrong type being a join conflict; for measurements of an '
         'experiment the identifying fields, the chosen measurements and the chosen result-level metadata, a '
         'supplied field told without a field name since it is outside the native list. Failures are kept '
         "once each by their digest. The docstring: 'invalid unrelated fields do not reject a narrower "
         "projection'; it is 'an operational endpoint assessment, never scientific acceptance'. The result "
         "is kept anyway, its status 'partial' and its failures in the feedback.\n"
         '- The UniProt binding sits between: a row of the page with no stored reference is passed over, not '
         'refused, and its caller (the import of a retained page) must already have reported for it a '
         'failure saying the row could not be published, or it raises '
         "uniprot_publication_omission_not_reported; the page's counts still count every usable row and the "
         "publication's records are the bound subset, so the two compared show what was left out. A conflict "
         'in a row that is bound refuses the whole publication, and so does an ordinal in the mapping that '
         'the page does not have.\n'
         '\n'
         'Which grain a designer wants. Rows that are independent measurements, where one that cannot be '
         'bound must not stop the others, take the row grain and the unbound/invalid split. A kept result '
         'read by receivers who each ask for part of it takes the field grain, so a defect in a column '
         'nobody asked for does not make a narrower request partial. A binding whose rows were stored by the '
         'same run takes the whole-page refusal for a conflict and has its caller report each row it left '
         'out.\n'
         '\n'
         'Fixed numbers: none. The two fixed sets of codes in the BV-BRC check (what is not a failure; what '
         'makes a value invalid) are definitions in automatic checking code; no decision of an Episode turns '
         'on them.',
 'seen_in': (('records/native_hmmer_result_publication.py',
              'publish_selected_native_hmmer_rows: the per-row try with rejected_bindings, unbound versus '
              'invalid, the transaction, the failure with the record key; _captured_custody and '
              '_prepare_native_hmmer_grading: what raises and what becomes a failure row, '
              'numerical_complete'),
             ('records/native_blast_result_publication.py',
              "_publication: the same per-row stance, the binding_error raised as the row's code; "
              '_prepare_native_blast_grading: custody failures sorted, all merged without repeats, the '
              'manifest that is not of the expected kind kept as a failure, completeness needing every '
              'artifact'),
             ('records/bvbrc_data_publication.py',
              'requested_projection_failures and _row_failures: a failure only where the selected projection '
              'depends on it; publish_bvbrc_data keeps the result and tells it partial'),
             ('records/uniprot_publication.py',
              'bind_uniprot_publication: an ordinal with no stored reference passed over, a conflict '
              'refusing the whole page'),
             ('tools/sequence_homology_evidence_tools.py',
              '_import_uniprot: every row left out must have a reported failure, or '
              'uniprot_publication_omission_not_reported'),
             ('jobs/native_*_result_*.py',
              'where the failures of the grading process and the rejected bindings by record key are '
              'written'),
             ('readers/hmmer_native_result_views.py',
              'row_schema: the closed row form with its status, measurements and unavailable measures'),
             ('readers/blast_pairwise_result_views.py',
              'row_schema and projected_measurements: the closed row form, and an unavailable measure with '
              'its reason'),
             ('readers/gene_context_evidence_bvbrc_data_fields.py',
              'FIELD_REGISTRY: the unique key a row selection always includes')),
 'leads_to': (('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'the whole path of keeping a result along which these failures are kept, built four ways'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'the checks that make a fault of the request: every joint made again from what is kept and '
               'refused unless equal'),
              ('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'how the receiver is told a number or a request that could not be filled: a reason or a typed '
               'entry, never a zero or a gap'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/a_failure_is_never_read_as_an_empty_result.py',
               "the same rule in an Episode's own steps: a result that cannot be told from a failure is "
               'reported as a failure, and the code goes up so the parent knows why'))}
