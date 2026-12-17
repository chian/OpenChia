LESSON = {'topic': 'Every fixed number, cut and pick by position in a triage Episode over search results, and why '
          'none takes a decision from its model',
 'use_when': 'checking that the fixed numbers of an Episode that picks results from a list are settings, '
             'guards, request sizes or definitions, and leave every judgement of the situation to the '
             "Episode's model",
 'files': ('yield_estimator.py',
           'credit.py',
           'task.py',
           'messages/internal_summary.py',
           'messages/read_from_parent.py',
           'messages/msg_to_child.py'),
 'says': 'A fixed number is fine when it does not take away a decision that an Episode which knows the '
         "situation should make. Here none does. The stop rule's window 8, subsample 4 and streak 4 are "
         'tuned settings of the shared adaptive control; they trade more pages after a dry spell against '
         "fewer. Its alpha 0.05 (the level of the fit's bands), its starting gamma 0 and the 0.1 of the "
         'median inside the adaptive gamma are part of how that control works. Its rho 0 only labels a stop '
         'as convergence or saturation and decides nothing. The list stop at 0 is a count of the hits left, '
         "not a number anyone chose. In credit.py a page's most possible gain is UNBOUNDED because nothing "
         'held bounds what a page can find. A ceiling made up from, say, the number of results would be a '
         "fake number, and such a number cannot always be had. Every other step's most possible gain is 0, "
         'since it changes no sheet. With this stop rule these numbers are only recorded: they change '
         'neither what the model is shown nor when the Episode stops. OUTCOME_PAGE_SIZE 8 shows the model '
         'the first eight of its own tool outcomes with their total. No decision turns on it, because every '
         "fetch and its provider status are in the fetch list, and every page's outcome is in the list of "
         'earlier pages. The lookup of listed papers sends at most 25 PubMed identifiers a request. That is '
         'a request size: every listed paper is looked up, in as many requests as needed. A Jev request is '
         "held within 22,000 tokens (its 32,000 budget less 10,000 headroom), and a hit's probability is the "
         "most over its windows. Those are the measuring model's own limits and the definition of its "
         "measure. A hit's provider rank is its position among the distinct publications of the result list, "
         'with the listed papers after them. Several picks by position are definitions, not choices: the '
         "current sheet is the latest page's sheet (a page returns the whole sheet as it stands after it), "
         'the finding is that of the latest page that carried one, and the assessment is the one the '
         'assessment step made. When a picked article is already held with its text under more than one '
         'source, the first by reference order is opened: they are the same article, so nothing turns on '
         "which. The page's objective is a fixed word, evidence_location_unknown, not a choice taken from "
         "anyone, because no one above the page can know where the paper's evidence is. The rest are guards "
         "on the commission's form: the task's version, axis and kind are constants, its credit unit must be "
         "a finite number above 0 (checked, and not used by this credit), a hit and the page's references "
         "must be non-empty, and a yield setting's alpha must lie between 0 and 1 and its cutoff must not be "
         'negative.',
 'leads_to': (('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'The test every number here is put to, the five kinds a number that passes falls into, and '
               'what to do with a number that would settle a decision.'),
              ('yield_estimators/lessons/stop_rules/open_search/setting_the_numbers_of_an_open_ended_stop.py',
               'What window 8, subsample 4 and streak 4 let a run do (a stop at its 11th unit at the '
               "earliest), what the adaptive bar's floor is, and how an Episode declares its own control "
               'instead.'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               'The page of the first eight outcomes judged against the rule that a view is never cut to the '
               'first few, and the row form a designer takes instead.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/the_most_a_go_can_add_from_the_credits_own_ceiling.py',
               "Where a go's most possible gain can be worked out from the credit's own ceiling, against the "
               'UNBOUNDED given here because nothing held bounds what a page finds.'))}
