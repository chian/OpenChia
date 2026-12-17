LESSON = {'topic': 'When the accumulation formula is the right stop: open-ended work whose yield is not known '
          'beforehand, not a list to finish',
 'use_when': 'choosing a stop rule for work that keeps finding or improving with no known end, such as '
             'searching a text or a literature for what it holds, or making a result better until it cannot '
             'get better, rather than finishing a known list',
 'files': ('yield_estimator.py',),
 'says': 'accumulation_yield expects of the next go what the record so far has brought per go (given '
         'outstanding_history, per unit on offer, times what is on offer now), starting from a stated '
         'expectation; it is the shape for open-ended work, where nobody knows beforehand how much credit '
         'there is to earn: an Episode that reads a text for its facts, when what is in the text is not '
         'known a priori, or one that improves a design whose score declares no best, getting better and '
         'better until it cannot get any better. It is not the shape for a job that is done when a known '
         'list is done, such as writing the files of a folder one a go: completions have an estimator of '
         'their own. In the library that is completion.py, bound through the ready rules finite_target '
         '(credit toward a known most, done there) and bounded_quality (a quality with a declared most it '
         'may never reach); open_search is the ready rule on this formula. Two things the shape leaves out: '
         'it assumes nothing is known of what credit a go will bring, so a strong prior (as repeat tests '
         'give) can only go in as initial_expectation; and cost is no part of it: this function takes credit '
         'alone, and its bar, score_resolution, is the smallest credit that counts, not a price of a go.',
 'leads_to': (('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'How to pick among open_search, finite_target and bounded_quality by what credit.py counts, '
               'with lines that show open_search stopping a list long before it is done.'),
              ('yield_estimators/lessons/accumulation/accumulation_yield/stopping_an_open_ended_search.py',
               'The formula worked out, its outcomes, and its forms: the ready rule open_search, the form '
               'that weighs what is still on offer, and the controller that waits for a streak of flat '
               'goes.'),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               "How to set initial_expectation and score_resolution from the credit's smallest step, and how "
               'many goes that add nothing each setting allows.'))}
