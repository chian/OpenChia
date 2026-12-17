LESSON = {'topic': 'Which model sources are still worth trying',
 'use_when': 'an Episode that may obtain a model of its target from several sources and must not be offered one it '
             'cannot or already did try',
 'files': ('task.py',),
 'says': 'sources_offered(binding, rows, model_held=, sequence=) gives the model sources get_model offers: none while '
         'a model is held, none for an application with no model sources, and none for a sequence with letters outside '
         'the standard amino acids. Otherwise each source of the binding not tried by an earlier get_model unit '
         '(whatever its outcome, so a not_found answer is not asked again) is offered, and esmfold only for a sequence '
         'of at most ESMFOLD_MAX_LENGTH residues. That length (400, in target_model_sources) is the longest sequence '
         'the code sends to the ESMFold service, a limit on what the service is asked to take, not a choice an Episode '
         "makes. Use the empty answer to leave get_model out of the model's choices."}
