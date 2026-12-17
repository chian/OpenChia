LESSON = {'topic': 'A reading Episode is told where its text lies, never handed the text: a source, a stored '
          'representation and byte windows; it reads those bytes itself, and one shared extraction serves a '
          'passage, a table region and a document read window by window, each reader adjusting only its '
          'noun, one reading sentence and its input list',
 'use_when': 'several Episodes read pieces of a long source the system already holds (a paper, a table, a '
             "program's log) and fill the same forms from them; deciding what the parent passes down for a "
             'piece, how the piece is read, which stored copy of the source is read and what happens when it '
             'is missing, and what a reader of a new shape of text (a figure legend, a list, a log) keeps of '
             'its own and what it takes from one shared extraction',
 'files': ('messages/read_from_parent.py',
           'messages/internal_summary.py',
           'task.py',
           'credit.py',
           'yield_estimator.py'),
 'with': ('extraction_context',),
 'says': "Point. A reading Episode's commission carries no text. It carries the reference of the source, "
         'which stored representation of it to read (original, text, stdout or stderr), the byte window or '
         'windows to read, the relation the claim states and the annotation the reading is for; the source '
         'and its artifacts are passed in custody. representation_content(records, source_ref, '
         "representation) looks up, in the source's record, the artifact that holds that representation "
         '(ARTIFACT_FIELD: original is artifact_ref, text is text_ref, stdout and stderr the kept output '
         'streams) and returns its bytes through the custody reader; the internal summary slices the window '
         'out and decodes it. So the message stays small by reference, and the Episode reads exactly the '
         'bytes its parent chose. Three reading Episodes (one prose passage, one table region, a document '
         'read in order) are one reader: they call the same functions and differ in three small pieces of '
         'their own.\n'
         'Which copy is read, and why a missing one is refused. A source that does not hold the '
         'representation asked for raises (literature_source_representation_unavailable) rather than reading '
         "another one. The offsets are offsets in the bytes of that representation (the commission's own "
         'field descriptions say so), and the parent cut its parts from those same bytes: the page reads '
         'them with the same function in assess_content and splits them with page_candidates, whose byte '
         'offsets are taken from whole characters, so the reader decodes its slice as UTF-8 with no repair. '
         'Another representation would put the window over other bytes. The library holds the other design '
         'as well: readers/source_bytes.source_window_selection lets a request for text fall back to the '
         'original bytes and its source_window refuses a window that starts inside a character, naming the '
         'call to make instead. Use that one where the asker wants readable bytes and did not cut the '
         'offsets itself; use this one where the offsets were cut by the parent from one representation, so '
         'that reading any other is an error to raise.\n'
         'The offsets are those of the whole source. That is why leaf_record can keep every quote at its '
         "place in the source and why every reader's record has the experiment reference "
         'kind:source:start-end of its window: the records of different windows stay apart, and joining what '
         "one experiment reports across windows and tables is the page's grouping, not the reader's.\n"
         'What all three share: the naming of the methods the text reports (method_request, method_call), '
         'the instructions, the form, the quote check and the record (extraction_instructions, '
         'answer_schema, extraction_context, keep_leaf_record), what is held and counted (extraction_state, '
         'field_counts) and the credit (newly_stated_share). extraction_context is what the model is shown '
         "to fill one form: the kind, and the text under the reader's noun; the fields already stated and "
         'not yet stated are added only when a fill of the same text stated some, together with the '
         'continuation paragraph of the instructions. Each text is offered once, so in these readers both '
         'lists are always empty.\n'
         'The three adjustments, and when a designer wants each.\n'
         "1. The noun (TEXT): chunk, table or window. It fills every '{text}' of the naming and the "
         'extraction instructions and is the key under which the text is shown, so every rule the model '
         'reads speaks of the thing in front of it. It changes nothing else: the tool argument that carries '
         'the text is called chunk in all three.\n'
         '2. The reading sentence (READING), which only the table reader has, defined in its task.py and '
         "passed to its credit's fill_scoring_form. A table states a value by position, not in a sentence: "
         "the value belongs to its cell's row and column, its unit is the cell's or else its column "
         "heading's, and a quote that repeats down a column is lengthened along its row until it occurs "
         'once. The quote rule is the same for every reader; the sentence only says how to meet it where '
         'values sit in a grid. It goes into the fill, not into the naming of the methods. Add such a '
         'sentence only where the new shape of text states values in a way of its own; prose needs none. A '
         'table is offered only as a byte window of its text, since spreadsheet rows have no text rendering '
         'here.\n'
         '3. The input list, which is how a piece already read stops being offered. It works as a checklist: '
         'once a piece is extracted it is no longer an option, because reading the same text again for the '
         'same forms adds nothing. The passage and the table read one window: the list is [[offset, offset + '
         'limit]] until any extract outcome is held and empty after, and ITEMS = 1. The document reader is '
         'commissioned a list of windows in document order: after k extracts the list is windows[k:], the '
         "first of it is the window shown, the go's offset and limit are taken from it, extraction_state is "
         "asked with that window's start so that what it says of stated fields concerns that window alone, "
         'and the stop rule starts with as many items as windows. Only the document reader checks its '
         'commission on arrival: read_from_parent refuses an empty list, and any window that is empty, runs '
         'backwards or starts before the one before it ends (literature_reading_windows_invalid), since the '
         'windows are to be read in document order, each once; the passage and table readers check nothing '
         'of offset and limit beyond what their form describes. Every extract outcome uses up its window, '
         'whether it held records, named no method or had a form refused: the summaries count every extract '
         'outcome whatever its status, so a refused window gives no record and is not read again. A decision '
         'asked with an empty list raises, and the list-bound completion rule ends the Episode when no item '
         'is left.\n'
         'What a designer takes from this: to read a new shape of source, copy a reader and change the noun, '
         'a reading sentence if values sit differently, and the input list; the forms, the quote check and '
         'the records are not touched, so every record keeps one shape wherever it came from and the parent '
         "groups a table's record and a passage's record alike. The three folders also differ in ways that "
         'change nothing taught here: the passage reader writes its four representations out, while the '
         'table and document readers take them from ARTIFACT_FIELD, which keeps what a commission may name '
         "equal to what can be read; and whether a schema is first put into the provider's strict form "
         "before the shape repair, and how often the naming's shape is checked, differs from folder to "
         'folder.\n'
         'Fixed numbers: an offset of 0 or more and a length of 1 or more are the definition of a window; '
         'ITEMS = 1 and the number of commissioned windows are the length of the input list; the four '
         'representations are the stored copies a source record can hold. No decision of an Episode turns on '
         'them.',
 'seen_in': (('literature/literature_leaf_extraction.py',
              'representation_content and ARTIFACT_FIELD: the bytes of one stored representation, refused '
              "when absent; extraction_context: the text under the reader's noun, the stated fields only for "
              'a second fill'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/read_from_parent.py',
              'the commission of one passage: source, representation, offset, limit, relation, annotation; '
              'no text; the representations written out'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/internal_summary.py',
              "the window sliced from the held bytes and shown under 'chunk'; a list of one window, emptied "
              'by any extract outcome'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/credit.py',
              "TEXT = 'chunk' and fill_scoring_form with no reading sentence"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              'decide: an empty list raises; extract fills one form per method named'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/yield_estimator.py',
              'ITEMS = 1 and items_remaining: the list ends the Episode'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/task.py',
              "TEXT = 'table' and READING, the sentence on how a table states a value, passed to the fill "
              'only'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/credit.py',
              'fill_scoring_form takes the noun and the reading sentence as arguments'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/messages/internal_summary.py',
              "the same as the passage's, shown under 'table'"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/messages/read_from_parent.py',
              'the same commission; its representations taken from ARTIFACT_FIELD'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/messages/read_from_parent.py',
              'a list of windows in document order, refused when empty, backwards or overlapping'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/messages/internal_summary.py',
              'windows[k:] after k extracts, the first shown, extraction_state asked with its start'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/credit.py',
              "TEXT = 'window'; the credit over the records of all the windows"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/yield_estimator.py',
              'items = the number of commissioned windows'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/msg_to_child.py',
              "the parent's side: one candidate's offset and length, or the remaining prose as windows; no "
              'text'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'assess_content reads the same bytes with representation_content before cutting the parts it '
              'hands out'),
             ('literature/literature_page_content.py',
              'page_candidates and report_windows: byte offsets taken from whole characters, the windows a '
              'document reader is given'),
             ('readers/source_bytes.py',
              'the other design: source_window_selection lets text fall back to the original; source_window '
              'refuses a window inside a character and names the call to make'),
             ('literature/literature_leaf_list_stop.py',
              'ListBoundCompletionYieldController: the completion rule plus the empty input list')),
 'shows': 'from types import SimpleNamespace\n'
          'from function_library.literature import literature_leaf_extraction as leaf\n'
          'from '
          'function_library.episodes.gene_annotation.experimental_activity_evidence.literature.strategy.web_search.page.report.messages.internal_summary '
          'import internal_summary\n'
          '\n'
          'class Held:   # stands in for the custody reader: one source record and its stored artifacts\n'
          '    def __init__(self, records, artifacts):\n'
          '        self.records, self.artifacts = records, artifacts\n'
          '    def get(self, ref):\n'
          '        return self.records[ref]\n'
          '    def get_artifact(self, ref):\n'
          '        return self.artifacts[ref]\n'
          '\n'
          "held = Held({'paper': {'artifact_ref': 'pdf', 'text_ref': 'txt'}},\n"
          "            {'pdf': b'%PDF', 'txt': 'Intro. SPR gave a KD of 20 nM. End.'.encode()})\n"
          "print(leaf.representation_content(held, 'paper', 'text')[7:30].decode('utf-8'))   # the window "
          '[7, 30) of the text\n'
          'try:\n'
          "    leaf.representation_content(held, 'paper', 'stdout')\n"
          'except LookupError as refusal:\n'
          '    print(refusal)                                   # never read from another representation\n'
          '\n'
          "print(sorted(leaf.extraction_context('spr', 'a KD of 20 nM', [], [], text='table')))   # the text "
          'under the noun\n'
          '\n'
          '# The document reader: a refused go uses its window up like any other.\n'
          "parent = {'source_ref': 'paper', 'representation': 'text', 'windows': [[0, 6], [7, 30]],\n"
          "          'claim_predicate': 'binds', 'proposed_annotation_ref': 'annotation'}\n"
          "refused = {'kind': 'tool', 'tool': 'extract', 'outcome': {'status': 'invalid', "
          "'experiment_types': [], 'record_refs': []}}\n"
          'first = internal_summary(SimpleNamespace(parent_input=parent, records=held, outcomes=(), '
          'units_consumed=0))\n'
          'after = internal_summary(SimpleNamespace(parent_input=parent, records=held, outcomes=(refused,), '
          'units_consumed=1))\n'
          "print(first['window'], first['input_list'])\n"
          "print(after['window'], after['offset'], after['input_list'])\n",
 'runs': 'python',
 'leads_to': (('literature/lessons/literature_leaf_extraction/method_request/the_reader_first_names_the_methods_its_text_reports_and_code_then_fills_one_form_for_each.py',
               'the first call of every go of these readers'),
              ('literature/lessons/literature_leaf_extraction/leaf_record/the_record_of_one_experiment_keeps_what_was_reported_and_judges_nothing.py',
               'why the offsets of the whole source matter: each quote is kept at its place'),
              ('literature/lessons/literature_leaf_extraction/newly_stated_share/a_reading_episode_earns_by_the_fields_of_its_forms_it_newly_states.py',
               'what each reader earns, over one window or over all of them'),
              ('literature/lessons/literature_leaf_list_stop/ListBoundCompletionYieldController/a_completion_stop_with_one_more_condition_the_list_the_episode_keeps_is_empty.py',
               'how the input list is wired to the stop rule'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/a_child_is_told_a_byte_range_and_hands_back_counts_and_references.py',
               "the parent's side of this exchange: what it sends down and reads back"),
              ('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               'the other design, where a request for text falls back to the original'),
              ('literature/lessons/search_result_assessment/ranked_hits/the_candidates_are_made_by_code_each_once_under_the_id_the_next_step_takes.py',
               'how the windows a reader is given are cut'))}
