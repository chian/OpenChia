LESSON = {'topic': 'Whose decision a fixed number takes: a tuned setting of the stop, a weight inside scoring code, a '
          "guard, a page size and a tool's own limit stay fixed; a quantity that turns on what the run meets "
          'is left to the model, the parent or the stop rule',
 'use_when': 'deciding whether a number in an Episode or in a function it binds may be a constant, or must '
             'be a choice of the model, a field of the commission or something the stop rule works out; '
             'checking a design for numbers that decide what the Episode should decide',
 'files': ('task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/internal_summary.py',
           'messages/msg_to_child.py'),
 'says': 'A fixed number is fine when it does not take away a decision that an Episode which knows the '
         'situation should make. So before a number is written, name the decision it settles and who knows '
         'the situation that decision turns on. If its right value depends on what this run meets and could '
         'not be known when the code was written (how many goals to send, how much of a page to read, which '
         'tuning to try, how long to wait for a job, how many sequences to take of each candidate, whether '
         "one more step of a kind is worth it), it is the Episode's decision: the model chooses it from what "
         'it is shown, the parent sets it in the commission, or the stop rule works it out from the record. '
         'A constant there decides every situation the same way, and the fix is to make the number a choice, '
         'a parameter or a fit, never to look for a better constant. If no decision of an Episode turns on '
         'the number, it is practical and stays fixed, and a sentence beside it says which of five kinds it '
         'is. A tuned setting of the stop says how much one more go must be worth, or how a fit reads the '
         'goes: a continuation cost, an exchange rate of credit per second, a window and a streak, a '
         "ledger's share, the hours a failing service is priced out. Only the stop rule ends an Episode, so "
         "these set how long it runs with no count of goes anywhere. Each is the Episode's own, written in "
         'its yield_estimator.py with what it trades, and the shared rule takes it as a parameter: the same '
         'ready rule takes 0.02 where credit counts papers (a sixth paper is no longer worth a go) and 0.016 '
         'where it counts the points of a report handed in (a fifth point is not); the same accumulation '
         'control takes window 8 and streak 4 where a go is one pick of a search result, and window 2 and '
         'streak 1 where a go is a literature round of hours (the streak counts forecasts the fit found '
         'flat, so the fit still decides). A count of goes that ends a run in place of the fit is the other '
         'design, and it is never right: it decides for every situation. A weight or tolerance inside '
         'scoring code values progress: the 0.5 by which each further paper adds half of what is left, the '
         "judge's half of a credit, the epsilon and axis weights of a product of axes, a sheet's weight that "
         'puts a typical strong result near 1. Scoring is automatic code with no choice in it, and behaviour '
         'is steered through it. A guard refuses, loudly, what cannot be done or would mean nothing, and the '
         'model answers again: a share between 0 and 1, a count of at least 1, at least two candidates for a '
         'test that tells candidates apart, an estimate between a second and a week. Inside the range the '
         "choice stays the model's, and a range is no deadline. A guard on a loop stops what cannot go on: a "
         'window of one character is not cut again. A page size says how much is shown or read at once while '
         'the rest stays within reach and its total is said: a part of a web page that the next read goes on '
         "from, the first eight of an Episode's own outcomes with their total while every fetch and every "
         "page's outcome stands in lists of their own, a paper cut into passages of 2,000 characters each of "
         'which is measured and stays a choice. A cut that throws away what the model gave or what a '
         'decision needs is not a page size: no number in these Episodes caps how many goals, points, '
         'findings or methods the model gives. Where the decision needs all of a view, no size is chosen at '
         "all: the view is cut in two only each time the model service refuses it whole. A tool's own limit "
         'belongs to the tool: the longest query a search service accepts, the most results a search '
         "returns, the spacing a job service needs between status requests, a measuring model's token "
         'budget. Where it shapes what can be chosen it is shown to the model, which chooses around it (a '
         'sequence too long to search whole is said to be so and no search of it is offered, while the tools '
         'still take it); inside an estimate it bounds the most a step can add, which the forecast reads and '
         'nothing enforces. A default the model may override (the characters of a page read when it names '
         'none, the genetic code expected when no organism is held) and a shared default an Episode keeps or '
         "replaces with its own (a ready rule's default cost, the shared accumulation control) take no "
         'decision either. Where a number would settle a decision, give it to whoever knows the situation. '
         'The designer of the Episode knows what one of its goes costs: a tuned setting in its own file. The '
         'parent knows what it commissions: a field of the commission, inside a guard (how many sequences of '
         "each candidate go into an all-vs-all, 2 to 20, chosen by the parent's model). The model knows what "
         'this run has found: the inflation and contrast of a clustering chosen on the facts of the matrix, '
         'how many tries before one is committed, runs set aside once what is held rules out that they '
         'change the placement, the seconds of a wait and the estimate of a job, how many goals to send at '
         'once. The stop rule knows whether more goes are worth it: how many checks of claims or searches '
         'are made follows from forecasts and their price. A step that looks worthless is not switched off '
         'by a number: it stays offered, and its most possible gain (0 while what it multiplies is 0, 0 for '
         'a repeat of a run already made), its forecast learned by situation, a prior row that keeps one '
         'empty result from deciding, or its price says so.',
 'shows': 'from function_library.yield_estimators.stop_rules import bounded_quality\n'
          'from function_library.episodes.answer_question.find import yield_estimator as find_stop\n'
          'from function_library.episodes.answer_question import yield_estimator as answer_stop\n'
          'from function_library.episodes.answer_question.find.credit import credit\n'
          'from function_library.model_asking.windows import window_at, windows\n'
          'from function_library.web_reading.web_reading import PAGE_AT_ONCE, read_page\n'
          'import inspect\n'
          '\n'
          "# A tuned setting of the stop: one ready rule, each Episode's own cost, set where the Episode "
          'binds it.\n'
          'assert find_stop.SETTINGS["continuation_cost"] == 0.02 and '
          'answer_stop.SETTINGS["continuation_cost"] == 0.016\n'
          'assert bounded_quality(most=1.0, continuation_cost=0.05).SETTINGS["continuation_cost"] == 0.05\n'
          "# The setting is placed in the credit's own terms: a fifth paper that fully shows the need is "
          'worth a go, a sixth not.\n'
          'def papers(n):\n'
          '    return credit({"distinct": [{"url": f"u{i}", "title": f"T{i}", "bears": 1.0} for i in '
          'range(n)]})\n'
          'assert papers(5) - papers(4) > find_stop.SETTINGS["continuation_cost"] > papers(6) - papers(5)\n'
          '# A page size that is only a default: the call takes any number of characters, from any '
          'character.\n'
          'assert inspect.signature(read_page).parameters["characters"].default == PAGE_AT_ONCE\n'
          '# No page size where the decision needs the whole view: one window until the service refuses it, '
          'then halves read in\n'
          '# turn that together are the view.\n'
          'view = "point one\\npoint two\\npoint three\\npoint four\\n"\n'
          'assert window_at(view, 0, 0) == {"number": 1, "of": 1, "text": view, "end": len(view)}\n'
          'assert "".join(part for _, part in windows(view, 2)) == view and len(windows(view, 2)) == 4\n',
 'runs': 'python',
 'seen_in': (('episodes/answer_question/find/task.py',
              "STEPS and INSTRUCTIONS: results, characters and first_character are the model's to give each "
              "go, the defaults standing only when it gives none, and the search service's own most of 100 "
              'results is stated to it; _admit_for refuses a bears outside 0 to 1 (a guard) and caps '
              'nothing: every finding the model keeps is checked and kept'),
             ('web_reading/web_reading.py',
              'RESULTS_AT_ONCE 5 and PAGE_AT_ONCE 15,000 are defaults of one call, and a long page is read '
              'on from end_character, so the size of one read decides nothing; _how_many refuses a number '
              'below 1 by raising (a guard); read_page asks the web tool for as much as it gives at once and '
              'reads a page it shortened whole from its file, so no part of a page is chosen by its '
              'position'),
             ('model_asking/windows.py',
              'halves and window_at: a view is cut in two only for each time the model service refused it '
              'whole and nothing is cut away, so no page size is chosen; a window of one character is not '
              'cut (a guard on the loop)'),
             ('episodes/answer_question/find/credit.py',
              'credit 1 - 0.5^n over papers: the 0.5 is a weight inside scoring code, each further paper '
              'that fully shows the need adding half of what is left'),
             ('episodes/answer_question/find/yield_estimator.py',
              "bounded_quality(most=1.0, continuation_cost=0.02): a tuned setting placed in the credit's "
              'terms, between what a fifth and a sixth paper add; how long the search goes on is set here '
              'and by no count of goes'),
             ('episodes/answer_question/task.py',
              'the model chooses think, or find with any number of goals, all run at once; nothing caps how '
              'many goals it names or how often think runs, and the check refuses only an answer it cannot '
              'carry out (no goal, a goal not shown, one named twice)'),
             ('episodes/answer_question/credit.py',
              "JUDGE_HALF 0.5, which splits credit between the points handed in and the stand-in judge's "
              'score, and the 0.5 of 1 - 0.5^n, by which each further point adds half of what is left: '
              'weights inside scoring code'),
             ('episodes/answer_question/yield_estimator.py',
              'continuation_cost 0.016 and uncertainty_alpha 0.05 of the same ready rule, with what a '
              "smaller or larger cost trades written beside it in the credit's own terms"),
             ('yield_estimators/stop_rules.py',
              'finite_target, bounded_quality and open_search take every number as a parameter and hand them '
              'back in SETTINGS, which a settings file or a replay can replace: the shared rule fixes no '
              "Episode's value"),
             ('episodes/gene_annotation/feature_calling/task.py',
              "searchable and decide: the service's own longest query is shown as "
              'search_query_letters_limit, only a search that can run is offered and the tools still take a '
              'longer sequence; DEFAULT_GENETIC_CODE is named to the model, which chooses among every code '
              'the length takes; the sequence, program, database and until (wait for the result or leave it '
              "running) are the model's"),
             ('jobs/bvbrc_job_route.py',
              "QUERY_LETTERS_LIMIT 64,000: the longest query the service was measured to accept, a tool's "
              'own limit and not a choice'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "search_max_potential and gene_finding_max_potential: the tools' own numbers (the E-value "
              'cutoff, the hit limit, the bits a residue can give, the shortest gene Prodigal calls) bound '
              'the most one step can add, an estimate the forecast reads and never a cap; 0 for a run '
              'already made'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'exchange_rate 0.0005 with what a search of minutes costs against a firm claim written beside '
              "it, and the ledger's share and recency: the Episode's own tuning; situations keep one kind of "
              "search from deciding another's forecast"),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              "estimate and monitor: the estimate of the job and the seconds of each wait are the model's, "
              "from the service's spacing up; the program and the database are the parent's, and a fix may "
              'change only the resource'),
             ('tools/bvbrc_blast_search.py',
              'ESTIMATE_RANGE (1 to 604,800 seconds) and WAIT_RANGE_MAX 1,800: ranges of the form inside '
              "which the model chooses, no deadline; minimum_wait: the service's own spacing plus a "
              'one-second clock margin'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'set_aside: the model, which sees what this DNA has turned out to be, sets aside runs that '
              'cannot change the placement, which the forecast cannot know; minItems 1 is a guard of the '
              'form'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              "ledger_prior_rows 1: the share of no history stands as one row before the ledger's oldest row "
              'of each tool, so one empty result of a quick tool cannot price it out for every later '
              'sequence; the tool stays offered and the forecast moves with what is found; ledger_max_share '
              '0.07 and ledger_recency_rate 0.1 are settings of the forecast'),
             ('episodes/gene_annotation/credit.py',
              'EPSILON, AXIS_WEIGHTS, FEATURE_CREDIT_SCALE and the credit units handed to the heads: weights '
              "of the root's credit, all in one file; max_potential 0 for a head while what its credit "
              "multiplies is 0 is the credit's arithmetic, and the head stays offered"),
             ('episodes/gene_annotation/yield_estimator.py',
              "exchange_rate 0.001, the price of a second in the root's credit, a tuned setting: how many "
              "checks of claims the root makes is the forecast's, priced by this rate"),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'UNAVAILABLE_HOURS (1, 6, 24): after failures of a service in a row its steps are priced at '
              'forecast 0 for that many hours and stay offered; LEDGER_MAX_SHARE, LEDGER_RECENCY_RATE and '
              'RUN_ALONE_ACTIONS: settings of the forecast'),
             ('yield_estimators/yield_control.py',
              'ForecastParameters requires ledger_max_share and ledger_recency_rate with no default; '
              "ForecastCost's unavailable_hours prices an action and keeps it offered; ADAPTIVE_CONTROL is a "
              'shared default an Episode keeps (web_search) or replaces with its own AccumulationControl '
              "(the experimental activity head's HEAD_CONTROL)"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              "all_vs_all_fields: per_candidate is the parent model's choice within PER_CANDIDATE_RANGE, and "
              'two or more candidates are required because one candidate cannot be told apart: a field of '
              'the commission inside a guard'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/task.py',
              "cluster: the inflation and the contrast are the model's, from fixed sets, chosen on the "
              'matrix_facts it is shown; how many tries it makes before committing one is its own'),
             ('grading/cluster_sheet.py',
              'INFLATIONS and CONTRASTS: the controlled values a tuning may take; which one is tried is the '
              "model's"),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'HEAD_CONTROL: the shared accumulation control with streak 1, window 2 and subsample 2, '
              'because one go is a literature round of hours'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/yield_estimator.py',
              'ADAPTIVE_CONTROL kept (window 8, subsample 4, streak 4) where one go is one pick of a result; '
              'items_remaining, the hits not yet picked, stops it at 0: a count of what is left, not a '
              'number anyone chose'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'OUTCOME_PAGE_SIZE 8: the first eight of its own tool outcomes with their total, while every '
              "hit not yet picked stands in input_list, every fetch in hit_fetches and every page's return "
              'in child_returns: a page size no decision turns on'),
             ('literature/literature_page_content.py',
              'CHUNK_SIZE 2,000, CHUNK_OVERLAP 200, REPORT_WINDOW_BYTES and TABLE_PREVIEW_CHARS 512: sizes '
              "of the reading units and of a preview; the measuring model's budgets come from its own "
              'client, and a unit too large for them is measured in windows'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              "the page's model chooses which chunk or table a reader takes next, or the report reader over "
              'the rest, among every unconsumed part, each measured once; no order is prescribed'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              'every method a passage reports is named and its form filled: no number caps how many, and '
              'whether a cap is ever needed is learned by watching runs')),
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'which stop rule an Episode binds from what its credit counts and what one go is, and so '
               'which tuned settings of the stop it will hold'),
              ('yield_estimators/lessons/stop_rules/bounded_quality/the_cost_of_going_on_and_how_to_set_it.py',
               'how to set the cost of going on, the one number that decides how long a completion stop lets '
               'a run go, from the smallest step the credit can take or on records of runs'),
              ('web_reading/lessons/web_reading/read_page/no_part_of_a_page_chosen_by_its_position.py',
               "a default and a tool's own limit worked through on one function: the characters a read gives "
               "when none are named, the web tool's ceilings, and why no part of a page is cut by its "
               'position'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/the_tuning_is_the_models_chosen_on_facts_of_the_data.py',
               'a quantity left to the model in full: a tuning chosen from small fixed sets on facts of the '
               'data shown before and after each try'),
              ('episodes/lessons/gene_annotation/organism_identification/one_run_a_go_or_runs_set_aside.py',
               'a step that looks worthless kept on offer and set aside by the model, which knows what this '
               'run found where the forecast cannot'))}
