LESSON = {'topic': 'Each go the model picks one run not yet made from a fixed list, or sets aside runs it judges '
          'cannot change the answer',
 'use_when': 'the possible runs are a fixed, finite list known at the start (each tool on each input, each '
             'database), their worth depends on what earlier runs found, and the model should be able to '
             'drop runs that can no longer change the answer instead of paying for them',
 'files': ('task.py', 'credit.py'),
 'says': 'Each go the model fills one request whose every field comes from a set code builds that go: one '
         'run still to be made (a tool, a sequence, a resource, for Kraken 2 an index), or set_aside with '
         'names of runs still on offer. A run already held is never offered again, as a consequence of how '
         'the request is built rather than a skip written into the credit; a failed run holds no sheet and '
         'is offered again. No choice ends the Episode; the stop rule does. set_aside lets the model act on '
         'what the forecasts cannot know: they come from what each tool earned before, not from what this '
         'DNA turned out to be, so once Kraken 2 has named a bacterial strain the virus classifiers are '
         'still forecast to earn and would spend minutes adding nothing. A run set aside is offered no more '
         'and forecast no more, setting aside earns nothing, and when every run left is set aside nothing is '
         'left to forecast and the stop rule ends the Episode. The model declines runs rather than ends the '
         'Episode, and is told that a run which could still settle the placement, or show it wrong, is to be '
         'made. This is a good pattern where runs cost real time. An answer that does not fit the schema is '
         'sent back for the same command in a valid form; what was chosen is never judged.',
 'leads_to': (('yield_estimators/lessons/yield_control/ForecastYieldController/forecast_each_offered_step_against_its_seconds.py',
               'why the stop ends the Episode once every run is set aside (a decision that offers no step '
               'has no row worth taking), and how each offered run is forecast and priced'),
              ('episodes/lessons/gene_annotation/organism_identification/each_option_said_plainly_by_what_it_can_and_cannot_do.py',
               'the words that let the model judge which runs are ruled out: what each tool can and cannot '
               'speak of, how long it takes, and what each index and database holds'),
              ('episodes/lessons/gene_annotation/never_a_rule_that_refuses_forces_or_forbids_a_choice.py',
               "why the model's own judgement takes runs off the offer as a choice and never through a rule "
               'that refuses or forces a step, and what may rightly be left off the list of choices'),
              ('episodes/lessons/gene_annotation/feature_calling/choosing_among_options_that_can_run_now.py',
               'the other way to treat a run already made: an exact repeat stays offered with a most of 0, '
               'since a deterministic repeat gives the same result, while a failed run can still earn'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the pathway this offer is one case of: a form built each go only of steps that can run, a '
               'misshapen answer repaired and never judged, a step done once leaving the list, and the same '
               'offer priced for the stop rule'))}
