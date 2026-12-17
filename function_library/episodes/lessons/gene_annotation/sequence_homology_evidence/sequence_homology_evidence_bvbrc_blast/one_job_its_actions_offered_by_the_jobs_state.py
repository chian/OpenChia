LESSON = {'topic': 'One outside job carried by five fixed actions, each go offering only what the state of the job '
          'allows, with the launch gated on an estimate and every answer a filled form that code checks and '
          'runs',
 'use_when': 'an Episode carries one job at an outside service through a known short sequence of steps '
             '(estimate, submit, check, fetch), and the model should fill the values of each step rather '
             'than write requests or choose among many options',
 'files': ('task.py', 'goal.py'),
 'says': 'Each go the model answers with one action as JSON, and its schema offers only what the state of '
         'the job allows: with no estimate it can only estimate; with an estimate held it may estimate again '
         'or launch; a launched job can only be monitored; a finished job can only be extracted; a failure '
         "can only be fixed. The state is read by code from the Episode's own unit rows (episode_state), so "
         'the only real choice between actions is estimate again or launch; everywhere else the model '
         'chooses the values of the one action: the expected seconds and their basis, the revised seconds '
         'still expected at a status request, the failure code and field a fix names. The launch is offered '
         'only once an estimate is held, because the launch records that expectation on the ledger of '
         'earlier jobs and the first status that shows the end resolves it, so the system learns how long '
         'such jobs take; a job launched without one would teach it nothing. Until a failure the program, '
         "database and resource of an estimate and a launch are pinned to the commission's: what is searched "
         "is the parent's choice. Code runs each answer as given, by one library function per action; an "
         "answer that names what does not exist (a program that does not take the query's molecule, a "
         'database that does not hold what the program searches, a resource that is not of the service, a '
         'handoff not held) is sent back to the same model to be given again in a valid form, a fix of the '
         "answer and not a judgement of the choice. A fault after that is the environment's: it is returned "
         "once as failed with a code of a fixed vocabulary and is not retried by code (the service's refusal "
         'of a status request asked too soon is the one retryable failure). After a failure the model names '
         'the failure code and the request field it will change (here program, database or resource), a new '
         'estimate is required, and the launch that follows may differ in that field. A fix runs nothing and '
         "earns nothing. The monitor's wait is not the model's: code waits the spacing the service requires "
         "since the last contact (the resource's own spacing between contacts and between status requests, "
         'plus a one-second margin) and asks once. No action ends the Episode; its stop rule does. This '
         'shape answers a job whose steps are fixed calls that can be made deterministically from a filled '
         'form: the model fills it, a function checks it and either returns what to fix or runs the job. '
         'Where the next step is a judgement among many open options, the actions are not a sequence and '
         'this shape does not fit.',
 'leads_to': (('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'how an answer that names what does not exist is sent back for repair without the choice '
               'being judged, and why that is no gate'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/durations_learned_by_kind_and_waits_set_by_the_model.py',
               'the same job adjusted so the model chooses each status wait itself, up to 1,800 seconds, '
               "shown the service's spacing as a fact that code does not hold it to, and a request refused "
               'as too soon kept as a retryable failure with the job still launched'),
              ('tools/lessons/bvbrc_job_child/JobApplication/JobApplication.py',
               'how a job at another application of the service gets these five actions by binding only its '
               'request, its preparation and the reading of its result'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/one_choice_a_go_offered_from_what_is_held.py',
               'the shape for the other circumstance, where each go is a judgement among many tools and '
               'children offered as their inputs are held'))}
