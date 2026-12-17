LESSON = {'topic': 'The IQ-TREE command line: amino-acid LG with 1000 ultrafast bootstrap replicates, thread count and seed '
          'chosen by the request',
 'use_when': 'the command that a phylogeny inference will run must be known from the request alone, for a manifest '
             'to check or a reader to see exactly what ran',
 'files': ('task.py',),
 'says': 'iqtree_native_argv(request) validates the request and gives the program path followed by "-s input.fasta '
         '-st AA -m LG -bb 1000 -nt <threads> -seed <seed> -pre result": amino-acid data, the LG model and 1000 '
         'ultrafast bootstrap replicates are written into the command, so the argument list is a function of the '
         'request and nothing else, and the manifest of a run carries it and can be checked against the request. '
         "-nt, -seed and -st AA are given explicitly (the docstring cites the tool's command reference) so that the "
         'thread count, the seed and the data type never depend on a default of the program. The input is always '
         'called input.fasta and the outputs always begin result, in the directory the program runs in.',
 'shows': 'from function_library.tools.iqtree_phylogeny_driver import iqtree_native_argv\n'
          'sha = "b" * 64\n'
          'request = {"version": "iqtree_phylogeny_native_request",\n'
          '           "input": {"path": "/data/aln.fasta", "source_ref": None,\n'
          '                     "file": {"artifact_ref": "artifact_" + sha, "sha256": sha, "size_bytes": 5, '
          '"format": "aligned_fasta"}},\n'
          '           "software": {"path": "/opt/iqtree", "sha256": "a" * 64, "size_bytes": 10},\n'
          '           "parameters": {"model": "LG", "bootstrap_replicates": 1000, "threads": 2, "seed": 3}}\n'
          'argv = iqtree_native_argv(request)\n'
          'assert argv[0] == "/opt/iqtree" and argv[argv.index("-m") + 1] == "LG"\n'
          'assert argv[argv.index("-bb") + 1] == "1000" and argv[argv.index("-nt") + 1] == "2"',
 'runs': 'python'}
