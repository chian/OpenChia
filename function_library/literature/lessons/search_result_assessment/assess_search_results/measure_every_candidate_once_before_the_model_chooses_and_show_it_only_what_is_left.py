LESSON = {'topic': 'Measure every candidate once with a cheap classifier before the deciding model chooses, keep the '
          'measurement as a record, and show the chooser only the measurements of what is left beside what '
          'its earlier picks brought back: built for the results of a search list against one goal, and '
          'adjusted for the parts of one long source against several needs',
 'use_when': 'a deciding model must choose, one go at a time, which of many candidates (results of a search, '
             'pages, parts or chunks of a long document, items of any list) to open or have read next, each '
             'opening is costly, and a cheap relevance probability of every candidate, made once up front, '
             'should be in front of it as evidence for the choice and never as the choice; writing the '
             'yes/no question such a classifier is asked so that it measures possible contribution and not '
             "topic; fitting texts of any length into the measuring model's request limits without cutting "
             'anything off',
 'files': ('task.py', 'messages/internal_summary.py'),
 'with': ('search_planner_context',),
 'says': 'The point. Before the model that chooses is asked anything, code has a cheap measuring model (a '
         'classifier that gives the probability that a yes/no question is answered yes) read every candidate '
         'once against what is wanted, and the Episode keeps what comes back as one record that is never '
         'redone. Every candidate is measured, whether or not it is ever picked. At each go the chooser is '
         'shown the measurements of the candidates not yet used, beside what the earlier picks actually '
         'brought back. The measurement is evidence for the choice and nothing else: it picks nothing, '
         'admits no evidence, earns no credit and does not decide whether the work goes on. Relevance of '
         'this kind is a classification call, so a classifier makes it and not the deciding model. The same '
         'design is built twice: assess_search_results and search_planner_context for the results of a '
         'search list, each of which costs a whole child run to open; assess_page_content and '
         'planner_context (with information_needs, in literature_page_content.py) for the parts of one long '
         'source, each read by one child.\n'
         'What both do. (1) The measurement is automatic and comes first: in both Episodes decide() returns '
         'the measuring unit as a tool call, with no model call, while no assessment is held (web_search: '
         'assessment_pending; page: content_assessment_ref is None). The unit calls the pure library '
         'function, which writes nothing, and keeps the record as an artifact; the summary reads the '
         'artifact back every go. (2) A text too long for one request is cut losslessly into windows at '
         "character boundaries (window_text), never truncated. A candidate's probability is the highest over "
         'its windows and the probability of every window is kept beside it, so a candidate scores as high '
         'as its best piece. (3) The question asks whether the text could contribute to what is wanted, '
         "never whether it is about the topic. The search's one question: could the text fill at least one "
         'result the goal asks for, for an identifiable subject of the goal, judging possible contribution '
         'and not general topical similarity; true when the text holds a reported value, an evidence-based '
         'basis for a permitted estimate, or the identity or context needed to connect such a value to a '
         'requested subject; false when it cannot contribute any requested result even if it mentions the '
         "broad topic. The page's question for each window and need: could this window contribute source "
         "evidence for this need when read with the page's context; the window need not hold a complete "
         "output row or repeat the subject's identity that appears elsewhere on the page, so a part holding "
         'only a piece of what is needed can score high. For another task keep that shape: name the result '
         'and the subject, say in the true criterion what can contribute, say in the false criterion what is '
         'not enough (the topic alone). (4) Only candidates not yet used are shown. A candidate used drops '
         'out of the view with nothing measured again, so the next best rises into view. (5) What earlier '
         'picks brought is shown with the measurements. In the search it is inside the view '
         '(previous_page_children: for each page the result it was handed, its rank, how it ended, its '
         'units, its credit and the counts of its findings, scores and lead sources, built in the summary by '
         "prior_page_outcomes). In the page it is beside the view in the decision's context (child_returns: "
         "each child's slot, credit, counts, which candidate or windows it was handed and the experiment "
         "types of its records). (6) The chooser is told what the numbers are. The search's view carries "
         'PLANNING_MEANING: these are measurements for planning, not a rule that the largest probability '
         'must be selected; use them with the title, description, rank and the realised results of earlier '
         "pages; the numerical controller alone decides whether the search continues. The page's brief "
         '(BRIEF in page/task.py) says the probabilities are what the model chooses with and do not admit '
         'evidence, assign credit or decide whether the page continues. Neither offers a choice to end, and '
         'neither refuses a candidate with a low probability.\n'
         'What was adjusted for the page, and when a designer wants it. (a) Several needs instead of one '
         "question. The search measures each result against one goal record (the Episode's goal record with "
         'its grain, what was requested and the subject of the claim, built by search_goal), and each '
         'request carries {search_goal, candidate, candidate_text_window, window_index, window_count}, the '
         "candidate being the result id, rank, title and description with empty fields left out. A result's "
         'text is its held text, else its description, else the empty text (which one is kept as '
         'text_source); the hits carry only a description, so the description is measured. The page measures '
         'every window against every need of a list built by information_needs from the commission: for each '
         'commissioned experiment a result need (a reported value with its unit, how it was estimated, the '
         'conditions or the method, naming the methods of that assay class) and an identity need (whatever '
         "identifies the claim's molecules: names, constructs, variants, tags, organisms); with no "
         'experiments commissioned the claim itself is the one table, and the page calls it so, giving the '
         'two needs result:claim and identity:claim. With every window the page sends its goal and a page '
         'context (source, representation, size in bytes, how many chunks and tables, and the first 2,000 '
         'characters of the text), which is what a window is read with. A designer wants needs when a '
         'candidate can help with one thing needed and not with another and the chooser should see which '
         'part helps which; one question is enough when each candidate is a whole item to open for one '
         'purpose. (b) Packing. The search asks one question per request and makes one request per window of '
         'each result; bounding that request by the evaluation limit bounds the shared state plus its one '
         'question. The whole request (goal, candidate, window and question) must stay within 22,000 '
         'estimated tokens (the 32,000 evaluation limit less 10,000 of headroom), and the text is first cut '
         "into windows of at most 22,000 UTF-8 bytes; when the largest window's request is over, that window "
         'size is narrowed by the overflow divided by 1.25 (a request is estimated as its bytes times 1.25, '
         'so dividing brings the overflow back to bytes of text) and the text cut again. The page puts many '
         'windows and every need into one request, because the measuring model shares one state across the '
         'questions of a request: a request must fit both the whole-request limit (64,000 less 10,000) and '
         'the limit for the state with its longest question (32,000 less 10,000). A part that does not fit '
         'alone with all its questions is cut into halves, and halves again, until every piece fits; the '
         'windows are then packed into requests in document order, a request closed when the next window '
         "would not fit, and the record lists each request's windows, model, tokens and attempts. A designer "
         'packs when there are many questions over one shared state (parts times needs); one question per '
         'request suits short items asked one thing. (c) The view. The search shows every unused result '
         'whole, in provider-rank order, each with its option id (the result id the pick names), rank, '
         'title, description and measurement (probability, window probabilities, which text was measured, '
         'its token count), with counts of the whole list (buffered, assessed, processed, unprocessed); an '
         'unused id the record does not hold raises ValueError naming it, since a result never measured '
         'cannot be shown, and a repeated id is shown once. The page shows three views over the unused '
         'parts: for each table region its three best needs; for each table of needs the one prose chunk '
         "whose weakest need across that table's needs is highest (joint_min_probability), so a chunk strong "
         'on one need and silent on another ranks below one fair on both; and for each need its three best '
         'prose chunks, ties to the earlier. A need a part was not measured on counts 0.0, and an id the '
         'record does not hold is passed over. The whole list of unused parts with their byte ranges, and '
         'every child valid now, are shown separately (content_candidates, child_options), so a part outside '
         "a view's best three stays a choice. A designer wants such views when candidates times needs are "
         'many and the chooser looks for the best part for each need; the whole list when each candidate has '
         'one probability.\n'
         "Fixed numbers. 64,000 and 32,000 are the measuring model's own limits, 10,000 the room left under "
         "them, and 1.25 the ratio by which a request's tokens are estimated from its bytes; they are used "
         "inside the packing and no choice of an Episode turns on them. The three and the one of the page's "
         'views are what a view holds, not what may be chosen: every unused part remains offered. The search '
         'shows every unused result, with no limit.\n'
         'What it raises. The search refuses no results, repeated result ids, or a rank that is not a '
         'positive integer or is repeated, before anything is asked, and a result whose request does not fit '
         'even with its text narrowed to nothing (the goal and the candidate alone are too large); the page '
         'refuses no needs or no candidates, and a part with no room even for its questions. A failed call '
         'of the measuring model propagates and fails the unit.',
 'shows': 'import asyncio\n'
          'from types import SimpleNamespace\n'
          'from function_library.literature.literature_page_content import assess_page_content, '
          'information_needs, page_candidates, planner_context\n'
          'from function_library.literature.search_result_assessment import assess_search_results, '
          'search_planner_context\n'
          '\n'
          'class StandInMeasurer:\n'
          '    # Stands in for the measuring model, with no network: a yes where the text reports a KD. It '
          "notes each request's questions.\n"
          '    def __init__(self):\n'
          '        self.requests = []\n'
          '    def nouls_request_token_count(self, *, state, questions, largest_evaluation=False):\n'
          '        return len(str(state)) // 4\n'
          '    async def nouls(self, *, state, questions):\n'
          '        self.requests.append(sorted(questions))\n'
          "        windows = state.get('candidate_windows') or [{'text': state.get('candidate_text_window', "
          "'')}]\n"
          '        def yes(name):\n'
          "            text = windows[int(name[1:5])]['text'] if name.startswith('w0') else "
          "windows[0]['text']\n"
          "            return 0.9 if 'KD' in text else 0.1\n"
          '        return SimpleNamespace(probabilities={name: yes(name) for name in questions},\n'
          "                               response=SimpleNamespace(model='stand-in', input_tokens=1, "
          'output_tokens=1, attempts=1))\n'
          '\n'
          '# Results of a list against one goal: one question, one request for each window of each result.\n'
          "results = [{'result_id': 'PMC2', 'provider_rank': 2, 'title': 'B', 'description': 'Localization "
          "of X', 'text': ''},\n"
          "           {'result_id': 'PMC1', 'provider_rank': 1, 'title': 'A', 'description': 'X binds Y with "
          "a KD of 20 nM', 'text': ''}]\n"
          'jev = StandInMeasurer()\n'
          "record = asyncio.run(assess_search_results(jev, goal={'objective': 'binding of X to Y'}, "
          'results=results))\n'
          "assert jev.requests == [['search_result_relevance'], ['search_result_relevance']]\n"
          "assert [(item['result_id'], item['relevance_probability']) for item in record['assessments']] == "
          "[('PMC1', 0.9), ('PMC2', 0.1)]\n"
          '# PMC1 was picked and its child brought nothing: the chooser sees what is left beside that '
          'outcome.\n'
          "view = search_planner_context(record, ['PMC2'], [{'result_id': 'PMC1', 'credit': 0.0}])\n"
          "assert [c['option_id'] for c in view['unprocessed_page_candidates']] == ['PMC2']\n"
          "assert view['previous_page_children'] == [{'result_id': 'PMC1', 'credit': 0.0}] and 'not a rule' "
          "in view['meaning']\n"
          '\n'
          '# Parts of one source against several needs: every part against every need, packed into as few '
          'requests as fit.\n'
          "content = ('X binds Y in cells. ' * 30 + '\\n| protein | KD (nM) |\\n|---|---|\\n| X | 20 |\\n| Z "
          "| 35 |\\n' + 'Methods. ' * 30).encode()\n"
          "needs = information_needs([], {'subject_id': 'X', 'predicate': 'binds', 'partner_id': 'Y'})\n"
          'parts = page_candidates(content)\n'
          'jev = StandInMeasurer()\n'
          "held = asyncio.run(assess_page_content(jev, goal={'objective': 'evidence for the claim'}, "
          'page_context={}, needs=needs,\n'
          '                                       candidates=parts, content=content))\n'
          'assert len(jev.requests) == 1 and len(jev.requests[0]) == len(parts) * len(needs)\n'
          "shown = planner_context(held, [part['candidate_id'] for part in parts])\n"
          "assert shown['source_table_assessments'][0]['top_information_needs'][0]['probability'] == 0.9\n"
          "after = planner_context(held, [part['candidate_id'] for part in parts if part['candidate_type'] "
          "!= 'source_table'])\n"
          "assert after['source_table_assessments'] == []          # the table was read: gone from every "
          'view, nothing measured again\n',
 'runs': 'python',
 'seen_in': (('literature/search_result_assessment.py',
              'the plain variant: assess_search_results and _assess_one (one question per request, the text '
              'budget narrowed by the overflow, the highest window), QUESTION, INSTRUCTIONS and CRITERIA '
              '(the question of possible contribution, returned in the record), search_planner_context and '
              'PLANNING_MEANING (every unused result in rank order beside the earlier outcomes; an '
              'unmeasured id raises)'),
             ('literature/literature_page_content.py',
              'the adjusted variant: information_needs (a result need and an identity need for each table, '
              'the claim the one table when none is commissioned), _questions (one question per window and '
              'need), assess_page_content (a part halved until it fits, windows packed into shared requests, '
              'the highest window per need), planner_context (three views over the unused parts, a chunk '
              'ranked by its weakest need)'),
             ('model_exchange/jev_client.py',
              'the limits both pack to (JEV_REQUEST_TOKEN_BUDGET, JEV_EVALUATION_TOKEN_BUDGET, '
              'JEV_TOKEN_HEADROOM, JEV_TOKEN_ESTIMATE_MULTIPLIER), nouls_request_token_count with '
              'largest_evaluation, token_bound and window_text'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              'decide: the measuring unit is called by code while assessment_pending, before any model pick; '
              'the assess_search_results unit keeps the record as an artifact; FETCH_DESCRIPTION and '
              'CHILD_GUIDANCE tell the model what the probabilities are'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'search_goal (what every result is measured against), the candidates and the input list of '
              'hits not yet picked, prior_page_outcomes, and the held record read back into '
              'search_planner_context'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'decide: assess_content runs first while no assessment is held; BRIEF says what the '
              'probabilities are; the context holds the views beside child_returns, content_candidates and '
              'child_options'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              'information_needs([], claim), jev_goal and jev_page_context (with the first 2,000 '
              'characters), consumed_candidates, and planner_context over the unconsumed parts only')),
 'leads_to': (('literature/lessons/search_result_assessment/ranked_hits/the_candidates_are_made_by_code_each_once_under_the_id_the_next_step_takes.py',
               'how the candidates that are measured here are made: the parts cut from a source and the hits '
               'read from the lists'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/a_cheap_measure_of_every_result_as_evidence_for_the_pick.py',
               "the search Episode that binds the first build: what a hit's description is measured against "
               'and how its chooser is told to weigh the probabilities with what earlier pages brought back'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/every_part_measured_once_and_chosen_with_those_probabilities.py',
               'the page Episode that binds the second build: the two needs made from the claim and what its '
               'chooser is told the probabilities are for'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/one_pick_a_go_and_everything_else_by_code.py',
               'what the model picks and what code does around the pick'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/what_the_model_is_shown_each_go.py',
               "everything else the page's chooser is shown beside these views"),
              ('model_exchange/lessons/jev_client/JevDecisionClient/a_measuring_model_for_relevance_as_planning_evidence.py',
               'what the measuring model is and is not for'),
              ('model_exchange/lessons/jev_client/window_text/cutting_a_text_into_windows_that_fit.py',
               'how a text is cut into windows without losing any of it'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'why measuring every candidate, many model calls over every window, is a tool run as one step '
               'of a go and not an Episode of its own: nothing in it is iterated'))}
