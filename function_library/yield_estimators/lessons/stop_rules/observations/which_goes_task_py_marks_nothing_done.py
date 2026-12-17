LESSON = {'topic': 'Which goes a stop rule counts: task.py marks a go on which nothing could come of it nothing_done, '
          'and the fit reads only the goes left',
 'use_when': 'some goes of an Episode only prepare, wait, move a long view on or cut a request the service '
             'found too long, and the stop rule must read only the goes that tried; deciding which goes '
             "task.py marks so, and building a fit of one's own that keeps the same goes out",
 'files': ('task.py', 'yield_estimator.py'),
 'says': 'A stop rule fitted to the record reads each go it is handed as evidence of how fast credit comes. '
         'So the record is read through observations(record): every entry except one whose outcome is a '
         'mapping holding "nothing_done" (the constant NOTHING_DONE) with a true value. finite_target, '
         'bounded_quality and open_search call it first, so a marked go is out of everything they read: its '
         'change of credit, its seconds, the median that sets the typical go, the count of observations. A '
         'designer who binds a ready rule writes nothing in yield_estimator.py for this; the whole of it is '
         "the mark task.py puts in a go's outcome. A go that tried and earned nothing is the evidence the "
         'stop reads and is never marked.\n'
         '\n'
         "Which goes to mark, as the library's example Episodes that answer a research question mark them. "
         'Marked: a go on which the service refused the request as too long and the view is cut in two to be '
         "shown again ('Nothing was chosen on this go'); a go on which the model chose only read_on, to see "
         'the next part of a long view; in the Episode that reads pages, a read_on through what is already '
         'known that kept nothing. Not marked, though each brings no credit: a go whose answer the check '
         "refused (their code: 'A refused answer is a go the run spent: it counts, so a run whose every "
         "answer is refused still ends by its own stop rule'); a go refused by a firewall, which refuses the "
         'same text however often it is sent; a go whose view is down to one character and can be cut no '
         'more; a go that read a part of a page and kept nothing from it. Nor is a go marked that also made '
         'something: the thinking child leaves the mark off a read_on or a cut when it made its outlines '
         "earlier in that go, and the page reader's read_on that kept something is unmarked ('A go that kept "
         "something did something'). The line runs between a go that could have found or made something and "
         'a go that only put the next try in place.\n'
         '\n'
         'Two things follow from the code, and a designer keeps to both. First, a run whose every go is '
         'marked is never fitted (each fit returns fitted False with no observation), and the runner asks '
         'should_stop only once fit says fitted, so such a run is never ended by its rule. In the example '
         'every kind of marked go leads to one that counts: read_on is offered only while a later part '
         'remains, and cutting ends when halves returns None (a text under two characters), where the go is '
         'said as refused and counts. Mark only a kind of go that cannot follow itself without end. Second, '
         'credit is read only from the goes left: credit_before of the first and credit_after of each. A '
         "rise on a marked go is read as part of the next unmarked go's change, and a rise on marked goes "
         'before the first unmarked one is read as where the run started, not as gain. Mark only goes on '
         "which credit does not move; the example's go that hands in a report and has it judged, where "
         'credit moves, is never marked.\n'
         '\n'
         "A fit of one's own is written the same way. accumulation_yield and estimate_bounded_credit_yield "
         'take every value they are handed as an observation and have no mark for a go that is none, so a '
         'yield_estimator.py that calls either builds its history from observations(record). Written in as '
         'goes that earned nothing, goes of preparation before the first earning go sink the fitted rate for '
         'good: the expectation can fall under the bar while the product that finishes the goal is still to '
         'be made, and the Episode is stopped short of it.\n'
         '\n'
         'observations holds no number; any true value of the key marks a go, a false one (False, 0) leaves '
         'the go counted, and a go whose outcome is missing or is not a mapping is never left out.',
 'shows': 'from function_library.yield_estimators.accumulation import accumulation_yield\n'
          'from function_library.yield_estimators.stop_rules import observations\n'
          '\n'
          'def go(before, after, outcome):\n'
          '    return {"credit_before": before, "credit_after": after, "seconds": 5.0, "outcome": outcome}\n'
          '\n'
          'record = [go(0.0, 0.0, {"nothing_done": True, "read_on": {}})] * 3 + [go(0.0, 0.0, {"rejected": '
          '{}}), go(0.0, 1.0, {}), go(1.0, 1.0, {})]\n'
          'kept = observations(record)\n'
          'assert kept == record[3:]\n'
          'credits = [kept[0]["credit_before"], *(entry["credit_after"] for entry in kept)]\n'
          'assert accumulation_yield(credits, initial_expectation=1.0, score_resolution=0.4).outcome == '
          '"continue"\n'
          '# The same record with the three marked goes written in as goes that earned nothing stops.\n'
          'padded = [record[0]["credit_before"], *(entry["credit_after"] for entry in record)]\n'
          'assert accumulation_yield(padded, initial_expectation=1.0, score_resolution=0.4).outcome == '
          '"saturated"\n',
 'runs': 'python',
 'seen_in': (('yield_estimators/stop_rules.py',
              "observations and NOTHING_DONE; the module docstring's reading of the record; _completion_fit "
              "and open_search's fit call observations first and return fitted False when nothing is left; "
              '_credits reads credit_before of the first go left and credit_after of each'),
             ('episodes/answer_question/task.py',
              'go: nothing_done on a cut after RequestRefused and on a read_on; no mark on '
              'RefusedByFirewall, on a view that halves cannot cut, on a Rejection, or on the go that hands '
              'a report in'),
             ('episodes/answer_question/think/task.py',
              "go: the mark only when the go made no outlines ({} if 'outlines' in outcome else "
              "{'nothing_done': True}), on a cut and on a read_on"),
             ('episodes/answer_question/find/task.py',
              'go: nothing_done on a split or cut after RequestRefused and on a read_on with no page part '
              'shown that kept nothing; a part of a page read, kept from or not, is unmarked'),
             ('yield_estimators/accumulation.py',
              'accumulation_yield: every score after the first is an observation and adds one to the '
              'exposure the gain is spread over (with outstanding_history, what was on offer before it), so '
              'an entry with no gain pulls the expectation down for the rest of the run; it cannot tell a go '
              'that could not earn from one that earned nothing, so its caller leaves such goes out'),
             ('yield_estimators/completion.py',
              'estimate_bounded_credit_yield: one observation per mark handed, with no mark for a go that is '
              'none'),
             ('yield_estimators/yield_control.py',
              'ForecastYieldController: the same idea in the forecast controller, where a pending unit (a '
              'launch a later unit collects) teaches its kind nothing')),
 'leads_to': (('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               "What a go returns when the model's answer is refused, and why it counts as a go spent."),
              ('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               'How a go tells a request too long, a firewall refusal and a refused answer apart, and what '
               'each returns: only the cut after a request too long comes back nothing_done.'),
              ('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'How read_on is offered only while a later part remains, so a series of marked goes always '
               'ends.'),
              ('yield_estimators/lessons/stop_rules/spans/a_go_counts_for_its_real_time.py',
               'How the goes that are left weigh by their real time when the task names a time limit.'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               'The same idea in the forecast controller: a pending unit, a launch a later unit collects, '
               'teaches its kind nothing.'))}
