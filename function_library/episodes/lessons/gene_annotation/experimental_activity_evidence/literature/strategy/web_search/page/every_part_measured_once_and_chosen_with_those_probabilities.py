LESSON = {'topic': 'A cheap measuring model scores every part once, before the first choice, and the decider chooses '
          'with those probabilities',
 'use_when': 'many parts of an input could be read, a fast scoring model can say for each part how likely it '
             'is to help with each thing needed, and a slower deciding model should choose what to read next '
             'from those scores instead of from the text',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': "Before the page's model is asked anything, code builds the needs from the claim alone: a reported "
         'result that bears on the claim (a measured value with its unit, how it was estimated, the '
         "conditions, or the method), and what identifies the claim's molecules (names, constructs, "
         'variants, tags, organisms). A measuring model (Jev) then gives every part, once, a probability '
         'that it could contribute to each need; a part too large for one request is measured in windows, '
         'never cut, and keeps its highest window. The assessment is held as a record and never redone, so '
         'every part is measured whether or not it is ever read. Each go the decider is shown, over the '
         'parts not yet read only: the top needs of each table region, the best single chunk for the claim '
         '(the chunk whose lower probability across the two needs is highest) and the top chunks for each '
         'need, each with its probability; as parts are read they drop out, so the next best rises into '
         'view. The decider is told that these probabilities are what it chooses with and nothing more: they '
         'admit no evidence, assign no credit and do not decide whether the page goes on. Measuring is a '
         "step of code, a tool, not a choice; the choice it informs is the model's.",
 'shows': 'from function_library.literature.literature_page_content import information_needs, '
          'planner_context\n'
          '\n'
          "needs = information_needs([], {'subject_id': 'PopZ', 'predicate': 'binds', 'partner_id': "
          "'ParB'})\n"
          "print([need['need_id'] for need in needs])   # one result need and one identity need, from the "
          'claim alone\n'
          '\n'
          'def chunk(i, result, identity):\n'
          "    return {'candidate_id': f'prose_chunk:{i:04d}', 'candidate_type': 'prose_chunk', 'index': i,\n"
          "            'start_offset': 2000 * i, 'end_offset': 2000 * i + 2000,\n"
          "            'probabilities': {'result:claim': result, 'identity:claim': identity}}\n"
          '\n'
          "assessment = {'version': 'made_up', 'information_needs': needs,\n"
          "              'candidates': [chunk(0, 0.9, 0.2), chunk(1, 0.6, 0.7), chunk(2, 0.1, 0.95), "
          'chunk(3, 0.3, 0.3)]}\n'
          "shown = planner_context(assessment, ['prose_chunk:0000', 'prose_chunk:0001', 'prose_chunk:0002', "
          "'prose_chunk:0003'])\n"
          "print(shown['best_single_chunk_coverage_by_table'][0]['candidate_id'])   # chunk 1: good for both "
          'needs\n'
          "print([[c['candidate_id'] for c in need['chunks']] for need in shown['top_chunks_by_need']])\n"
          "after = planner_context(assessment, ['prose_chunk:0000', 'prose_chunk:0002', "
          "'prose_chunk:0003'])\n"
          "print(after['best_single_chunk_coverage_by_table'][0]['candidate_id'])   # chunk 1 read: the next "
          'best is shown\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'the library functions behind this step: the question each window is asked for each need, how '
               "windows and needs are packed into requests within the measuring model's limits, and how the "
               'three views over the unread parts are built'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/a_cheap_measure_of_every_result_as_evidence_for_the_pick.py',
               'the same design one level up, where each candidate is a whole search result read once '
               'against one goal instead of a part read against several needs'),
              ('model_exchange/lessons/jev_client/JevDecisionClient/a_measuring_model_for_relevance_as_planning_evidence.py',
               'what the measuring model is: one request of named yes/no questions over a shared state, a '
               'probability for each, and never a route, a pick or a credit'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/what_the_model_is_shown_each_go.py',
               'everything else the decider is shown beside these probabilities each go: what each child '
               'brought, the sheet, the parts used up and its own yield'))}
