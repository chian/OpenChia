LESSON = {'topic': "filled_form: the Episode's model fills a JSON form that code then reads, and is asked again until "
          'it fits',
 'use_when': 'a message to a child or a parent, or a form that credit or a grader reads, holds choices of '
             'the sending Episode that only its model can make, and the receiving code must read the fields '
             'programmatically',
 'files': ('messages/msg_to_child.py', 'messages/final_to_parent.py', 'credit.py'),
 'says': "filled_form(use, instructions, context, schema, problems) asks the running Episode's model to fill "
         'schema from instructions and context, and returns the filled form once it fits schema and '
         'problems(form) gives no rows. A model converts what the sender knows into a JSON form that the '
         "receiver's code uses programmatically; this holds for almost every message. Checking the form is "
         'code, but fixing it takes a model call, so the fix is made here, by the sender, before the form is '
         'handed over: the receiving code only reads. A form that does not fit goes back to the same model '
         'with FORM_FIX_INSTRUCTIONS, shown the question it was first asked (asked), every form it gave so '
         'far, the latest last, and the rows of what is invalid, and told to give the same content in a '
         'valid form.\n'
         '\n'
         "Fill by code what code can settle, and ask the model only for the sender's choices. In this "
         "library a commission's fields with one possible value are filled by code and the others by the "
         "model; the root's model names which of the candidate organisms it holds a child is told of, and "
         "code copies their rows; a reading Episode's credit.py has its model fill the grader's input form "
         'from the text it read, the filled form is held as a record, and code computes the credit from what '
         'the held forms state. Give the form with every property required. problems takes rows as missing '
         'makes them, for a form that fits but names what does not exist or cannot be (a search that is not '
         'held, a candidate not admitted from it); it never judges whether what was chosen is good.\n'
         '\n'
         "use names the call in the configuration's routing ('message_to_child', 'credit_assignment'). An "
         'identical request is answered once per Episode, so a message or credit function that the system '
         'computes again and again asks the model once. It holds no fixed number and asks until the form '
         "fits. It runs only inside an Episode's code: outside it, episode_model() raises LookupError. Use "
         "valid_answer instead for a decision's answer, which the system has already asked for.",
 'leads_to': (('model_exchange/lessons/validity_fix/missing/a_name_that_does_not_exist.py',
               'how to write the rows of the problems function for a form that fits but names what does not '
               'exist, with the names the model may choose from'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               "the same fix for a decision's answer the system already asked for, and why a repair of form "
               'never judges the choice'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/who_writes_a_commission_and_what_travels_by_reference.py',
               "filled_form at work in a message to a child: which fields code fills, which the parent's "
               'model fills, and how code builds the assignment around them'),
              ('literature/lessons/literature_leaf_extraction/answer_schema/the_form_a_model_fills_for_a_kind_is_that_kinds_grader_input.py',
               "the form a reading Episode's credit has its model fill, derived field by field from the "
               "grader's input so the filled form is exactly what the grader reads"))}
