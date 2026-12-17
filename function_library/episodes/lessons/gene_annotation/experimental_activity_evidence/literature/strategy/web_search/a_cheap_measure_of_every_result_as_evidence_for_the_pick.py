LESSON = {'topic': 'A cheap measuring model scores every result once, up front, as evidence for the pick: it never '
          'makes the pick and never counts as credit',
 'use_when': 'a deciding model must choose which of many results to examine next, a cheap classifier can '
             "read each result's short description once, and the choice should weigh that reading together "
             'with what earlier examinations actually brought back',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'Before the model picks anything, code has Jev, a cheap classifying model, score every hit once '
         "against the Search Goal. That goal is this Episode's goal record, which carries the objective its "
         'parent wrote, together with the subject of the claim. A hit holds no text but its description '
         '(journal, year and the abstract the provider returned), so the description is what is measured. '
         'The one question asks whether the text could fill at least one result the goal asks for, for an '
         "identifiable subject, and so judges a possible contribution, not topical likeness. A hit's "
         'probability is the most over the windows its text is cut into so that each request fits. The '
         'assessment is made once, held as an artifact and never redone. Each later choice sees it only for '
         'the hits not yet picked, in provider order, beside the measured outcome of every earlier page. The '
         'model is told that these are measurements for its planning, not a rule that the highest must be '
         "taken. It weighs them against what the pages actually returned. Jev's number enters no credit and "
         'no score: it is there to help choose which paper to examine next, and nothing else. A missing key '
         'or a failed call raises. The circumstance is a list where each result costs a whole child run to '
         'examine: one reading of each short description, made once up front, helps choose which to examine '
         'next, and what the examined results actually brought back is shown beside it. One level down, the '
         "page uses the same measuring model the same way, scoring the paper's table regions and prose "
         'chunks once against two needs built from the claim to help choose which part a leaf reads next.',
 'shows': 'import json\n'
          'from function_library.literature.search_result_assessment import hit_candidate, ranked_hits, '
          'search_planner_context\n'
          '\n'
          'def response(*entries):\n'
          '    return json.dumps({"resultList": {"result": list(entries)}}).encode()\n'
          '\n'
          'hits = ranked_hits([response({"pmcid": "PMC1", "pmid": "11", "title": "Binding of X to Y", '
          '"abstractText": "SPR shows ..."},\n'
          '                             {"pmid": "12", "title": "No full text to open"},\n'
          '                             {"pmcid": "PMC1", "pmid": "11", "title": "Binding of X to Y"},\n'
          '                             {"pmcid": "PMC2", "doi": "10.1/b", "title": "Localization of X"},\n'
          '                             {"pmcid": "PMC3", "title": "Structure of X"})])\n'
          '# A hit is one publication that can be opened (it has a PMCID), each once, ranked by its place in '
          'the list.\n'
          'assert [(hit["pmcid"], hit["provider_rank"]) for hit in hits] == [("PMC1", 1), ("PMC2", 2), '
          '("PMC3", 3)]\n'
          'candidates = [hit_candidate(hit) for hit in hits]\n'
          '# What the measuring model returned, held once (made up here).\n'
          'assessment = {"version": "model_planned_from_jev_evidence", "assessments": [\n'
          '    dict(item, relevance_probability=p, window_probabilities=[p], text_source="description", '
          'text_tokens=40)\n'
          '    for item, p in zip(candidates, (0.9, 0.2, 0.6))]}\n'
          '# After PMC1 was picked and its page earned nothing, the model sees the rest beside that '
          'outcome.\n'
          'view = search_planner_context(assessment, ["PMC2", "PMC3"], [{"result_id": "PMC1", '
          '"provider_rank": 1, "credit": 0.0}])\n'
          'assert [c["option_id"] for c in view["unprocessed_page_candidates"]] == ["PMC2", "PMC3"]\n'
          'assert view["unprocessed_page_candidates"][1]["jev_assessment"]["relevance_probability"] == 0.6\n'
          'assert view["result_buffer"]["processed_results"] == 1 and "not a rule" in view["meaning"]\n',
 'runs': 'python',
 'leads_to': (('literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py',
               'The measuring step as the function the Episode binds: how the yes/no question is worded so '
               'that it measures a possible contribution and not the topic, how a long text is cut into '
               'windows that fit, and what the view refuses.'),
              ('literature/lessons/search_result_assessment/ranked_hits/the_candidates_are_made_by_code_each_once_under_the_id_the_next_step_takes.py',
               'How the hits that are measured are made: read from the hit lists into fixed fields, one '
               'publication once under the PMCID the fetch takes, and the description that the measuring '
               'model reads.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/every_part_measured_once_and_chosen_with_those_probabilities.py',
               'The same measure one level down, over the parts of one paper against two needs built from '
               "the claim, and the views of the best parts for each need that the page's decider chooses "
               'from.'),
              ('model_exchange/lessons/jev_client/JevDecisionClient/a_measuring_model_for_relevance_as_planning_evidence.py',
               'How the measuring model is called: named yes/no questions over one shared state, a '
               'probability back for each, and nothing routed, picked or credited by it.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'Why the measuring, many model calls in an order fixed by code, is a tool run as one step '
               'before any pick, while the reading of a picked paper, which is iterated, is a child Episode '
               'of its own.'))}
