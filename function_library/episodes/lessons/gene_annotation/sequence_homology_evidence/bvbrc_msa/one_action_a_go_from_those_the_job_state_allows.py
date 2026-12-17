LESSON = {'topic': 'One long outside job carried as five defined actions; each go the model picks one, and the '
          "answer's schema offers only the actions the job's state allows",
 'use_when': 'an Episode carries one long job at an outside service that is launched, waited on and fetched '
             'later, and the model should route between a few defined steps (estimate, launch, fix, monitor, '
             'extract) rather than write requests or choose when it is done',
 'files': ('task.py', 'goal.py', 'episode.py'),
 'says': 'The Episode does one job of an outside service, and its work is made controlled: five defined '
         'actions, each one unit run by one library function, and the model is only the router. Each go it '
         'answers with one action as JSON, and the schema of that answer is built from the state the held '
         'units give (no_estimate, estimated, launched, finished, failed, extracted): estimate while nothing '
         'is launched, estimate or launch once an estimate is held, monitor while the job runs, extract once '
         'a status shows it finished, fix after a failure. So the launch is gated on an estimate by what is '
         'offered, and nothing else needs to refuse it; offered_actions reads the same schema. Until a '
         "failure, the launch's one request field (the resource) can only be the commission's. The model "
         'writes no request: code builds the job, chooses its inputs, waits the spacing the service requires '
         'before a status request, and fetches and grades the result. An answer that cannot be made into a '
         'command (a resource that is not a bound service of the right kind, a handoff that is not the held '
         "job's) is asked again with what is wrong (valid_answer): a repair of a bad answer, not a gate on a "
         'choice. No action ends the Episode; with the job extracted the schema offers nothing and the stop '
         'rule has already ended it. The circumstance is a service that makes you wait: a call that answers '
         'at once runs and blocks inside one tool, while a job with a wait is handed off and then monitored, '
         'and the repeated monitors, a fix and a relaunch are the controlled iterations that make it an '
         'Episode rather than a tool. The fix records the failure code and the request field it names, runs '
         'nothing and earns nothing; here the only request field is the resource, and a new estimate and '
         'launch follow it.',
 'leads_to': (('tools/lessons/bvbrc_job_child/JobApplication/JobApplication.py',
               'how one application service is bound to the shared five actions, and which parts an '
               'application supplies itself'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'the repair of an answer that cannot be made into a command, in full, and why it judges no '
               'choice'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'where the line falls between a tool called in a go and work put in a child Episode, with a '
               'service that answers at once as the other case'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/bvbrc_msa/what_the_model_is_shown_and_what_code_decides_for_it.py',
               'what the model that routes between the actions is shown each go, and which timing choices '
               'code keeps'))}
