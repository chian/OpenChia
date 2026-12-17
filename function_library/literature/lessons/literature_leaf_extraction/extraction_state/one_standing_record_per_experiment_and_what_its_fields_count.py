LESSON = {'topic': 'What a reading Episode holds of its extractions: every record kept, one standing per experiment '
          'and window, the fields stated counted once against the fields the forms asked',
 'use_when': 'an Episode extracts records from pieces of a document, may extract the same piece more than '
             'once or several kinds from one piece, and needs from its records a measure of how full its '
             'extraction is and the set of records its parent should grade',
 'files': ('messages/internal_summary.py', 'credit.py'),
 'says': "extraction_state reads the outcomes of the Episode's extract goes and returns where the extraction "
         'stands: the records held (a record is kept by its content, so the same answer held twice is one '
         'record), the records that stand, the field counts, the methods named, and the fields the standing '
         'records state and leave unstated.\n'
         'One record stands per experiment reference, that is per kind, source and window '
         '(literature_identity_extraction.one_record_per_experiment): a later extraction of the same window '
         'supersedes and is not merged, the record stating the most fields stands, and a tie goes to the '
         'latest. Nothing is deleted; the superseded record is still held. Records of different windows are '
         'never chosen between here: they are all handed up, and the page groups them into one grader per '
         "experiment, since one experiment's facts are often spread over several passages and tables. "
         "Deciding which records belong together is that separate grouping step, not the reader's.\n"
         'The counts (field_counts) are taken over every held record, the superseded ones too, and are what '
         "a reading Episode's credit is built from (see the lesson on the credit of a reading Episode). A "
         'field is stated when a record states it: a quantity or operand with a point value, a fact answered '
         'other than unknown or not_applicable, a choice that is not None, an asked identity key that is not '
         'None. stated adds up what each record states; newly_stated counts each field of each kind once, at '
         "the first record that states it; asked counts the fields of each kind's form once, however many "
         'records of that kind are held, so the records of two methods of one text are counted apart and '
         'newly_stated never exceeds asked.\n'
         'Which fields the standing records already state and which they leave unstated are returned so that '
         'a further pass over the same text can be told them, with the continuation paragraph of the '
         'instructions; with a window_start only the records of that window are used for this, so a document '
         'read window by window shows each window its own. The reading Episodes built here offer each text '
         'once: once something has been extracted it is no longer an option, as on a checklist; so for them '
         'both lists are always empty when a text is read.\n'
         'No number is fixed here: the counts are counts.',
 'seen_in': (('literature/literature_identity_extraction.py',
              'one_record_per_experiment, stated_fields and asked_fields: which record stands and what '
              'counts as stated'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/internal_summary.py',
              'one passage read once'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/messages/internal_summary.py',
              'windows read in document order, each shown only its own records'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              "the page keeps one standing record per experiment over all its readers' returns")),
 'leads_to': (('literature/lessons/literature_leaf_extraction/newly_stated_share/a_reading_episode_earns_by_the_fields_of_its_forms_it_newly_states.py',
               'the credit built from these counts'),
              ('literature/lessons/literature_leaf_extraction/representation_content/a_reading_episode_is_told_where_its_text_lies_and_one_extraction_serves_a_passage_a_table_and_a_document_read_in_order.py',
               'why each text is read once, so the lists of stated fields stay empty in these readers'),
              ('literature/lessons/literature_identity/group_leaf_records/records_of_one_experiment_are_grouped_by_what_both_state_and_merged_without_picking.py',
               'what happens to the standing records of different windows: the page groups them into one '
               'grader per experiment'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'the whole chain these counts and records go up in: a reading leaf sends its credit, three '
               'counts and the references of its records, and the page above groups, grades and scores '
               'them'))}
