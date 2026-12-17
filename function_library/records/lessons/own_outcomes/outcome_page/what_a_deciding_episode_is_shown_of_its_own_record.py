LESSON = {'topic': 'What a deciding Episode is shown of its own record each go: what its earlier goes brought (the '
          "latest apart, its children's returns apart), what its stop's controller holds, and the real time "
          'passed, each read by code from the record as it stands, nothing estimated, and a figure that does '
          'not exist yet shown as absent',
 'use_when': 'building the summary an Episode shows the model that chooses its next step (or writes a '
             "child's commission), so that the choice is made in the light of what the earlier goes brought, "
             'the credit earned so far, what more is forecast and how long the work has run; deciding '
             'whether earlier outcomes are shown as one row per go or as a page, and whether the decider is '
             "shown its stop's numbers and the time spent",
 'files': ('messages/internal_summary.py', 'task.py', 'messages/msg_to_child.py'),
 'says': "What a deciding Episode is shown of its own record is rebuilt by code every go from the loop's "
         "view of it (its outcomes, its records, its controller's state, its recorded progress time) and "
         "handed over as it stands: what each earlier go brought, the latest outcome apart, each child's "
         "return apart in a few fields, what the stop's controller holds with its credits unchanged, and the "
         'real time passed as it was recorded. Nothing in it is estimated or reworded by a model, no text in '
         'it is cut, and a figure that does not exist yet is shown as absent (None, or a status that says '
         'so), never as a zero. Each summary is a pure function of the view and keeps nothing of its own, so '
         'what is shown is made fresh from the whole record each time and the record itself loses nothing by '
         'it.\n'
         '\n'
         'Why read it from the record. The model then sees the same numbers its stop works from: the time is '
         'the progress-time receipt of the last completed go, of the version every yield estimator reads '
         '(PROGRESS_TIME_VERSION), and no clock is read for it, because a reading taken while the decision '
         "is being built would not be a recorded point; the yield table is the controller's own state, "
         'credits unchanged. What is shown informs the choice and decides nothing: the model does not set '
         'these numbers, nothing in them refuses a choice, and the Episode is ended by its own stop rule. '
         'The feature-calling instructions say exactly that of its yields; the organism-identification '
         'instructions say that the model does not set them and does not end the Episode; the instructions '
         'of the experimental-activity head and of the sequence-homology head say that reading the earlier '
         'outcomes creates no new action and does not execute or credit the earlier work again.\n'
         '\n'
         '1. What the earlier goes brought: the one variation. Every Episode shows it, in one of two forms.\n'
         '- One row per go, made smaller by meaning. Organism identification and feature calling show every '
         "unit's row with its list of record references replaced by record_count, and the last row again as "
         'last_local_outcome. The sequence-homology head shows every unit with each list of record '
         'references as its count (counted), a failed or invalid outcome with its feedback, and its '
         "children's reports apart in child_reports, where a database search's functions are shown as their "
         'number (reported). The children that run slow jobs (the remote searches, alignment and comparison, '
         'and the all-versus-all clustering) show one row per completed unit as unit_rows (the action, its '
         'status and failure code, and the few facts of what it carried) and the state those rows give. '
         'Nothing tried drops out of view, so a thing tried and failed stays the basis of the next choice.\n'
         '- A page with its total and where the next page starts. The experimental-activity head and the '
         'three literature Episodes above the page reader (literature, strategy, web search) page their tool '
         'outcomes with outcome_page(outcomes, offset=, limit=, tools=, tool_of=): one slice in position '
         "order, with 'total' (how many there are, after the filter) and 'next_offset' (None on the last "
         'page), so the model sees both the rows and whether more exist; whole outcomes are kept or left '
         'out, never cut text. With tools= only the outcomes whose tool_of(outcome) is in it are paged: the '
         'literature Episode pages its one reading tool, the strategy its one writing tool, web search its '
         "search units; the head first splits its outcomes by kind and pages the tool outcomes. A child's "
         'outcome has no tool name, so a tool filter leaves it out with no rule saying so. Beside the page, '
         "last_local_outcome carries the newest outcome, whether a tool's outcome or a child's report, and "
         "child_returns carries every child's return (its slot, the objective it was given where it had one, "
         "its credit, scores and features), built from the children's reports and never from their records. "
         'Every caller asks for the first page (offset 0, OUTCOME_PAGE_SIZE = 8, set in each of the four '
         'summaries) and none reads a later one, so once there are more than eight tool outcomes, those '
         'after the eighth are not on the page; the newest outcome of all comes back as last_local_outcome, '
         'and the total and next_offset say that the others exist. In these Episodes what was tried also '
         'reaches the decider through other fields code builds from the whole record: every child return, '
         'the records held, in the strategy and web search the inputs already consumed, and in web search '
         'the fetches of hits. A page size loses nothing only where something reads on from next_offset; '
         'here nothing does, so this form takes the first eight, the cut to the first few that a message is '
         'never made smaller by: a designer takes the row form, or pages with a reader that reads on.\n'
         "The same outcomes reach the model that writes a child's commission, so what the parent asks of the "
         "next child is written seeing what was tried: the head's commission_context carries own_outcomes, "
         "last_local_outcome and child_returns; the literature Episode's objective carries the page, "
         "last_local_outcome and child_returns; the strategy's carries the page and child_returns.\n"
         '\n'
         "2. What the stop's controller holds: yield_table(controller_state, forecast_unit=). The initial "
         'and current credit, every marginal credit in unit order and their count, whether the controller '
         'asks to stop, and its parameters; forecast_unit names what the credits count (taxon_credit, '
         "feature_credit, differential_credit, credit, or each slow-job child's own credit) and is required. "
         'A state of a plain controller (the accumulation, bounded-quality and completion controllers give '
         "one) is shown as 'episode_yield_table' with the forecast of the next gain as a band with its "
         'status code, the continuation cost and the decision basis, which names the stop rule the numbers '
         "come from. A state of the forecast controller is shown as 'episode_forecast_table' with its cost "
         'settings and the setting that forgets old ledger rows and no gain of its own, because the forecast '
         'of each offered step is added to the decision by the loop as action_forecasts. Before a controller '
         'exists the state is None and every summary that binds it gives None. The Episodes that choose '
         "among tools and children put it in the decision as 'action_yields'; the slow-job children keep it "
         "as 'yield_table', show its current_credit as credit.now beside the units commissioned, and drop "
         'every None field from the decision. Whether a forecast is worth showing is circumstance by '
         'circumstance: it helps a decider whose choice commits a large amount of time or resources that it '
         'must decide to deploy or save; a decider that needs only its results, history and choices need not '
         'be shown it.\n'
         '\n'
         '3. The real time passed: time_accounting(ctx.clock.progress_time). The measured elapsed real time '
         "since the Episode began, as recorded for its last completed go, with the go's position, when it "
         'was captured, and two flags always stated: it includes idle time, and it is not compute '
         "consumption. Before any go has completed there is no receipt, and it says 'no_completed_unit' with "
         'no elapsed time; a receipt that was unavailable stays unavailable, with its reason. Use it where '
         'the choice depends on time already spent (waiting on a slow job, committing more time). How long a '
         "running job has run is another view, of the job, worked out against the decision's recorded time "
         'in the Episodes that launch searches.\n'
         '\n'
         'Each of these views refuses what is not the thing it reads (a page that is no page or rows that '
         'are not records, a receipt of another version, a state of another controller, a forecast with no '
         'unit), so nothing is shown rather than something guessed. The same way of showing is used for '
         'other parts of a record: the experimental-activity head is shown its finding progress as the whole '
         'count, the known findings that no longer count with the reason for each, and a page with its '
         'totals; a decision about a built database reads its numbers, booleans and fixed values, with a '
         'fact the check did not establish absent.\n'
         '\n'
         "Fixed numbers. OUTCOME_PAGE_SIZE = 8 in the head's and the three literature Episodes' summaries is "
         'a page size: how many tool outcomes one message lists, with the total said; since no caller reads '
         'a later page, it also decides how much of what was tried reaches the decider, which a page size '
         'alone never should (said above). The three functions hold no fixed number.',
 'shows': 'from function_library.records.own_outcomes import outcome_page\n'
          'from function_library.records.progress_views import time_accounting, yield_table\n'
          'from function_library.yield_estimators.yield_control import CompletionYieldController\n'
          '\n'
          "outcomes = [{'kind': 'tool', 'tool': 'read', 'outcome': {'n': n}} for n in range(10)]\n"
          "outcomes.append({'kind': 'child', 'slot': 'strategy', 'report': {'credit': 1.0}})\n"
          "page = outcome_page(outcomes, offset=0, limit=8, tools=('read',), tool_of=lambda row: "
          "row.get('tool'))\n"
          "assert page['total'] == 10 and page['next_offset'] == 8\n"
          "assert [row['outcome']['n'] for row in page['records']] == list(range(8))\n"
          "last_local_outcome = outcomes[-1]          # the child's report: no tool page holds it, so it is "
          'carried apart\n'
          "assert last_local_outcome not in page['records']\n"
          '\n'
          'none_yet = time_accounting(None)\n'
          "assert none_yet['status'] == 'no_completed_unit' and none_yet['elapsed_seconds'] is None\n"
          "receipt = {'version': 'episode_progress_time', 'point_kind': 'progress_receipt', 'position': 3,\n"
          "           'status': 'available', 'unavailable_reason': None, 'elapsed_seconds': 12.5,\n"
          "           'reference_elapsed_seconds': 0.0, 'captured_at': 't1', 'origin_captured_at': 't0',\n"
          "           'includes_idle_time': True, 'is_compute_consumption': False}\n"
          'shown = time_accounting(receipt)\n'
          "assert shown['elapsed_seconds'] == 12.5 and shown['is_compute_consumption'] is False\n"
          '\n'
          "controller = CompletionYieldController('job', 0.0, 0.5, 4.0)\n"
          "controller.observe('1', {'credit': 1.0})\n"
          "table = yield_table(controller.state(), forecast_unit='job_credit')\n"
          "assert table['version'] == 'episode_yield_table' and table['marginal_credits'] == [1.0]\n"
          "assert table['current_credit'] == 1.0 and table['stop_requested'] is False\n",
 'runs': 'python',
 'seen_in': (('records/own_outcomes.py',
              'outcome_page: one slice in position order with its total and next_offset, the tool filter by '
              'tool_of (required whenever tools= is given); an offset below 0, a limit below 1, either not a '
              'whole number (a true or false value does not pass), or a row that is not a record raises '
              'ContractError; it keeps nothing and repairs nothing'),
             ('records/progress_views.py',
              'time_accounting: the receipt shown as recorded, no clock read, absent before the first '
              "completed go; yield_table: the controller's state with credits unchanged, one table for a "
              'plain controller and another for the forecast controller'),
             ('yield_estimators/yield_control.py',
              'PROGRESS_TIME_VERSION, the receipt every estimator reads; YieldState and ForecastYieldState, '
              'the two states the yield table shows'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              'the page form: outcomes split by kind, the tool outcomes paged (OUTCOME_PAGE_SIZE 8), '
              'last_local_outcome and child_returns beside it, action_yields from the controller state'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'HISTORY_GUIDANCE: the page creates no new action and credits nothing again; decide puts '
              'own_outcomes, last_local_outcome, child_returns, investigation_progress, time_accounting and '
              'action_yields in the decision'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              'commission_context: own_outcomes, last_local_outcome and child_returns reach the model that '
              "fills a child's commission"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/internal_summary.py',
              "the page filtered to the reading tools, with tool_of reading the 'tool' key"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/internal_summary.py',
              'the page filtered to the one writing tool'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'the page filtered to the search units; child_returns without an objective, since every page '
              'child is given the same fixed one'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/msg_to_child.py',
              "objective_of: the page, last_local_outcome and child_returns in the context of the child's "
              'objective'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/msg_to_child.py',
              'objective_of: the page and child_returns, without last_local_outcome'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/task.py',
              'decide adds time_accounting and action_yields'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/task.py',
              "the same two in the strategy's decision"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              "the same two in the web search's decision"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              "the same two in the page reader's decision"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              'the page reader: action_yields from its controller state, no page of outcomes'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'the row form: counted and reported put each list of record references as its count; '
              'HISTORY_GUIDANCE on what reading the rows does not do; decide adds time_accounting and '
              'action_yields'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              "action_yields from a forecast controller, unit 'differential_credit'"),
             ('episodes/gene_annotation/organism_identification/task.py',
              'the row form: every unit with record_count in place of its references, the last again as '
              'last_local_outcome; INSTRUCTIONS: the model does not set action_yields and does not end the '
              'Episode'),
             ('episodes/gene_annotation/organism_identification/messages/internal_summary.py',
              "action_yields, unit 'taxon_credit'"),
             ('episodes/gene_annotation/feature_calling/task.py',
              'the same row form as organism identification; INSTRUCTIONS: action_forecasts and '
              "action_yields only inform the choice; searches_view: a running search's seconds worked out "
              "against the decision's recorded time"),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              "action_yields, unit 'feature_credit'"),
             ('episodes/gene_annotation/sequence_homology_evidence/*/messages/internal_summary.py',
              'the slow-job children: unit_rows, one row per completed unit, and the state they give; '
              "'yield_table' kept under its own name"),
             ('episodes/gene_annotation/sequence_homology_evidence/*/task.py',
              "the slow-job children's decide: unit_rows, the yield table whole and its current_credit as "
              'credit.now; None fields dropped'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/internal_summary.py',
              'the same slow-job form under feature calling'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'the same decide'),
             ('findings/investigation_progress.py',
              'project_finding_progress: the same way of showing for findings, the whole counted, reasons '
              'for what no longer counts, a page with its totals'),
             ('records/prepared_data.py',
              'prepared_features: the same way of showing for a built thing, numbers and fixed values, a '
              'fact not established absent')),
 'leads_to': (('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the whole of what a decider reads each go, of which its own record is one part: every line a '
               'choice names, the many as counts'),
              ('episodes/lessons/gene_annotation/never_a_message_cut_at_a_length_or_to_the_first_few.py',
               'why a view is made smaller by meaning, and when a page size passes: the test the first-page '
               'form is read against'),
              ('episodes/lessons/gene_annotation/showing_the_decider_the_forecast_when_its_choice_commits_much.py',
               "when the decider is also shown each offered step's forecast beside the yield table, as facts "
               'that decide nothing'),
              ('findings/lessons/investigation_progress/project_finding_progress/show_the_decider_counts_and_a_page_of_reasons.py',
               'the same way of showing applied to findings: the whole count, the reasons credit was lost, '
               'one page of details'))}
