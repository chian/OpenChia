LESSON = {'topic': 'A reader of one long text, handed the next unread window each go in document order: its model '
          "only names which kinds of fact the window reports, then fills each kind's form",
 'use_when': 'one long text must be read from start to finish because the facts sought are spread across it '
             'and no piece can be ranked or skipped beforehand; an Episode that works through a list of '
             "pieces one a go with no choice of which comes next; deciding what a reader's model chooses and "
             'what code decides for it',
 'files': ('task.py', 'messages/internal_summary.py', 'goal.py', 'episode.py'),
 'says': 'Each go is the first window still on its list, and code, not the model, chooses it: the internal '
         'summary takes the commissioned windows less one for every extract already run, reads the first '
         "one's bytes from the stored text, and the task asks the model only which methods of a fixed list "
         "that window reports, several or none. The task offers one action, extract; the model's choice is "
         'the list of methods inside it, never a tool, a window or an order. In the same go, with no further '
         'choice, the form of each named method is filled from the window and held as one record, so a go is '
         'one window whatever it brings.\n'
         'The circumstance is a long running text whose useful pieces are spread over it: where the pieces '
         'can be ranked and only the best read, the parent hands one passage to its sister that reads a '
         "single chunk, and this reader is the parent's other option, the one that scans the whole remaining "
         "text. Its parent's code offers it whenever prose chunks remain on the parent's list, and the "
         "parent's model is told it is the choice when the useful pieces appear spread across chunks; it "
         'hands it every prose chunk still on that list, in document order, with neighbouring chunks that '
         'touch or overlap joined into one window. A window is therefore a stretch of running text between '
         "tables and pieces already taken off the parent's list.\n"
         'Nothing carries over from one window to the next. The model of a go is shown the relation the '
         "claim states, the methods with one plain line each, and this window's text; not the earlier "
         'windows, not what they gave, not the credit or the stop rule. The extraction code can show a model '
         'the fields an earlier fill of the same window stated, for a second pass; here no window is read '
         'twice, so that never happens. Assembling what one experiment reports across several windows is not '
         "this Episode's work: its records are joined into one grader by the parent's code (see the lesson "
         'on grading). Use this shape where each piece can be read on its own and joined later by code; '
         'where reading a piece needs what earlier pieces said, this shape does not fit.\n'
         'A decision asked for with an empty list raises, because the stop rule has already ended the '
         'Episode by then. A naming that does not fit its schema is sent back to the same model for the same '
         "naming in a valid form; that repairs the answer's form and judges nothing of the choice. No choice "
         'ends the Episode; its stop rule does.',
 'leads_to': (('literature/lessons/literature_leaf_extraction/method_request/the_reader_first_names_the_methods_its_text_reports_and_code_then_fills_one_form_for_each.py',
               "The naming and the fill in detail: how the list of methods is built from the claim's "
               'relation, what the schema lets the model name, and what a refused form does to the whole '
               'go.'),
              ('literature/lessons/literature_leaf_extraction/representation_content/a_reading_episode_is_told_where_its_text_lies_and_one_extraction_serves_a_passage_a_table_and_a_document_read_in_order.py',
               'What this reader shares with the passage and table readers and the three things each '
               'adjusts, its noun, a reading sentence and its input list, so a reader of a new shape of text '
               'is made by changing only those.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/one_reading_child_a_go_from_parts_not_yet_read.py',
               "The parent's choice each go between this reader and the readers of one chunk or one table, "
               'and how the prose chunks inside the windows that gave a record are taken off its list.'))}
