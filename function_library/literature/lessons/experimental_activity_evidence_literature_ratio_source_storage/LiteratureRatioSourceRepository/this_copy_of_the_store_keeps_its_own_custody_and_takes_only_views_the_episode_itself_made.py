LESSON = {'topic': 'The store of a printed-signal sheet that keeps its own custody: bound to one run, it replays a '
          'repeated key, reads a sheet back only as the outcome of its saved operation, and takes an image '
          'view only if the Episode itself made it',
 'use_when': 'building the store of calculated cells for a system that does not itself scope what each '
             'Episode holds and how it came to hold it, so that the store must refuse a call from another '
             'run, return the same outcome when the same work is asked again, refuse a key reused for '
             'different work, and make sure that an image an Episode read numbers from was made by that '
             "Episode's own action",
 'files': ('task.py',),
 'says': 'This copy of LiteratureRatioSourceRepository is built from a store and a run (its constructor '
         "takes both, and the evidence origin, 'reported_source' or 'synthetic_fixture'). What the Episode "
         'may read, and what a repeated call returns, is decided by this class and two ledgers of its own; '
         'the other copy of the family leaves all of that to the scoped store it is given. What is the same '
         'in both (the reader, the calculator, the saved check, the records saved for each meaning, the rows '
         'handed up) is taught with the other copy.\n'
         'What is particular here.\n'
         "- A context of another run is refused ('literature_run_mismatch'), and so is a missing or empty "
         'operation key.\n'
         '- Every source and every image view the request names must be among the records the Episode '
         "received and inside its scope ('literature_source_not_received', "
         "'relative_signal_view_not_received', 'literature_source_outside_scope'); the source behind a view "
         "and the view's display image are added to them. An Episode working on one page, or below one, may "
         'read only sources that descend from that page, found by following parent references '
         "('literature_reading_outside_assigned_source'); the parents of those sources are followed inside "
         'the scope only, with no further need to have received them. This check is done before anything is '
         'replayed, so a repeated call whose sources the Episode no longer holds is refused.\n'
         '- The signature of the work is the whole request: the arguments, the scope, the evidence origin, '
         'the role and the assignment. The same key with the same signature reads the saved sheet back '
         '(which checks it again) and returns the saved outcome, running neither the reader nor the '
         'calculator again; the same key with another signature is refused '
         "('operation_key_reused_for_different_work'). The operation row is saved in the same transaction as "
         'the sheet, after the saved check has passed.\n'
         '- An image view must be one this Episode made. Besides the checks every view passes (a view made '
         "by a tool, its display image a tool-made source of provider 'image.view' whose only parent is the "
         "original, its request equal to the view's own fields), the store's receipt for the view must say "
         "'produced', that the Episode's own action made it, and not that it was handed to the Episode; "
         "otherwise the call is refused ('relative_signal_own_view_action_required'). The family's "
         'instruction tells the Episode to examine the native image view received by its own episode before '
         "nominating a printed literal; this is the check, on the store's side, that the view is the "
         "Episode's own. The receipt the store hands the reader has four fields: the run, the Episode, the "
         "view and the unit that produced it. The reader's closed form for the receipt of a view has six "
         '(run, Episode, decision index, operation reference, result digest, view), so for a view the reader '
         "refuses this receipt with 'schema_mismatch' at 'view.receipt'; a request that names no image view "
         'does not meet this.\n'
         '- Reading back: read(sheet_ref) requires the saved request to name this run, the operation row of '
         "the request's Episode and key to exist (a sheet cannot stand without the operation that made it) "
         'and to carry the same signature, the saved outcome to name this sheet and the operation reference '
         'its key makes, and the roster of sources and views, rebuilt under what the sheet itself saved as '
         'received, to equal the saved one. The reader and the calculator are not run again; the saved check '
         'derives the values again from the saved operands.\n'
         '- project_cells takes the list of records the Episode may use and refuses a sheet outside it '
         "('literature_sheet_not_received'); validate_fact_values refuses a context of another run and then "
         'checks the returned cells against what the Episode received.\n'
         'Circumstance. The system that runs Episodes keeps receipts and custody itself: it scopes the store '
         'each Episode gets and records how the Episode came to hold each record, so that recording, tracing '
         'and replay work for any Episode that follows the system, and a store then need hold none of these '
         'ledgers. So the other copy is the one to copy; this copy shows what that custody holds. It is also '
         'the base class of two other stores of this kind of evidence, which reuse its authorization of '
         'sources: the store of the gel sheets and the store of the controlled-response sheet.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_storage.py',
              "the base: operations_ledger and received_ledger, _operation and _save_operation, read's "
              'shape, receive_cells and received_cells, which this class does not override'),
             ('literature/experimental_activity_evidence_literature_ratio_source_storage.py',
              '__init__ (run id), _source and _dependencies (received, scope, page lineage), '
              "_own_view_receipt (the receipt must say 'produced'), populate (the signature and the replay) "
              'and read (the operation row)'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_storage.py',
              'the same store with no run id and no ledgers: no run check, no replay of a key, no received '
              'list, and a view receipt made from what the scoped store says produced the view'),
             ('literature/literature_gel_storage.py',
              'LiteratureGelRepository extends this class and calls its _source for each source it reads, '
              'parents with direct=False'),
             ('literature/experimental_activity_evidence_literature_controlled_response_storage.py',
              'LiteratureControlledResponseRepository extends this class and calls its _source in the same '
              'way')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               "the whole path this store is the last step of, from the Episode's form through the reader, "
               'the calculator and the saved check'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_source_or_an_image_view_is_used_only_if_inside_the_scope_in_the_pages_lineage_and_made_by_the_tool_for_this_episode.py',
               'the other copy of this store, which leaves custody to the scoped store it is given and is '
               'the one to copy, with the authorizations both share'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the whole store pattern, with these ledgers, that this class specialises'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "how deep each family's store checks a saved sheet on a replay and on a read, and where this "
               "store's choice sits among them"),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'how the gel and controlled-response stores, which are built on this one, bind themselves and '
               'their sheets to the row form by a descriptor')]}
