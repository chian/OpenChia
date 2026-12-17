LESSON = {'topic': 'The store of the endpoint reading: every source is authorized before and while it is read, a '
          'refused one stops the call instead of becoming a partial result, and the sheet is saved once with '
          'the forms it was made under and every source behind it',
 'use_when': 'building the store of a reading that works from pictures and passages the Episode names, where '
             'a part that fails for a scientific reason is kept as an empty cell but a source the Episode '
             'may not read stops the call and is not kept as one, and where a saved sheet must be readable '
             'later with no source opened',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'Point: LiteratureEndpointSignalRepository is the store of the endpoint family. Its pattern (one '
         'call reads, calculates and saves once; reading back checks and does not recompute; a parent gets '
         'only the cells it asked for) is in the lesson named below, and its custody, left to the store the '
         'Episode is given, in the other. This is what is particular here.\n'
         'populate(context, arguments, operation_key). The request must fit its closed form (the next '
         "lessons). The cells the Episode's assignment asks for, a list of components, must equal the "
         "request's requested_cells in content and order; a difference raises. Every source the request "
         "names (the evidence, the picture, each quoted passage's source, the covariance file) must lie in "
         "this Episode's scope and, for an Episode working on or below one page, one that descends from that "
         'page. The reader is then given a callback that does the same check at each read, takes the '
         "artifact of the original or of its text, and requires that the artifact's name be the hash of its "
         'bytes.\n'
         "A refusal is a stop. The reader keeps a failing part as that part's own error and goes on (a "
         'picture with no ink, a quote that does not match); a source the Episode may not read is not kept '
         'that way. The store therefore remembers every refusal made inside the callback and, once the '
         'reader has returned, raises the first, so an access refused to the Episode is never saved as an '
         'empty cell. Every source the reader opened is checked again after.\n'
         'Saving. The ancestors of the sources are collected through their parent references, so each row '
         'can name every source behind it (source_scope). In one transaction the store saves, as artifacts '
         'named by their content, the payload (the extraction, the sheet, the row templates, the metadata of '
         'every source behind it, and the forms of the request, selection, extraction, sheet and rows as '
         'they were when saved) and the request; then one source record (provider, version, parent sources) '
         "whose reference is the sheet's reference; the rows are validated against the form of rows. Calling "
         'again with the same key and the same work names the same sheet and reports no changed record. This '
         'family saves no records of subject, experiment or conditions (it has no binding fields): what the '
         'source says about them goes up in each row as the windows of the quoted passages the Episode '
         'chose.\n'
         'Reading back. read(reference) raises endpoint_saved_binding_mismatch when a saved part is missing, '
         'malformed or does not fit the others (an error the checks themselves raise, such as a hash that is '
         "not its content's or a form a saved object does not fit, is raised as it is): the record must be "
         'the one its content makes, the saved request and rows forms must equal the forms written in the '
         "store, and the saved forms must nest (the selection equal to the request's, the extraction's "
         'arguments equal to the selection, the extraction inside the sheet), the sheet must hold the '
         "extraction and the cells asked for, every row template must equal its cell, and every row's quoted "
         'windows must be the slices of the saved quotes at the spans given; the saved metadata of each '
         'source behind it must still equal what the store holds for it. No source is opened, no cell is '
         'calculated again. project_cells copies the asked components of a saved sheet; '
         'validate_returned_values requires each row a report returns to equal the saved row of its '
         "component, with no repeats; fact_cells checks that each sheet named is within the Episode's scope "
         'and gives the asked components of it; selected_sheet_refs reads every held sheet before naming it, '
         'so a sheet that no longer reads is raised and not listed.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_endpoint_signal_inputs.py',
              'read_endpoint_signal_inputs keeps each failing part as its own error; this is why the store '
              'must raise a refused access itself'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_storage.py',
              'the same store for the other kind of evidence: it keeps its own ledgers of operations and of '
              'received cells and checks run and Episode ids; its reader, calculator, forms and rows are the '
              'same'),
             ('literature/literature_task_families.py',
              'the row of this family: its cell namespace, its instruction, its repository, the commission '
              'field requested_endpoint_signal_components and the population tool it fills')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the pattern this store follows: one call reads, calculates and saves once, reading back '
               'checks without recomputing, and a parent gets only the cells it asked for'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'why this copy keeps no ledger of operations or receipts and leaves custody to the store the '
               'Episode is given'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'why the forms are saved with each sheet and compared on reading back: a return form only '
               'grows beside the old one, so a saved sheet keeps the meaning it was saved under'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_storage/endpoint_signal_operation_schema/a_request_names_a_selection_and_the_windows_of_each_quoted_passage_that_may_come_back.py',
               'the request this store takes, and the rules on the windows of quoted text it lets come '
               'back'))}
