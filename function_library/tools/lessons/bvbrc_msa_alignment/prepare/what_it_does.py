LESSON = {'files': ('task.py',),
 'says': 'prepare(ctx, request, commission) plans the references (_plan: from the held search and the candidates '
         "sorted), reads the target's sequence, stores the target as FASTA named target (sequences.fasta) and the "
         'feature group (group.json) as artifacts, and gives back the job (application MSA, aligner Muscle, '
         'protein), the inputs to hand the service, the job facts {sequences, residues, longest} the duration curve '
         "reads, and the identity {query_ref, search_ref, candidates sorted}. The plan is a function of the job's "
         'identity and not of the order the commission names the candidates in, so a job parked and later resumed '
         'from a commission built from the identity plans exactly the job that was launched, and the group file it '
         "names is the one staged. No hit's sequence is fetched: the service reads them, and the extract checks each "
         "aligned row against the hit's md5.",
 'topic': 'the job of one launch: the feature group and the target as input files, the job facts and the identity',
 'use_when': 'binding an application service so that a launch stages its inputs, states the size of the job and '
             'keeps the identity of what was asked'}
