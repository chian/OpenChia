LESSON = {'topic': "A step's forecast worked out by code, never by the model: the most the credit can rise if it is "
          'next, the share like steps earned before, the ledger of earlier runs, and the price of its '
          'seconds',
 'use_when': 'an Episode chooses each go among kinds of step that differ greatly in what they cost and what '
             'they can earn (a quick lookup beside a run of many minutes, a tool beside a job at a service, '
             'a commission of hours), each kind is taken again and again, and it should stop when no step on '
             'offer is worth its time; deciding between a forecast of each step and a stop that forecasts '
             "the Episode's own run of gains",
 'files': ('credit.py', 'yield_estimator.py'),
 'says': 'Forecast each offered step by code from four parts: the most the credit can rise if that step is '
         'next (credit.py max_potential), the share of that most which earlier steps of the same kind and '
         "situation earned (credit.py situations), the ledger of earlier runs, which moves this run's share "
         "part of the way toward what those runs earned, and the price of the step's expected seconds at a "
         "rate of credit per second. The Episode stops when no offered step's forecast exceeds its price and "
         'no started work is owed. The forecast is that stop, so it is a formula and the model estimates '
         "nothing: an Episode is stopped only by its own estimator's formula, never by a model's say. Use it "
         'where the kinds of step differ greatly in cost and in what they can earn and each kind recurs, so '
         'what steps of a kind earned is a strong prior for the next: three classifiers that take seconds, a '
         'few minutes and about eight minutes (organism identification); searches at a service, a gene '
         'finder and an RNA family scan (feature calling); quick local tools beside jobs left running at a '
         'service (sequence homology); and the commissions of whole heads, a check of one claim taking about '
         'two hours (the root). Each part answers a failure. (1) The most a step can add is read from how '
         'the credit and the tool work: the bits of one classification sum to at most 1, so it adds at most '
         "its sheet's weight, the support of the claims waiting for it and one differential; a program can "
         'state only so much on a stretch of a given length; a profile scan reports at most the profiles its '
         'database holds. A deterministic repeat would give the same result, so its most is 0: it is priced '
         'out, never refused. Where the credit is a product, a step that multiplies a factor still at 0 has '
         'a most of 0 (no other head of the root earns before the organism is credited, and no annotation '
         'head before a feature is). A step whose gain nothing bounds is UNBOUNDED and is forecast at the '
         "typical gain of its kind. Each action's bound has a name (MAX_POTENTIALS), and learned shares are "
         'kept under the digest of the credit definition and that name, so a changed credit or a changed '
         'bound starts only its own shares afresh. (2) Situations keep apart steps that earn differently: a '
         'search by its letters, database and program, or by the kind of organism its query is from; a gene '
         "finding under the expected genetic code or another; a head's commission first or further, on a "
         'feature call of which type, with or without a database hit behind it. A unit counts only in its '
         'own situation, never at a discount, and a step with several possible situations is forecast at the '
         'highest. Without them one search that rightly found nothing makes every like search forecast 0 and '
         "the Episode ends with databases untried. (3) The share is this run's own estimate for that kind "
         'and situation (a mean in which each earlier step weighs half the next, so after nothing new comes '
         'a second time the forecast is very low; or the fit of each gain against its time), moved toward '
         "the ledger's running average by a share that rises with the ledger's rows to a cap, older rows "
         'fading. Thin history means little is known, so the forecast leans on this run: with no ledger row '
         "it is this run's alone, with no step of the kind in this run it is the ledger's, with neither it "
         'is unknown, and an unknown forecast never lets the Episode stop. One prior row of one half '
         '(organism identification) keeps one empty result from switching a quick tool off. A step that only '
         'launched a job is pending and teaches its kind nothing; the step that collects the result does. An '
         'action whose ledger shares would mislead this run can be forecast from this run alone '
         '(alignments). (4) The price is expected seconds times exchange_rate. The seconds are measured: the '
         "median of the kind's past steps, or of its jobs plus the deciding; where a job's cost grows with "
         "its size, a formula of the size fitted on measured jobs (an alignment by MUSCLE's c(n^2 L + n "
         'L^2), a MetaCATS report by its duration curve), the size stated in the situation and read by the '
         'price alone. Unknown seconds price at 0; a step refused for good, or one whose service keeps '
         'failing, is priced out (the service for a set number of hours). The other design: where one kind '
         'of step does the earning and nothing bounds what it can add, it is not known what credit a step '
         'will get, which is the shape the accumulation estimator assumes. The experimental-activity head, '
         'whose every tool has a most of 0 and whose literature rounds are UNBOUNDED, stops by an '
         'accumulation stop over its own run of gains. Where the credit has a declared most and the Episode '
         'has few kinds of go (the answer_question root: think or find), a ready rule for a bounded quality '
         'forecasts the credit as a whole, and the one step whose most code can work out, handing in the '
         'report as written, stands as the forecast when it is the larger and holds the stop while it is '
         'worth more than a go. Numbers: exchange_rate, ledger_max_share, ledger_recency_rate and '
         "ledger_prior_rows are each Episode's settings, tuned per case by its resources and its willingness "
         'to spend or wait (a higher rate stops sooner and prices slow steps out; a higher ledger share '
         'trusts earlier runs over this one; a higher recency rate forgets faster). The halving inside the '
         "recent mean, the prior's one half (the share of no history) and the 1e-9 tolerance that keeps "
         'rounding from reading as a loss sit in the estimating code and take no decision from an Episode.',
 'seen_in': (('episodes/gene_annotation/organism_identification/credit.py',
              "max_potential and max_potentials: the most one new run can add, from the sequence's sheet; a "
              'run held, or set aside, drops out and so is forecast at nothing; set_aside itself has a most '
              "of 0; MAX_POTENTIALS names each tool's bound"),
             ('grading/taxon_candidates.py',
              'test_max_potential: the proof of the bound, the bits of one test summing to at most 1, so '
              'entries at most the sheet weight plus the outstanding claim support, and one differential at '
              'most the weight'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'search_max_potential, gene_finding_max_potential and rna_scan_max_potential: the most read '
              'from how each program works on a stretch of that length; a repeat is 0; situations: letters, '
              'database, program, and for a gene finding the expected genetic code or another; '
              'outcome_pending: a launched search teaches nothing until it is extracted'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'found_max_potential: a proved most for every action, 0 for a repeat, UNBOUNDED only for a '
              'selected tool that can import a report of any size; situations: the kind of organism for a '
              "database search, first or further alignment, and the job's size levels that only the price "
              'reads; service_used and service_result for a service that fails'),
             ('episodes/gene_annotation/credit.py',
              "max_potential: the root's steps are 0 until the factors they multiply are above 0, else "
              "UNBOUNDED; situations: a head's first or further commission, and for the annotation head the "
              "feature call's type and whether a database hit lies behind it; outcome_pending for a head "
              'left at work; CREDIT_DEFINITION and MAX_POTENTIALS name what the learned shares are on'),
             ('episodes/gene_annotation/organism_identification/yield_estimator.py',
              "the forecast stop opened with this run's recent mean, the plain price from measured seconds "
              'and one prior row, so one empty run does not switch a quick tool off; why the rate lets the '
              'slow tools be taken while they can still earn'),
             ('episodes/gene_annotation/feature_calling/yield_estimator.py',
              "the same stop with the fit of each gain against its time as this run's estimate, and a small "
              "ledger share so this run's own searches decide"),
             ('episodes/gene_annotation/sequence_homology_evidence/yield_estimator.py',
              "expected_seconds and muscle_cost_seconds: this head's own price, a formula of the job's size "
              'fitted on measured jobs; RUN_ALONE_ACTIONS for alignments; UNAVAILABLE_HOURS for a service '
              'that keeps failing'),
             ('tools/bvbrc_metacats_search.py',
              'expected_job_seconds: the duration curve of measured jobs that prices a MetaCATS report by '
              'its size'),
             ('jobs/duration_curve.py',
              "fitted and predicted: seconds = constant + scale x the product of the size's fields to their "
              'powers, fitted on the measured jobs the ledger holds, each weighted by its age (only the '
              'scale while there are fewer distinct sizes than numbers to fit); what expected_job_seconds '
              'reads'),
             ('episodes/gene_annotation/yield_estimator.py',
              "the root's stop: UNBOUNDED steps forecast at the typical gain of their kind, unknown until a "
              'step of the kind is seen anywhere; exchange_rate 0.001 credit a second, at which a check of a '
              'claim of about two hours is priced against the typical gain of claim checks'),
             ('configuration/yield_declarations.py',
              'forecast_definitions: per action, the digest of the credit definition and the name of its '
              "bound; open_yield_controller('forecast', ...): the parts an Episode hands its stop"),
             ('yield_estimators/yield_control.py',
              'the ForecastYieldController section: ForecastYieldEstimate.expected_gains (share times the '
              "most, typical gain when UNBOUNDED, 0 at a most of 0, the highest of a step's situations), "
              "_situation_value and weighted_estimate (the ledger's capped share, the prior rows), "
              "recent_mean_math and score_yield_math (this run's estimate), expected_seconds_from_history "
              '(the plain price), and ForecastYieldController._rows and observe (worth when the forecast '
              'exceeds seconds times the rate or is unknown; stop when nothing is worth it and no work is '
              'owed)'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'max_potential: every tool 0, a literature round UNBOUNDED: one kind of step earns and nothing '
              'bounds it'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              "the other design: an accumulation stop over the Episode's own run of gains, no forecast per "
              'step'),
             ('episodes/answer_question/yield_estimator.py',
              'the other design for a credit with a declared most: the ready rule forecasts the credit as a '
              'whole; unhanded is the one step whose most code works out, and it holds the stop'),
             ('yield_estimators/stop_rules.py',
              'bounded_quality: the ready rule that answer_question binds')),
 'leads_to': (('grading/lessons/differential_credit/test_max_potential/the_most_one_more_test_can_add_from_where_the_candidates_stand.py',
               "part (1) in full: the most one more test can add, proved for each way a test's values can "
               'lie (between 0 and 1, below zero, weighed by its data, a re-analysis, new positions only, a '
               'classifier whose database covers part of the candidates)'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/forecasting_a_step_only_from_its_own_situation.py',
               "part (2) in full: how credit.py states a step's situations, how a step that could be taken "
               'in several is priced, and what the forecast refuses when situations come with some units and '
               'not others'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "part (3) in full: the formula of the ledger's share, why the ledger alone decides before "
               'this run has a number of its own, and the two adjustments, prior rows and steps forecast '
               'from this run alone'),
              ('yield_estimators/lessons/yield_control/expected_seconds_from_history/pricing_a_step_by_its_expected_seconds.py',
               "part (4) in full: the order in which the plain estimator finds a step's seconds, how a size "
               'stated in the situation prices a job without splitting its record, and how to set the '
               'exchange rate'),
              ('episodes/lessons/gene_annotation/organism_identification/forecast_stop_priced_by_time_with_a_soft_prior.py',
               'the forecast set for one Episode: why its exchange rate lets the slow tools be taken while '
               "they can still earn, and what one prior row does to a quick tool's forecast"))}
