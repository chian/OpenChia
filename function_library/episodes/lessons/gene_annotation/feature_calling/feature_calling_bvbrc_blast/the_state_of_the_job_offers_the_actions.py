LESSON = {'topic': "Each go the state of the job, read by code from the Episode's own units, decides which actions "
          'the schema offers; the model fills the values, code makes the unit as given, and an answer that '
          'cannot run is asked for again',
 'use_when': 'an Episode drives one job through a fixed order of steps (estimate, submit, check, fetch, '
             'repair) and the model should choose values within each step, not write requests or pick among '
             'steps that cannot run',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': "The state is walked from the Episode's own units in order (and, on a resumed commission, from the "
         'passed-back records): no_estimate offers estimate; estimated offers estimate again or launch; '
         'launched offers monitor; finished offers extract; failed offers fix. So the one real choice '
         'between actions is to estimate again or to launch; elsewhere the model chooses values: the '
         'expected seconds and their basis, how long to wait before a status request, the seconds it still '
         'expects, the failure code and field a fix names. A launch is offered only once an estimate is '
         'held, so that before anything is launched an expectation of it is made and kept to learn from. A '
         'fix runs nothing and names only the resource: which database is searched with which program is the '
         "parent's choice, and a fix that changed it would leave the parent holding a search it did not "
         'commission; after a fix the model estimates and launches again, and is told to use another '
         'resource, or to let the failure stand when there is none. The model is told to use the '
         "commission's program, database and resource; code checks only that the answer can be made into a "
         'command (the program takes the searched letters, the database holds what the program searches, the '
         'resource is a bound service of the kind, the handoff named is the one held), and when it cannot, '
         'the same model is shown its answer and what is invalid and asked for the same command in a valid '
         'form: a repair of the answer, never a refusal of the choice. A unit that fails after that is the '
         "environment's, recorded once as failed with a code of a fixed vocabulary and not retried by code; "
         "the service's refusal of a status request asked too soon is the one retryable failure, and the "
         'state stays launched. No action says done.',
 'leads_to': (('tools/lessons/bvbrc_blast_search/episode_state/what_it_gives_and_when.py',
               'the order in which the state is read from the unit rows (extracted first, then failed, '
               'finished, launched, estimated), and that a status request whose failure can be retried '
               'leaves it as it was'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'how an answer that cannot become a command is asked for again, and why that repair never '
               'judges the choice'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the whole design this offer is one case of: what goes on the list each go, how a repeat is '
               'priced, and how the stop reads the same offer'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/durations_learned_by_kind_and_waits_set_by_the_model.py',
               'where the values the model fills come from: the estimate the ledger gives and the wait it '
               "sizes against the service's spacing"))}
