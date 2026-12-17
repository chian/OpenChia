LESSON = {'topic': 'The native request: one exact aligned FASTA file by content, the pinned software and the fixed-method '
          'parameters',
 'use_when': 'something outside the run must hand a phylogeny inference its input by content identity, so that the '
             'same request always means the same bytes and the same method',
 'files': ('task.py',),
 'says': 'validate_iqtree_native_request(value) takes exactly version ("iqtree_phylogeny_native_request"), input, '
         'software and parameters, and gives back a copy with the software and parameters validated. input is '
         'exactly path (absolute), file and source_ref. file is exactly artifact_ref, sha256, size_bytes and format, '
         'and artifact_ref must equal "artifact_" plus the sha256, so the file is named by its content; format is '
         '"fasta" or "aligned_fasta". source_ref is None or "source_" plus 24 to 64 hex characters. The driver '
         'neither aligns the sequences nor chooses a different inference: whoever builds the request has already '
         'chosen the route (a supplied alignment or an explicit alignment step before this one) and this request '
         'carries the aligned file of either route. It checks the shape only and does not read the file.'}
