LESSON = {'topic': 'The instructions the job child is given, with no recommendation',
 'use_when': 'running one job on a remote web service from an Episode that estimates, launches, waits and fetches, '
             'possibly across several visits: writing the instruction text of an Episode that runs one service job, '
             'stating what each action means and what is enforced',
 'files': ('goal.py', 'messages/msg_to_child.py'),
 'says': "common_instructions(what, result) gives the instruction text: what the commission's until means (launched: "
         'the Episode ends the moment the launch completes and a later commission resumes the job; extracted: the job '
         'is followed to its graded result, and a resumed commission can only monitor and extract), that the model '
         'answers with one action as JSON while code runs the job, what each action means, the states, and what earns '
         "bounded credit. 'what' is one sentence of the work and 'result' what the graded result means here. It states "
         'facts and meanings and recommends no action; the choice of the next action stays with the model, and the '
         'text says plainly that the model cannot end the Episode.'}
