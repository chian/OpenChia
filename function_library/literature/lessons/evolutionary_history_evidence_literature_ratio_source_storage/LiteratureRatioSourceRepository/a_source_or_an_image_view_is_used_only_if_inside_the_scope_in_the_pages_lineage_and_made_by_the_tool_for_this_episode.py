LESSON = {'topic': 'What the store of a printed-signal sheet lets an Episode read: only sources inside its scope and '
          "its page's lineage, and only image views a tool made that lie inside its scope, each tied back to "
          'the original by its own records',
 'use_when': 'giving a reader the bytes of papers and images when the calculation must be able to show that '
             'every number came from a source the Episode was allowed to use and from a view held in its '
             'scope, and that a saved sheet can be checked again later against the same holdings',
 'files': ('task.py',),
 'says': 'This copy of LiteratureRatioSourceRepository is built from the store alone (its constructor takes '
         "the store and the origin of the evidence: 'reported_source' or 'synthetic_fixture'); what the "
         'Episode holds is what its store holds. In populate the store hands the reader two callbacks and '
         'authorizes the whole set of dependencies named in the selection before any bytes are read: every '
         "source and every view is inside the scope of the context, each record's identity is recomputed "
         "from its content and must equal its reference, each artifact's bytes must hash to its reference, "
         'and parents of the sources are authorized too. The dependencies are listed in sorted order, '
         'because the roster is a set of custody dependencies and canonical JSON would sort object keys, so '
         'the order of discovery cannot be what defines it.\n'
         "A source read for a literature page must be the page's own source or a source derived from it, "
         'found by following parent references from the one asked for up to the page; a source outside that '
         "lineage is refused ('literature_reading_outside_assigned_source'). A text representation of a "
         "source that has none is refused ('literature_source_representation_unavailable').\n"
         'An image view is accepted only if the store holds it as a view made by a tool '
         "('selected_native_image_frame'), whose display image is itself a tool-made source of provider "
         "'image.view' whose version is the view's software version, whose only parent is the original "
         "image, carries no text, and whose request artifact is exactly the view's own fields; the "
         "original's and the display's artifacts must be the ones the view names. The view's receipt (run, "
         'Episode, a reference to the operation, the hash of the view) is made from what the store says '
         'produced the view; this copy does not compare that producer with the current Episode (a view must '
         "lie inside the context's scope, and nothing more is asked of who made it), and the saved check "
         'requires one run and one Episode behind all the receipts of an extraction. The reader checks the '
         'pixels of the view against its metadata.\n'
         'Reading back. read(sheet_ref) rebuilds the context from the saved request (role, assignment, '
         'scope), authorizes the same roster and requires it to equal the saved one; the saved sources and '
         'views must still be the stored records with the bytes of the saved digests; the saved calculation '
         'artifact must hold the same sheet and the hash of the saved extraction; then the saved check runs. '
         'Nothing is read from the papers again and the calculator is not run again; the saved check derives '
         'each part again from the saved parts.\n'
         'What this copy is for: the system that runs Episodes gives each one a store holding its own '
         'records and the records it received, so this class keeps no ledger of operations or receipts and a '
         'repeated operation key is not compared with the earlier call; the other copy of the family keeps '
         'that custody itself.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_ratio_source_storage.py',
              '_source, _view_records, _dependencies and _view_receipt: the authorizations; populate and '
              'read: where they run'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_inputs.py',
              'read_relative_signal_source_inputs: the callbacks are called for every dependency before any '
              'decoding')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'The base store this class builds on, and what leaving custody to the store given means for '
               'replay and receipts.'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               "The whole of what a family's store does, with the custody of the copy that keeps ledgers."),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/read_relative_signal_source_inputs/a_printed_figure_value_is_read_from_the_episodes_own_view_by_authenticating_the_region_and_parsing_the_literal.py',
               'What the reader does with the sources and views this store authorizes.'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/this_copy_of_the_store_keeps_its_own_custody_and_takes_only_views_the_episode_itself_made.py',
               'The other copy of this store, which keeps its own custody: bound to one run, it replays a '
               'repeated key and takes only a view the Episode itself made.'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               "The whole path this store ends, from the Episode's form to the cell a grader takes."))}
