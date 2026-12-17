LESSON = {'topic': "Showing the deciding model each step's forecast when its choice commits much time or resources, "
          'as facts that decide nothing, with a choice that acts on what the forecast cannot know',
 'use_when': 'deciding whether the model that picks the next step should see what each step is forecast to '
             'earn and how long it will take, and how to word that so the forecast informs the choice '
             'without making it; a parent whose steps launch long jobs, commissions of hours or runs on a '
             'shared computing resource',
 'files': ('task.py', 'messages/internal_summary.py', 'credit.py'),
 'says': "Show the deciding model each offered step's forecast when its choice commits a large amount of "
         'time or resources that it must decide to deploy or save: then the forecast lets it weigh what a '
         'step is expected to earn against what it will spend. Where no choice commits much, a forecast adds '
         'little to the decision. The forecast informs and decides nothing: the instructions say the model '
         'does not set these numbers and cannot end the Episode, nothing refuses a choice against them, and '
         'the stop is the same whether or not they are shown. How it is done here. An Episode whose stop is '
         "the forecast controller has, at every decision, one row per offered step added to its model's "
         "request as action_forecasts: the step's max potential, forecast gain, expected seconds and whether "
         'the step is worth its price (and, while its service is down, until when), and the forecast and '
         'worth per situation, so a further commission on a peptide with a database hit is seen apart from a '
         "first one on a call with none. The Episode's own summary adds action_yields, its yield table: the "
         'credit so far, each gain in turn, whether a stop is asked for, and its settings. The instructions '
         "say what the rows are and what the choice costs: the organism head is told each tool's time "
         '(Kraken 2 seconds, geNomad and VITAP minutes), the root that a check of a claim takes hours and to '
         'spend the expensive steps where they tell the leading annotations apart; the descriptions of tools '
         'say where a forecast is 0 and why (a repeat returns the same result). A decider whose credit '
         "multiplies its children's credits is also shown a number code works out: the root's "
         "gain_of_one_credit, what one more unit of each head's credit would add to the root's credit now. A "
         'forecast is made from what steps of a kind earned before and from the most a step could add; it '
         'does not know what this input has turned out to be. The model does, so give it a choice that acts '
         'on that without forcing anything: the organism head offers set_aside, naming runs still on offer '
         'that can no longer change the placement (the virus classifiers once Kraken 2 has named a bacterial '
         'strain); credit.max_potentials then leaves them out, nothing of them is forecast, and when every '
         'run left is set aside the stop ends the Episode. Setting aside earns nothing, and the model is '
         'told that a run which could still settle the placement or show it wrong is to be made. An Episode '
         "whose stop forecasts no single step has no forecast per step to show. The answer_question root's "
         'stop is a ready rule over its credit as a whole, and its decider, choosing think or find, is shown '
         "the points with their findings, the judge's reading of the best report handed in, and the goals "
         'with how each came out. The experimental-activity head stops by an accumulation stop and shows its '
         'decider only the yield table of that stop.',
 'seen_in': (('yield_estimators/yield_control.py',
              'ForecastYieldController._rows: the row made for each offered step (max_potential, '
              'forecast_gain, expected_seconds, seconds_basis, threshold, worth, situations, a service shown '
              'unavailable until a time): the stop reads these rows, and the decider is shown the same rows '
              'without the price and the basis of the seconds'),
             ('records/progress_views.py',
              'yield_table: the Episode-wide table its summary adds; for a forecast stop the per-step rows '
              'are left to action_forecasts'),
             ('episodes/gene_annotation/organism_identification/messages/internal_summary.py',
              "action_yields built from the controller's state each go"),
             ('episodes/gene_annotation/organism_identification/task.py',
              "DESCRIPTIONS: each tool's time (Kraken 2 seconds to half a minute, VITAP a few minutes, "
              'geNomad several minutes); INSTRUCTIONS: action_yields as numbers it does not set, and the '
              'set_aside paragraph on what the forecasts cannot know; decide adds action_yields; set_aside '
              'runs no program'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'max_potentials leaves the runs set aside out, so nothing of them is forecast; SET_ASIDE_TOOL '
              'has a most of 0'),
             ('episodes/gene_annotation/task.py',
              'INSTRUCTIONS: the action_forecasts paragraph with its situations, a check of a claim taking '
              'hours, spending the expensive steps where they tell the leading annotations apart, and that '
              'the model cannot end the Episode; axis_view and feature_view: gain_of_one_credit worked out '
              'by code'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'INSTRUCTIONS: action_forecasts and action_yields only inform the choice and nothing refuses '
              'it; decide adds action_yields'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'the descriptions of tools and children say when the forecast shown is 0 and what the max '
              'potential shown is of; decide adds action_yields and the service outages'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'decide shows action_yields, the yield table of its accumulation stop: no forecast per step'),
             ('episodes/answer_question/task.py',
              "INSTRUCTIONS and _body: the decider sees the points, findings, the judge's reading, goals and "
              'what was done, and no forecast'),
             ('episodes/answer_question/yield_estimator.py',
              'its stop forecasts the credit as a whole, apart from the choice')),
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               "how the rows shown are made: a step's most possible gain times the share like steps earned, "
               'priced by its expected seconds'),
              ('episodes/lessons/gene_annotation/organism_identification/one_run_a_go_or_runs_set_aside.py',
               'the choice that acts on what the forecast cannot know, as a single point: set_aside, what it '
               'earns, and how it lets the stop end the Episode'),
              ('episodes/lessons/gene_annotation/situations_keep_forecasts_apart.py',
               'how this parent keeps the forecasts of unlike steps apart by situation, which the rows then '
               'show'),
              ('episodes/lessons/gene_annotation/organism_identification/each_option_said_plainly_by_what_it_can_and_cannot_do.py',
               'the words shown beside the forecast: each option said by what it can and cannot speak of and '
               'about how long it takes'))}
