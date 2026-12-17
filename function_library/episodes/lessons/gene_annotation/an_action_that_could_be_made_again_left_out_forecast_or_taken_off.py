LESSON = {'topic': 'What to do with an action that could be made again: leave it out once done when the same inputs can only '
          'give the same result, keep it on offer under a forecast when it can be made differently, and take it '
          'off by code only as a last resort when runs have shown the model cannot leave it alone',
 'use_when': 'building the options an Episode\'s model chooses from each go; deciding whether a step already taken '
             'stays on offer, is priced, or is removed; choosing the forecast or stop for a tool that can be run '
             'again with other inputs or settings; a model that keeps choosing the same step over and over',
 'files': ('task.py', 'credit.py', 'yield_estimator.py', 'messages/internal_summary.py'),
 'says': 'Ask one thing of every action an Episode can take: what could making it again bring? The answer is known '
         'before anything is run, from what kind of action it is, and it decides how the action is offered.\n'
         '1. Nothing: the same inputs can only give the same result. A part of a paper already read, a setting '
         'from a list already tried, a classifier already run on this sequence. Such an action is an item of a '
         'list. Work down the list, and leave a done item out of the options: there is no point in doing one '
         'action twice. Leaving it out takes no decision from the Episode, because there is nothing in it to '
         'decide or to learn.\n'
         '2. Something, because the action can be made differently: a tool whose inputs or settings the Episode '
         'can change. Then it stays on offer, and a forecast of what the next try will bring guides the choice '
         'and the stop. Which forecast fits is also known beforehand, from how the action earns.\n'
         '   a. Each try made differently can find something new. Searching again with a different strategy is '
         'the plain case: try and try again, and each try may add. Its gains accumulate, so forecast the next '
         'try from what the tries so far have been bringing, and stop when that falls below what a try is '
         'worth.\n'
         '   b. The first run brings most of what there is, and a changed setting may improve it a little. '
         'Calling features on a genome with a gene finder is the plain case: one run gives the calls, and '
         'another setting gives somewhat more or less accurate ones. Forecast a large gain for the first run '
         'and a small, bounded one for each variation after it: work out the most the next run could add from '
         'what is already held, so a variation is priced by what is left to gain and an exact repeat of a run '
         'already made prices to nothing.\n'
         '   Under either forecast the action is never refused. The model may still choose it; the forecast '
         'says what it is worth, and the stop reads the same forecast.\n'
         '3. A last resort, never built in advance. Sometimes runs show that a model is so drawn to one action '
         'that it takes it again and again whatever it is shown, even when the forecast says it is worth '
         'nothing. The Episode idea rests on choice and learning, and here the model has shown it does not '
         'learn this one thing. Only then, take the option off by code at the point where it stops being worth '
         'taking (for instance once it has run). Be clear about what this is: a fixed rule standing in for a '
         'decision, which the design otherwise never allows, admitted because the decision is not in fact '
         'being made. In practice the action has become a list item. Do it only on the evidence of runs, for '
         'the one action that showed it, and say in the code that it is this case, so that a later reader does '
         'not take it for the rule.\n'
         'How to tell 1 from 2 when unsure: could a second run with exactly the same inputs reasonably come out '
         'differently, or can the inputs be changed in a way that matters? If neither, it is a list item. If '
         'the inputs can be changed, it is 2, and the only question left is whether its gains keep coming (a) '
         'or come mostly at once (b).',
 'seen_in': (('episodes/gene_annotation/organism_identification/task.py',
              'case 1: the options are built each go from the runs not yet made; a classifier already run on a '
              'held sequence is left out'),
             ('episodes/gene_annotation/task.py',
              'case 1: choices lists a head on each item only while that head has still to be sent on it or has '
              'something left it could earn'),
             ('episodes/gene_annotation/experimental_activity_evidence/yield_estimator.py',
              'case 2a: rounds of searching the literature, each made differently, under an accumulation '
              'controller'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'case 2b: max_potential works out the most each run could still add from what is held; a run '
              'already made is not among the open ones and prices to nothing'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'case 2b: every run stays among the options whatever its forecast')),
 'leads_to': (('episodes/lessons/gene_annotation/which_stop_rule_fits_which_episode.py',
               'case 2 in full: which forecast and stop fit which way of earning'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_proved_most_possible_gain_for_every_step.py',
               'case 2b in full: proving the most a step can add, so that a repeat prices to nothing'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'how the options are built and why nothing is refused'),
              ('episodes/lessons/gene_annotation/fixed_numbers_and_why_they_pass.py',
               'case 3 is the one admitted exception to this: a fixed rule that takes a decision'),
              ('episodes/lessons/gene_annotation/build_each_part_for_the_decision_it_serves.py',
               'where this sits among the steps of building an Episode'))}
