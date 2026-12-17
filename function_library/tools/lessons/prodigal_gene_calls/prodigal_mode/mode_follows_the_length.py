LESSON = {'topic': "The finder's mode is fixed by the length of the sequence, not chosen",
 'use_when': 'a gene finder can either train on the sequence itself or use pre-trained models and the mode must '
             'follow from how much sequence there is',
 'files': ('task.py',),
 'says': "prodigal_mode(length) gives 'single' (the finder is trained on the sequence itself) from "
         "MIN_TRAINING_LETTERS letters and 'meta' (pre-trained models) below. The threshold is the finder's own "
         'minimum for training on one sequence (pyrodigal.MIN_SINGLE_GENOME, 20,000 letters; training below it '
         'raises an error), read from the package, so it is a tool limit and takes no decision from an Episode: the '
         'model chooses the code, and the mode follows.'}
