LESSON = {'topic': 'A forecast stop for tools that differ tenfold in time: each tool forecast as its most possible '
          'gain times the share such runs earned, priced per second, with one prior row so one empty result '
          'cannot switch a tool off',
 'use_when': 'the credit has no maximum but every offered action has a computable bound on what it can add, '
             "the tools differ greatly in how long they take, and the stop should weigh each one's forecast "
             'gain against its time, learning from this run and a little from earlier runs',
 'files': ('yield_estimator.py', 'credit.py'),
 'says': 'The stop rule forecasts each offered action as its max potential (the most the credit can rise if '
         'it is the next unit) times the share of their max potential that runs of that tool earned before, '
         "and ends the Episode when no forecast exceeds the action's expected seconds times exchange_rate. "
         "The forecast is a formula, not the model's estimate. The share is this run's own "
         "(recent_mean_math), moved at most ledger_max_share toward the ledger's running average under the "
         "same credit definition; with no run of the tool in this run, the ledger's average alone. This fits "
         'a credit with no maximum whose every action still has a bound, and tools whose times differ more '
         'than tenfold (Kraken 2 seconds, VITAP a few minutes, geNomad about 500 seconds). The settings are '
         'tuned for the case. exchange_rate 0.0005 credit a second prices a geNomad run at about 0.25 and a '
         "VITAP run at about 0.08, below a first run's forecast of half its max potential (0.5 or more), so "
         'each slow tool is taken while it is forecast to earn a good part of a strong result. A rate that '
         'prices a slow tool above what a first run of it can be forecast to earn (0.002 prices geNomad at '
         '1.0) means the one tool that places a distant virus is never asked; a higher rate ends sooner and '
         'skips slow tools, a lower one keeps them after they stop earning. ledger_prior_rows 1 stands a '
         "share of one half as a row before the ledger's oldest row of each tool, so the ledger learns "
         'softly: one ledger row of 0 gives 0.45, not 0, and a quick tool that rightly found nothing on one '
         'sequence is not switched off for the next. ledger_max_share 0.07 and ledger_recency_rate 0.1 are '
         'tuned settings: the most the ledger counts for in a forecast, and how fast its share rises to that '
         'and an old row fades; with them, once a tool has a run in this run, that run decides its forecast '
         'almost alone. job_kinds is empty because no run leaves a job running. All runs of one tool share '
         'one learned share, since the Episode states no situations; that share knows nothing of what this '
         'DNA turned out to be, which is what set_aside is for.',
 'leads_to': (('episodes/lessons/gene_annotation/organism_identification/a_steps_forecast_worked_out_by_formula.py',
               "the pathway this stop is one step of: the four parts of a step's forecast as each forecast "
               'Episode writes them in credit.py and yield_estimator.py, the failure each part answers, and '
               'the other designs'),
              ('yield_estimators/lessons/yield_control/weighted_estimate/weighing_the_ledger_of_earlier_runs_into_this_runs_forecast.py',
               "how the ledger's share rises toward ledger_max_share and old rows fade, why the ledger alone "
               'decides before this run has a number of its own, and the prior rows that answer it'),
              ('yield_estimators/lessons/yield_control/recent_mean_math/choosing_the_math_estimate_a_forecast_binds.py',
               'why the recent mean is the estimate bound here (a run that earned and then nothing is '
               'forecast at a third), and the fitted estimate that keeps a step on offer longer'),
              ('episodes/lessons/gene_annotation/organism_identification/one_run_a_go_or_runs_set_aside.py',
               'the choice that acts on what this share cannot know, what this DNA turned out to be: setting '
               'aside runs, after which nothing is left to forecast and the stop ends the Episode'),
              ('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'whether a forecast stop is the right stop at all: which Episodes take a completion toward a '
               'known target, a bounded quality or an accumulation instead, read from what the credit counts '
               'and what one go is'))}
