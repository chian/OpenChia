LESSON = {'topic': "The stopping rule of a job Episode: continue until the commission's target is reached",
 'use_when': 'ending a job Episode by credit against a finite target, with the cost of continuing set from the '
             "commission's smallest unit",
 'files': ('yield_estimator.py',),
 'says': 'completion_controller(name, initial_credit, settings, parent_input) gives a CompletionYieldController '
         "whose target is the commission's and whose cost of continuing is settings['cost'] times the smallest "
         "credit unit of the commission, with settings['parameters'] as the formula's parameters. The multiple in "
         "settings['cost'] is a setting tuned for the case, and it passes because it is a tuning and not a choice "
         'taken from the Episode. Use it where there is a finite target (a job has four obtainable steps); an '
         'open-ended search uses another controller.'}
