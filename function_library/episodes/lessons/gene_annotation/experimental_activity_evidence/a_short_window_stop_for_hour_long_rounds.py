LESSON = {'topic': 'An accumulation stop rule tuned to the shortest window because each go is a round of an hour or '
          'more',
 'use_when': "an Episode's goes are costly child rounds that often bring nothing, its credit only "
             'accumulates, and it should stop after few goes that add nothing',
 'files': ('yield_estimator.py',),
 'says': "Its only stop is the library's AccumulationYieldController set to the shortest window: window 2 "
         'and subsample 2 (two goes before the first fit) and streak 1 (it stops at the first flat '
         'forecast). A go here is mostly a whole literature round of about 1.7 hours and 300 model calls. A '
         'longer window or streak keeps looking after a round that brought nothing, which costs a round of '
         'hours; a shorter one stops sooner and may stop before a later round would have gained. The window '
         'and streak are settings tuned to the cost and benefit of a go in the case; no choice of its model '
         "turns on them. Alpha 0.05, rho 0 and the adaptive gamma (the larger of one more result's gain and "
         "0.1 times the median recent gain) are the shared control's.",
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'Why an accumulation rule fits this Episode, and not a completion rule or a forecast of each '
               'step against its seconds, though its goes run from seconds to hours.'),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               'The shared control this Episode departs from (window 8, streak 4, subsample 4), what each '
               'number does inside the controller, and how the adaptive bar is read off the credit.'))}
