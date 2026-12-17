LESSON = {'topic': 'The model cannot be reached: ModelUnavailable is not an answer',
 'use_when': 'a go asks the model and must know what to do when the model cannot be reached, as against an '
             'answer that was refused',
 'files': ('task.py',),
 'says': 'ModelUnavailable is raised by ask_model when the model could not be reached. It is a RuntimeError, '
         'not a ValueError, so it is not a Rejection and not a RequestRefused: it says nothing of the '
         "Episode's answer or request. Do not catch it to ask again by reflex; a model out of reach stops "
         "the run, where a Rejection or a RequestRefused is the asking Episode's own doing and is told to "
         'its parent. It is not an answer, so never treat it as one.',
 'leads_to': (('model_asking/lessons/model_asking/RequestRefused/three_refusals_in_a_go_that_shows_a_long_view.py',
               "which failures ask_model raises as refusals and which as a model out of reach (the service's "
               'own 403 among these), and what a go returns for each refusal it catches'),
              ('model_asking/lessons/model_asking/ModelUnavailable/a_judgement_says_it_as_a_failure.py',
               'the one place the library catches it: the judging of a handed-in file says it as a failure '
               'and leaves that judgement undone'))}
