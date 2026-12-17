LESSON = {'topic': 'A table reader is the same shared extraction as the prose reader, called with two pieces of its '
          'own: the name of what it reads and one sentence on how a table states a value',
 'use_when': 'several small Episodes read different kinds of text (prose passages, tables, a whole document '
             'in order) and fill the same forms from them; deciding what each reader keeps of its own and '
             'what it takes from one shared function; telling a model how to read values and write unique '
             'quotes from a table, a grid or a spreadsheet laid out as text',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py'),
 'says': 'This Episode adds almost nothing of its own: the naming of methods, the forms, the quote checks, '
         "the record, the field counts and the state shown are the shared leaf extraction's, the same "
         'functions its sister that reads one prose chunk calls. It passes two pieces of its own. TEXT = '
         "'table' is the noun of every instruction and the key under which the model is shown the text, so "
         "every rule the model reads speaks of the table. READING is one sentence added after the method's "
         "instructions: a value stands in a cell and belongs to that cell's row and column, so read it with "
         "its row label and its column heading; take its unit from the cell, or from its column's heading "
         'when the cell has none; a quote is a span of the table text as written, and when the value alone '
         'occurs more than once, extend the quote along its row until it occurs once. The general rule every '
         'reader gets says to extend a repeated quote with its neighbouring words; for a table this sentence '
         "says which neighbours, those of the value's row, and where a unit is found when the cell has none. "
         'The prose reader passes no such sentence.\n'
         'The reason for building it so: one shared function that is easy to adjust for each use manages '
         'many uses better than a copy per use or one function that tries to do everything, and a difference '
         'between the copies is customization for the use, not drift to be removed. So a designer who adds a '
         'reader for a new kind of text (a figure legend, a list, a log) calls the shared extraction with '
         'its own noun and its own reading sentence and keeps everything else shared; a sentence goes in '
         'only where that kind of text states values in its own way.\n'
         "What it reads is one table region the page's code found in the paper's text: an HTML table, a "
         'markdown table, or a block of lines split evenly by tabs, commas, semicolons or wide spaces. The '
         "region is a byte window of the stored text, read whole and never cut, and it holds the table's "
         'lines only: a caption above the rows lies in the neighbouring prose chunk, which no prose chunk '
         "lets overlap a table. A selection of a spreadsheet's sheet is not offered, because there is no "
         'text rendering of a sheet for the reader to quote. Each record carries its method and its source, '
         "and its experiment reference is the method, the source and the table's byte range, so the records "
         "of different windows stay apart. The page groups by source and method: a table's records go into "
         'one grader with the prose records of the same paper and method unless a stated identity conflicts, '
         'because what one experiment reports may lie across several chunks and tables.',
 'shows': 'from function_library.literature.literature_page_content import page_candidates\n'
          '\n'
          "text = ('Binding was measured by surface plasmon resonance. ' * 10\n"
          "        + '\\nTable 2. Binding constants.\\n| analyte | KD (nM) |\\n|---|---|\\n| ParB | 35 |\\n| "
          "ChpT | 120 |\\n'\n"
          "        + 'The mutant bound more weakly. ' * 10)\n"
          'content = text.encode()\n'
          'for part in page_candidates(content):\n'
          "    print(part['candidate_type'], part.get('parser_hint'), "
          "repr(content[part['start']:part['end']][-40:]))\n"
          '# the table region holds the four table lines; the caption ends the prose chunk before it\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/representation_content/a_reading_episode_is_told_where_its_text_lies_and_one_extraction_serves_a_passage_a_table_and_a_document_read_in_order.py',
               'How the passage reader, this table reader and the reader of a document in order are each '
               'told a source, a stored copy of it and a byte window and read those bytes themselves, and '
               'how the input list keeps a piece from being read twice.'),
              ('literature/lessons/literature_leaf_extraction/method_request/the_reader_first_names_the_methods_its_text_reports_and_code_then_fills_one_form_for_each.py',
               'How the naming of methods this reader shares works: the model names every offered method the '
               'table reports a result of, code fills one form for each, and the reading sentence goes into '
               'the fill and not into the naming.'),
              ('literature/lessons/literature_leaf_extraction/extraction_instructions/one_instruction_text_per_kind_and_shared_rules_added_to_each.py',
               "Where the noun and the reading sentence go in what the model reads: after the kind's own "
               'text and before the quote and identity rules every kind shares.'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'The code check the reading sentence helps a quote pass: every stated quote must occur in the '
               'text exactly once, or the form is refused with the field named.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/records_kept_unchanged_and_regrouped_into_one_grader_per_experiment.py',
               "How the parent joins a table's records with the prose records of the same paper and method "
               'into one grader, and when a stated identity keeps them apart.'))}
