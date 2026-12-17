LESSON = {'topic': 'Running IQ-TREE once over an exact file, keeping every native file and naming failure instead of falling '
          'back',
 'use_when': 'a phylogeny must be inferred by the actual program from a stored aligned file, with the run itself a '
             'record whose files are kept as the program wrote them whether it succeeded or not',
 'files': ('task.py',),
 'says': 'run_iqtree_native(request, output_directory=) validates the request, checks that the pinned software is on '
         'disk with the pinned hash and size and is executable, and makes a new directory "iqtree-phylogeny-native" '
         'in the output directory (one attempt each: if it exists the call raises '
         'iqtree_phylogeny_native_attempt_exists). It copies the input into it as input.fasta and refuses when the '
         'bytes read are not the file the request named, runs the program with no shell, no standard input, its own '
         'temporary and cache directories, and thread and locale set in the environment, and waits. Afterwards it '
         'checks the software again, then pins each native file (sha256 and size, made read-only), and returns the '
         'manifest, which is validated before it is given back. A non-zero exit, a changed input, a changed program, '
         'a missing required file or an empty tree does not raise: it is listed among the issues and the files are '
         'kept, and there is no second try and no other inference tried in its place. Only a request that cannot '
         'start raises (software identity conflict, input identity conflict, the program could not be spawned). The '
         'caller reads the issues and the files and decides what the result is worth; the run waits with no time '
         'limit of its own, so a limit belongs to whoever starts it. The file modes 0o700 for the directory and '
         '0o444 for the kept files are protection of the kept bytes and decide nothing for an Episode.'}
