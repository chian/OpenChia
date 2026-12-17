LESSON = {'topic': 'Told a list of byte windows of a text held in custody, checked in order on arrival; hands back '
          'its credit, three counts and one record reference per method per window, never text',
 'use_when': 'a parent hands a child a list of pieces of a long document it holds and needs back what was '
             'extracted in a form its code can use; keeping a message small by sending references and ranges '
             'rather than text, with nothing cut at a length',
 'files': ('messages/read_from_parent.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': "Its assignment is controlled data: the source's reference, which stored representation of the "
         'source the windows are taken from, the list of byte windows [start, end] to read in document '
         'order, the relation the claim states from a fixed list, and the reference of the proposed '
         'annotation the extraction is for. The parent names no method because it has not read the text. The '
         'text itself is not in the message: the source and the artifact of its text are passed in custody, '
         "and the internal summary reads each window's bytes from that artifact when its go comes. "
         'read_from_parent is the only place the assignment is read, and it refuses a commission whose '
         'windows are empty, run backwards or overlap the one before, since that is a wrong commission and '
         'the reading in order depends on it.\n'
         'It has no children. It hands back its credit and a finding of three counts over every record held '
         'from every window: stated (the fields each record states, added up), newly_stated (the distinct '
         "fields) and asked (the fields of the named methods' forms); and, when the parent selects them, the "
         'references of the records that stand, one per method per window. Its parent always selects them. '
         "No text the model wrote and no record's content travels up; the parent's code reads the records by "
         'reference and grades them. The message is made small by densifying, never by cutting: the whole '
         'extraction is in the records, and what travels is the numbers that say how full it is and the '
         "references that reach it. Beside each such return the parent's model is shown the windows it "
         'handed out and the method each returned record names, so it sees what the reading brought, and the '
         'parent does not add the credit to its own.',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/a_child_is_told_a_byte_range_and_hands_back_counts_and_references.py',
               "The parent's side of this exchange: how its code builds the commission from its model's "
               'pick, and what it takes from the return and shows its decider.'),
              ('literature/lessons/literature_leaf_extraction/representation_content/a_reading_episode_is_told_where_its_text_lies_and_one_extraction_serves_a_passage_a_table_and_a_document_read_in_order.py',
               "How each window's bytes are read from the stored representation the commission names, and "
               'why a source lacking that representation is refused rather than another one read.'),
              ('literature/lessons/literature_leaf_extraction/extraction_state/one_standing_record_per_experiment_and_what_its_fields_count.py',
               'Which records stand, one per method and window, and how the three counts that go up are '
               'taken from every record held.'))}
