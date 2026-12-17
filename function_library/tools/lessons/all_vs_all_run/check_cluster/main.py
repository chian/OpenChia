LESSON = {'topic': 'The one check of a cluster call, including whether the chosen contrast means anything on this matrix',
 'use_when': "validating a model's tuning choices (a parameter from a fixed set, an option that may be meaningless "
             'on the data in hand) before a clustering job is run',
 'files': ('task.py',),
 'says': 'check_cluster(call, *, reader, ids, resources, mcl_directory) returns the problems of the call, an empty '
         'list when it can run: resource not bound or not local; matrix_ref not a held sequence_similarity_matrix '
         'product; inflation not one of INFLATIONS and contrast not one of CONTRASTS (each of these problems carries '
         'choose_from, the allowed values); contrast_undefined_on_this_matrix when the contrast has no meaning on '
         'this matrix (rescale, for one, needs ratios below 1); mcl not executable. The meaning of the contrast is '
         'judged on the matrix itself: the score-ratio graph of the held matrix is built and asked '
         'contrast_undefined, and only when the matrix is held and the contrast is one of the allowed. ids are the '
         "set's ids in file order. The allowed sets are the model's tuning space: inside them every choice is the "
         "model's, and the check only refuses a value outside them or one that cannot be computed. Use it for a tool "
         'whose model-chosen setting has an allowed set and some members of it can be empty of meaning on particular '
         'data.'}
