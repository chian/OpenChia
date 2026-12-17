LESSON = {'topic': 'Which stop rule fits which Episode: a completion toward a known target, a bounded quality, an '
          "accumulation whose window is set by what a go costs, or a forecast of each offered step's gain "
          'against its seconds',
 'use_when': 'choosing how an Episode should stop: whether it works to a finish its commission states, '
             'toward a quality with a declared best it never reaches, through open-ended finds where nothing '
             'says how much there is, or by choosing each go among kinds of step that recur and take seconds '
             'to hours',
 'files': ('yield_estimator.py', 'credit.py', 'messages/read_from_parent.py'),
 'says': "Pick an Episode's stop rule from two facts about it: what its credit counts, and what one go is. "
         'Credit that runs to a finish the Episode knows (the milestones of one job, every point of an '
         'answer accounted for, every asked field of a passage stated) stops by a completion rule toward '
         'that target. Credit that is a quality with a declared best a run never reaches stops by a '
         'bounded-quality rule. Credit that counts what is found, where nothing held says how much there is, '
         'stops by an accumulation rule, whose window and streak are set by what one go costs. An Episode '
         'whose every go is a choice among kinds of step that recur and whose times run from seconds to '
         "hours stops by a forecast of each offered step's gain against its expected seconds at a price per "
         "second, each kind forecast on its own. A completion rule's forecast is limited by what is left and "
         'is exactly 0 at the target, so the Episode stops on the go that finishes, and short of the target '
         'it winds down once goes that add nothing pull the forecast below the cost. So each job Episode '
         'takes its target from its commission: a commission that only launches ends on the go the launch '
         'completes, one that follows the job ends on the go its result is graded, and a job that failed or '
         'stays running is wound down by goes that earn nothing, as the forecast falls to the cost. Checking '
         'off a list follows a completion curve; an accumulation rule is for open-ended work, and its '
         'forecast is not limited by a target. A reading leaf adds one more condition of its own: it stops '
         'when its input list is used up. Bounded quality and finite target make the same fit and differ in '
         "what their words say the credit is (the ready rules' own lesson tells which to take); a quality "
         'that nears its best, as 1 - 0.5^n over n papers does, takes bounded quality, and its continuation '
         'cost says how small a gain is still worth a go. Accumulation takes no cost and assumes nothing is '
         'known beforehand of what a go will bring; it needs a credit that never falls. It fits the '
         'experimental evidence head and the Episodes below it down to the page: their credit is what the '
         "claim's graded sheet gains, and nothing held bounds how many sources a round can reach. At the "
         'head only a round can earn at all (the literature chain or a narrower copy of the head; every '
         "tool's most is 0), so there are no kinds of step of very different time to weigh against each "
         'other, although its goes run from seconds to hours. What a go costs enters through the window and '
         'the streak alone. Where a go is a whole literature round of hours, or a search strategy of tens of '
         'minutes, the window is the shortest: two goes before the first fit, and one flat forecast stops. '
         'Where a go is one pick of a result or one read of a part, the shared longer window stands, and the '
         'list of what is left stops it too. A forecast takes, for every offered step, the most it can add, '
         'worked out by code from the credit where code can: what a program can state at most on a sequence '
         'of that length, the proved bound of one more test, 0 for a run already made (a repeat changes '
         'nothing), 0 for a head whose credit multiplies one still at 0; and UNBOUNDED where nothing held '
         "bounds it, as for the root's commission of a head. With kinds of step that recur there is a strong "
         "prior, so the forecast is that most times the share such steps earned, this run's own estimate "
         "moved toward earlier runs' ledger by at most a set share, or for a step with no bound the typical "
         "gain of its kind; it is a formula, never the model's guess. The cost is the step's expected "
         'seconds times the exchange rate, so a step of seconds and one of hours are weighed on one scale, '
         'and runs of one kind that earn nothing lower that kind alone. The Episode stops when no offered '
         "step's forecast is worth its cost and no started work is owed; an unknown forecast never stops it. "
         'Every number these rules take is a setting tuned for the case by how much one is willing to spend '
         "or wait: the exchange rate (higher ends sooner and prices long steps out), the ledger's share, "
         'recency and prior rows (how far earlier runs move a forecast, how fast they fade, how softly the '
         'first rows count), the window and streak (fewer goes after a dry spell, against a late gain '
         'missed), the completion cost and the continuation cost (how small a gain is still worth a go), and '
         "the certainty of the band. No decision of an Episode's model turns on them; how long an Episode "
         'runs is set through them, never by a count of goes.',
 'seen_in': (('episodes/answer_question/think/credit.py',
              'credit: 0.5 to the power of the points left unaccounted, so it reaches its most, 1, on the go '
              'every point is written with its evidence or has evidence asked for: a finish'),
             ('episodes/answer_question/think/yield_estimator.py',
              'binds finite_target(target=1.0) with its default continuation_cost 0.01: the run ends on the '
              'go that reaches 1'),
             ('yield_estimators/stop_rules.py',
              'finite_target and bounded_quality: the completion estimator on the share of the declared '
              'most, what a go may add limited by what is left and exactly 0 there; open_search for credit '
              'with no declared most'),
             ('yield_estimators/yield_control.py',
              'the controllers the example Episodes bind: CompletionYieldController (forecast limited by the '
              'distance to the target, cost below the target), AccumulationYieldController and '
              'ADAPTIVE_CONTROL (no cost; a flat streak or an item count of 0 stops), '
              "ForecastYieldController (each offered step's forecast against its expected seconds times "
              'exchange_rate; unknown never stops; no stop while work is owed)'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/read_from_parent.py',
              'read_from_parent: the commission sets the target, the units still obtainable under until: the '
              'estimate and the launch for launched, and also the ended search and the graded result for '
              'extracted'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/credit.py',
              'credit: four milestones of one job, each worth its unit once and counted only where the '
              'target holds it, so credit never passes the target'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/yield_estimator.py',
              "CompletionYieldController toward the commission's target; cost settings['cost'] times the "
              'smallest unit (0.5, half a unit), always below the target: it stops at once at the target and '
              'winds a failed or stuck job down'),
             ('tools/bvbrc_job_child.py',
              'completion_controller: the same binding, shared by the alignment and the position-test job '
              'Episodes'),
             ('episodes/gene_annotation/sequence_homology_evidence/*/yield_estimator.py',
              'the four children of the sequence-homology head, each a completion rule toward its '
              "commission's target: one remote search, one alignment, one position test, and all_vs_all's "
              'three units (database, matrix, committed clustering)'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/yield_estimator.py',
              'ListBoundCompletionYieldController: target 1.0, the share of the asked fields stated, plus '
              'the list of commissioned windows, one used up by each extraction whose forms were all '
              'accepted'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/yield_estimator.py',
              'the same ListBoundCompletionYieldController with a list of one window (ITEMS 1), so the '
              'Episode stops after its one extraction'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/table/yield_estimator.py',
              'the same as chunk: a list of one window, used up by the one extraction of the table'),
             ('literature/literature_leaf_list_stop.py',
              'ListBoundCompletionYieldController: the completion controller unchanged, plus a stop when no '
              'item is left on the input list'),
             ('episodes/answer_question/find/credit.py',
              'credit: 1 - 0.5^n over the papers that show the need, a quality with a most of 1 it never '
              'reaches'),
             ('episodes/answer_question/find/yield_estimator.py',
              'bounded_quality(most=1.0, continuation_cost=0.02): the cost lies between what a sixth paper '
              'that fully shows the need adds (0.016) and what a fifth adds (0.031)'),
             ('episodes/answer_question/credit.py',
              "credit: half the points the handed-in report shows (1 - 0.5^n), half the stand-in judge's "
              'share: a declared best of 1'),
             ('episodes/answer_question/yield_estimator.py',
              'bounded_quality(most=1.0, continuation_cost=0.016, uncertainty_alpha=0.05), with fit holding '
              'the stop while a report written and not yet handed in could add more than a go is worth'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'max_potential: UNBOUNDED for a literature round and for a narrower head, since nothing held '
              'bounds how many papers their searches reach, and 0 for every tool, since none changes a '
              'sheet'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'AccumulationYieldController with no cost and no item count; HEAD_CONTROL streak 1, window 2, '
              'subsample 2 on the adaptive threshold, because a go is mostly a literature round of about 1.7 '
              'hours'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/credit.py',
              "credit: the rise of the strongest evidence on the claim's sheet, never falling; max_potential "
              'UNBOUNDED for a strategy, 0 for a query of the records it holds'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/yield_estimator.py',
              'LITERATURE_CONTROL at the same shortest window (streak 1, window 2, subsample 2), no cost and '
              'no item count, a go being one search strategy of tens of minutes'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/yield_estimator.py',
              'STRATEGY_CONTROL at the same shortest window, where a go writes a query or hands a written '
              'query to a search'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/yield_estimator.py',
              'the shared ADAPTIVE_CONTROL (streak 4, window 8, subsample 4), a go being one pick, and '
              'items_remaining, the hits not yet picked, whose 0 stops it'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/yield_estimator.py',
              'the shared ADAPTIVE_CONTROL, and items_remaining, the parts of the paper (prose chunks and '
              'table regions) no child has read yet, whose 0 stops it'),
             ('episodes/gene_annotation/credit.py',
              'max_potential: organism identification UNBOUNDED, feature calling 0 until the organism has '
              'credit, an axis head 0 until both have; situations: first or further commission, and for an '
              "annotation the feature call's type and whether a database hit lies behind it"),
             ('episodes/gene_annotation/yield_estimator.py',
              "open_yield_controller('forecast') with recent_mean_math and expected_seconds_from_history: "
              'exchange_rate 0.001 credit a second, ledger_max_share 0.3, ledger_recency_rate 0.1, old '
              'ledger rows forgotten, no job kinds; a claim check (a commission of the experimental evidence '
              'head) of about two hours is priced against the typical gain of claim checks'),
             ('episodes/gene_annotation/task.py',
              'resume_action: the return owed to a head that left a job running; while it is owed the '
              'forecast rule does not stop'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              "max_potential: what the run's program can state at most on that stretch, 0 for a run already "
              'made; situations: the letters searched, the database and the program'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              'forecast with score_yield_math: exchange_rate 0.0005, at which a search of a few minutes to a '
              'quarter of an hour costs 0.1 to 0.45 against about 1 for a firm claim at a new place; '
              'ledger_max_share 0.1, ledger_recency_rate 0.1'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'max_potential: one new test of one sheet on one sequence, its entries and its one '
              "differential each at most the sheet's weight; 0 for a run held or set aside, so when every "
              'remaining run is set aside nothing is left to forecast and the rule ends the Episode'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              'forecast with recent_mean_math for tools from seconds (Kraken 2) to about 500 seconds '
              '(geNomad): exchange_rate 0.0005, ledger_prior_rows 1 so one empty result cannot switch a '
              'quick tool off, ledger_max_share 0.07, ledger_recency_rate 0.1'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'max_potential: the proved most one more test can add to the credit, 0 for a repeat, and '
              'UNBOUNDED for a selected registry tool, whose report can be of any size'),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              'forecast opened from its checked declaration: LEDGER_MAX_SHARE 0.5, LEDGER_RECENCY_RATE 0.1, '
              "RUN_ALONE_ACTIONS ('bvbrc_msa',), UNAVAILABLE_HOURS (1, 6, 24) after failures of a service in "
              "a row, and its own expected_seconds: MUSCLE's cost formula for an alignment, a fitted "
              'duration curve for a MetaCATS report'),
             ('configuration/yield_declarations.py',
              'open_yield_controller and forecast_definitions: the forecast kind takes a cost (exchange '
              "rate, job kinds), a cost estimator and a math estimate, and learns each action's share only "
              "from rows under that action's own definition")),
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'the ready rules themselves: which to bind by what the credit counts, and what goes wrong '
               'with the other choice'),
              ('episodes/lessons/gene_annotation/stop_by_forecast_against_seconds.py',
               'the forecast case in this parent, with what each of its settings trades'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_short_window_stop_for_hour_long_rounds.py',
               'the accumulation case where a go is a round of hours: why the window is the shortest'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/stop_at_the_target_or_when_goes_stop_paying.py',
               'the completion case for a job: it stops at once at its target, and a cost of half the '
               "commission's smallest unit winds down a job that failed or stays running"),
              ('episodes/lessons/answer_question/the_cost_of_one_more_go_and_the_go_a_written_report_waits.py',
               'the bounded-quality case: how small a gain is still worth a go, and the one go a written '
               'report is held for'),
              ('episodes/lessons/choose_columns/a_stop_for_a_best_score_that_has_no_most.py',
               'The stop for an Episode that improves one answer whose score can always be higher.'))}
