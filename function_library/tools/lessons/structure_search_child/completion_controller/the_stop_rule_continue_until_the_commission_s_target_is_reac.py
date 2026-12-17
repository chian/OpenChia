LESSON = {'topic': "The stop rule: continue until the commission's target is reached",
 'use_when': 'ending an Episode whose work has a finite target of credit, by the yield controller and not by the model',
 'files': ('yield_estimator.py',),
 'says': 'completion_controller(name, initial_credit, settings, parent_input) builds a CompletionYieldController whose '
         "target is the commission's target (read_common) and whose cost is settings['cost'] times the smallest credit "
         "unit of the commission, with the tunable parameters in settings['parameters']. A completion rule fits a "
         'finite target, here the units the job can obtain. Because the controller alone ends the Episode, a few '
         'actions that earn nothing, when the target cannot be reached, end it.'}
