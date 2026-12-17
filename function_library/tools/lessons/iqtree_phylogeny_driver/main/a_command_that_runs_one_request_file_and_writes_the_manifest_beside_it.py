LESSON = {'topic': 'Running one native IQ-TREE request from files as a separate process, with the manifest written beside the '
          'request',
 'use_when': 'the inference must be run by a separate process started from a request file, with the result left as '
             'one immutable file next to the request for the caller to read',
 'files': ('task.py',),
 'says': 'main(argv) is the command-line entry: python iqtree_phylogeny_driver.py REQUEST RESULT, both absolute '
         'paths. REQUEST is a JSON file holding exactly operation ("protein_phylogeny_iqtree_native") and arguments, '
         'and arguments holds exactly request. RESULT must be a new file in the same directory as REQUEST, not named '
         'like the native directory and not already present or a link. It runs run_iqtree_native with that directory '
         'as the output directory and writes the manifest as one line of sorted, compact JSON, written once and not '
         'changed after, and returns 0. It returns 0 also when IQ-TREE itself failed, because that is a manifest '
         "naming its issues; only an invalid request file or result path raises (a ValueError of the driver's "
         'codes). Read the manifest, not the exit status, to learn how the run went.'}
