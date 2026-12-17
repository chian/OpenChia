LESSON = {'topic': 'The run manifest: its issue list must say exactly what its files and exit code show, no more and no less',
 'use_when': 'a record of a finished native run is to be accepted or stored and must be trusted to describe the run '
             'it came from, with every problem named and no problem invented',
 'files': ('task.py',),
 'says': 'validate_iqtree_native_manifest(value) takes exactly version ("iqtree_phylogeny_native_manifest"), '
         'request, argv, returncode, files and issues, and checks the declared byte relationships and not that the '
         'run happened. The argv must equal the one the request gives. Each file row is exactly role, relative_path, '
         "format, sha256 and size_bytes, a role appears once, in the order of the driver's list, with its fixed name "
         'under the native directory. The issue list must hold only known codes, each once, and each issue must be '
         'true of the manifest and each true condition must be listed: native_nonzero_exit if and only if the return '
         'code is not 0; a required file unavailable if and only if its role is absent (input, '
         'maximum_likelihood_tree, bootstrap_consensus_tree, report, log, stdout and stderr are required; the '
         'splits, initial tree, distance matrix and checkpoint are kept when they exist and not reported when they '
         'do not); a tree empty if and only if it is present with size 0; staged_input_changed if and only if the '
         'input file kept is not the file the request named. So a failed run is a valid manifest that names its '
         'failure, and a manifest that hides or invents one is refused. software_changed_after_execution is accepted '
         'as a listed code but not cross-checked here, because the check needs the program on disk.'}
