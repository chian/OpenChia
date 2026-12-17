LESSON = {'topic': 'Naming a thing by the hash of one fixed form of what identifies it, so the same operands give the '
          'same name, and pinning a program or a data file by its digest checked again before each use',
 'use_when': 'giving identifiers to jobs, requests, receipts, samples, plans or files that a replayed call, '
             'a restarted run or another process must find again; deciding what goes into an identity and '
             'what is left out; making sure a job runs on exactly the program and data it was ordered with',
 'files': ('task.py',),
 'with': ('digest', 'normalize_query_fasta', 'FileAsset'),
 'says': 'A thing is named from what identifies it, written first in one fixed form and then hashed: the '
         'same operands always give the same name, and different operands can never reach the same record. '
         'Three steps make it work, and each shows in this file.\n'
         '\n'
         'FIRST, REDUCE THE OPERAND TO ONE FORM. normalize_query_fasta reads exactly one FASTA record (more '
         "or fewer raise), refuses an empty sequence (empty_homology_query), and returns '>query' and the "
         'upper-cased sequence on one line. The header is thrown away and the case made one, so the same '
         'residues under another name or in lower case are the same query. Its docstring says the one '
         "normalised query is shared by the ordering of a job and by the construction of the job's class of "
         'timing, so the identity of a job and the forecast of its cost are made from the same bytes. A '
         'record is reduced the same way by canonical (JSON with keys sorted, no spaces, NaN and infinity '
         'refused), so the order its keys were built in changes nothing.\n'
         '\n'
         'THEN HASH IT, WITH THE KIND IN FRONT. ref(kind, value) is the kind, an underscore and the first 24 '
         'hex digits of the sha256 of canonical(value). A job is named from its registry, the operation key, '
         'the query reference, the normalised query, the CPU count and, when modes are on offer, the mode; a '
         'handoff receipt from the handoff; a monitoring sample from the handoff and its operation key. So '
         'asking again with the same operands reaches the same record, which is what makes order, '
         'check_handoff and sample safe to repeat. What goes into the hash is what the record is meant to be '
         "the same for: the operation key is in the job's name, so the name stands for one launch, and the "
         'same query launched under another key is another job. The registry itself is the one thing not '
         'named by content: it gets a fresh random reference when it is created, so two registries with the '
         'same configuration are still two places, and the jobs named inside one carry its reference. '
         'Twenty-four digits is the length of a name; no decision of an Episode turns on it.\n'
         '\n'
         'A FILE IS NAMED BY ITS BYTES, AND THE NAME IS CHECKED AGAIN BEFORE EACH USE. FileAsset is a '
         'resolved path with a sha256 of 64 lowercase hex digits, refused without one '
         '(file_asset_digest_required); the registry keeps the executable and the reference database this '
         'way. digest(path) reads a file in 1 MiB pieces and returns its sha256; the piece size is a memory '
         'trade and decides nothing. The digest is checked again at each step that depends on the file: the '
         'executable when a launch is configured (configured_executable_unavailable_or_changed), the private '
         'copy of the database after it is made (reference_database_bytes_changed), and the program, the '
         'database copy and the query text all together just before submission '
         '(prepared_job_dependency_changed). So nothing runs on bytes other than those ordered, and a file '
         'changed between the order and the run is found before anything starts. The same digests name the '
         "program and the database inside a run's class of timing, so two runs share timing statistics only "
         'when they ran the same bytes.\n'
         '\n'
         'THE SAME IDEA ELSEWHERE, WITH WHAT WAS ADJUSTED. The scheduler planning code names a plan, a '
         'manifest and the readings of outside sources by the full sha256 of their canonical text, and the '
         "program that carries out an allocation recomputes the manifest's hash before it starts and refuses "
         'a changed one. The control records of the fluorescence jobs use a byte form that writes non-ASCII '
         'letters as themselves, compare two records by that form (same), so key order never matters while 1 '
         'and 1.0 differ, and name a file artifact_<sha256> of its bytes; a digest is compared only with one '
         'made by the same form. The preparation of a sequence database names each program it will run by '
         "the sha256 of the file found in the resource's own directory and records it in the plan's steps, "
         'since the commission names no path. The registry cuts its references to 24 hex digits where the '
         "scheduler code keeps a plan's identity whole, and every digest that checks bytes is whole; in all "
         'of them a hash is only ever compared with one made by the same fixed form.',
 'shows': 'from function_library.jobs.sequence_homology_evidence_homology_jobs import normalize_query_fasta, '
          'ref, FileAsset\n'
          "a = normalize_query_fasta('>sp|X some protein\\nmkv\\nLLA\\n')\n"
          "b = normalize_query_fasta('>another name\\nMKVLLA\\n')\n"
          "assert a == b == '>query\\nMKVLLA\\n'\n"
          "assert ref('homology_job', ['registry', 'key', 'q1', a, 2]) == ref('homology_job', ['registry', "
          "'key', 'q1', b, 2])\n"
          "assert ref('homology_job', ['registry', 'key', 'q1', a, 2]) != ref('homology_job', ['registry', "
          "'other key', 'q1', a, 2])\n"
          "assert ref('job_sample', {'b': 1, 'a': 2}) == ref('job_sample', {'a': 2, 'b': 1})\n"
          "assert len(ref('job_sample', 'x')) == len('job_sample_') + 24\n"
          'try:\n'
          "    FileAsset('phmmer', 'not a digest')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'file_asset_digest_required'",
 'runs': 'python',
 'seen_in': (('jobs/sequence_homology_evidence_homology_jobs.py',
              'normalize_query_fasta, ref, digest and FileAsset; order, check_handoff and sample make their '
              'names with ref; configure, _stage and _validate_inputs check the digests again'),
             ('jobs/evolutionary_history_evidence_homology_jobs.py',
              'the same four functions and the same checks'),
             ('records/sequence_homology_evidence_domain.py',
              'canonical, the fixed form ref hashes; identity is the same naming for records'),
             ('records/sequence_homology_evidence_execution_recording.py',
              'HomologyStatistics.execution_class_for_query: the residue count of the same normalised query, '
              "and the program's and the database's digests, in the class of a run"),
             ('jobs/hpc_queue.py',
              'canonical and digest: a plan, a source reading and a forecast model named by the full hash of '
              'their canonical text'),
             ('jobs/hpc/hpc_allocation.py',
              "run: the manifest's hash recomputed and compared before the allocation starts "
              '(allocation_manifest_changed)'),
             ('jobs/fluorescence_execution_common.py',
              'canonical, digest, same and identity: one byte form that keeps non-ASCII letters, '
              'type-sensitive equality, a file named by the hash of its bytes'),
             ('jobs/blast_preparation_run.py',
              "software_identities: each program named by the sha256 of the file found in the resource's own "
              'directory')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_homology_jobs/HomologyJobs/a_registry_of_slow_searches_that_episodes_share_by_reference.py',
               'the registry whose steps these names make safe to repeat'),
              ('records/lessons/sequence_homology_evidence_domain/identity/a_reference_is_made_from_the_content_so_the_same_content_is_the_same_reference_and_keeping_it_again_changes_nothing.py',
               'the same naming for kept records, and what keeping a record again does'),
              ('jobs/lessons/hpc_queue/digest/a_record_is_known_by_the_hash_of_its_text.py',
               'the same idea for plans, readings and forecasts, where a recovery continues the original '
               'launch'),
              ('jobs/lessons/fluorescence_execution_common/same/records_are_compared_and_fingerprinted_by_one_byte_form.py',
               'comparing and de-duplicating records by one byte form, and why two forms are never mixed'))}
