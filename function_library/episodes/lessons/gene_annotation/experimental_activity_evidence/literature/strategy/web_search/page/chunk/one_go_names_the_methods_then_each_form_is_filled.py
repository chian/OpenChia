LESSON = {'topic': 'One go: the model names which methods of a fixed list the passage reports, several or none, and '
          "each named method's form is then filled in the same go",
 'use_when': 'a small Episode reads one piece of text it is handed and pulls structured facts out of it; the '
             'piece may report several kinds of thing, each with its own form, or none; the parent that '
             'chose the piece has not read it and cannot say which kind to look for',
 'files': ('task.py', 'episode.py', 'goal.py'),
 'says': 'Its one choice is a naming: which methods of a fixed list the passage itself reports a result of, '
         'several or none. Its task offers one action, extract, and decide always asks for the naming, so '
         "the model never chooses a tool or a step; what it chooses is the list inside the action's "
         'arguments. The list is built by code from the relation the claim states: every method of every '
         'sheet class that lists that relation, each shown with one plain line of what it is. The parent '
         'names no method because it has not read the passage; the Episode that reads it does. A method the '
         'passage only mentions as background, cites from other work or proposes for later is not named. '
         'Then, in the same go and with no further choice, the model fills the form of each named method, '
         'one after another, and each accepted form is held as one record; a naming of none ends the go with '
         "no record. Code, never the model, picks the form by the name and later the grader by the record's "
         'type, and the model never calls a grader. Every method the passage reports is named, with no cap '
         'on how many; whether a cap is ever needed is learned by watching how it behaves in runs. A naming '
         'that does not fit its schema is sent back to the same model, shown its answer and what is invalid, '
         'for the same naming in a valid form: that repairs the form of the answer and judges nothing of the '
         'choice. No choice ends the Episode; its stop rule does. In this chain the choice of which piece is '
         'read next belongs to the parent, which offers its unread pieces one at a time, and this Episode '
         'only reads the piece it was given.',
 'leads_to': (('literature/lessons/literature_leaf_extraction/method_request/the_reader_first_names_the_methods_its_text_reports_and_code_then_fills_one_form_for_each.py',
               'How code builds the list of methods from the relation the claim states, what the naming asks '
               'in words, and how its schema admits only methods that have a form.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/the_form_filled_is_the_graders_input_checked_by_code.py',
               'What the form of each named method holds, how code checks its quotes on the same go, and '
               'what a refused form does to the go.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/one_window_a_go_in_document_order.py',
               'The variation for a text whose useful pieces are spread over it: the same naming and fill, '
               'made on each window of the remaining text in document order.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/one_reading_child_a_go_from_parts_not_yet_read.py',
               'The parent that chooses which unread part this Episode is given, without reading the text '
               'itself.'))}
