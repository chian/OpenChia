LESSON = {'topic': 'A parent over one document that reads nothing itself and, each go, picks which one part a reading '
          'child gets next',
 'use_when': 'a long document or input must be mined for facts that bear on one question; it is split into '
             'parts, a deciding model chooses the order in which children read them without reading the text '
             'itself, and each part is read once',
 'files': ('task.py', 'goal.py', 'messages/internal_summary.py'),
 'says': "Each go the page makes one of three moves, and only one of them is its model's. While the paper is "
         "not yet measured, the go is code: the paper's bytes are split into table regions and prose chunks, "
         'and a measuring model scores every part once. While records a child returned are not yet graded, '
         'the go is code again: the sheet update. Otherwise its model picks one child, from a schema built '
         'each go from what is valid now: chunk (one prose chunk not yet read), table (one table region not '
         'yet read) or report (all the remaining prose, read in document order, window after window). The '
         'candidate ids in the schema are only the unread ones, so a part already handed out cannot be '
         'named; the list of unread parts is what keeps a part from being read twice, not a rule in the '
         'decider. The page reads no text, extracts nothing, commits no reasoning, has no other task and is '
         'offered no tool. It names no kind of experiment: each child names the methods its passage reports, '
         'from the relation the claim states. The reason is that whether the paper reports an experiment at '
         'all is exactly what the page and its children are there to find out, so nothing above them starts '
         'out knowing it. No child is compulsory and no order is prescribed. An answer that does not fit the '
         'schema is asked again of the same model, shown what is wrong; what the commission names is not '
         'checked here, and a wrong one fails where the child is built. A chunk or table child uses up its '
         'part when it is sent; a report child uses up the prose chunks that lie inside the windows it '
         'returned a record for.',
 'shows': 'from function_library.literature.literature_page_content import page_candidates, report_windows\n'
          '\n'
          "text = ('PopZ was purified. ' * 150 + '\\n| protein | KD (nM) |\\n|---|---|\\n| PopZ | 20 |\\n| "
          "ParB | 35 |\\n'\n"
          "        + 'Binding was measured by SPR. ' * 100)\n"
          'parts = page_candidates(text.encode())\n'
          'for part in parts:\n'
          "    print(part['candidate_id'][:20], part['start'], part['end'])   # prose chunks overlap; the "
          'table is its own part\n'
          "unread = {part['candidate_id'] for part in parts}\n"
          'print(report_windows(parts, unread))   # what a report child would read: the remaining prose, '
          'joined where it touches\n'
          "chunks = [part['candidate_id'] for part in parts if part['candidate_type'] == 'prose_chunk']\n"
          'print(report_windows(parts, unread - {chunks[1]}))   # a chunk already read leaves a gap\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/every_part_measured_once_and_chosen_with_those_probabilities.py',
               'the first go of code in full: the needs built from the claim, every part measured once, and '
               'how those probabilities are put before the decider'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/graded_by_code_on_the_go_after_records_return.py',
               'the second go of code in full: the sheet update that runs whenever returned records wait, '
               'before the model is asked'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/a_child_is_told_a_byte_range_and_hands_back_counts_and_references.py',
               "what code builds from the model's pick and sends the reading child, and what the page takes "
               'back from its return'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/one_window_a_go_in_document_order.py',
               'the report child in full, and when reading all the remaining prose in order is the right '
               'pick over a single chunk'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the general rule behind a schema built each go of only the parts still unread: the offer is '
               'the only lever on a choice, and nothing refuses a choice once made'),
              ('literature/lessons/search_result_assessment/ranked_hits/the_candidates_are_made_by_code_each_once_under_the_id_the_next_step_takes.py',
               'how the paper is cut into table regions and prose chunks under the ids the measure, the view '
               "and the pick share, how the report child's windows are joined, and when a part counts as "
               'used'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/from_a_paper_to_a_score_one_sheet_filled_where_the_evidence_is_whole.py',
               'the chain this page is one level of: what each level above it picks and hands down, and why '
               'the page is the level where grading happens'))}
