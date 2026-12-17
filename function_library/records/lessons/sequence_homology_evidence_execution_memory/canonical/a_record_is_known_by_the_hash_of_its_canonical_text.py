LESSON = {'topic': 'A record is known by the hash of its canonical text',
 'use_when': 'keeping records that may arrive twice or by two paths, where the same content must be the same '
             'row and a different content must be seen as different',
 'files': ('yield_estimator.py',),
 'says': '`canonical(value)` writes a value as JSON with its keys sorted, no spaces and no NaN or infinity '
         '(a value that holds one raises), so one content always gives one text; `digest(value)` is the '
         'SHA-256 of that text. The memory uses them for three things: the reference of a resource reading '
         "('resource:' and its digest), so that the same reading is one row; the key under which attempts "
         'are pooled (the digest of the profile), so that the same profile written in a different key order '
         'is the same group; and the stored body of an attempt, so that a repeat with the same content can '
         'be told from a conflicting one by comparing the two texts.\n'
         'Circumstance. Use it where identity must come from content and not from a counter or a time: a '
         'record then has the same key wherever it is written. `digest` covers only what is put in; a '
         'content that differs in any field, a time included, is another record.\n'
         'Fixed numbers: none.',
 'with': ('digest',),
 'shows': 'from function_library.records.sequence_homology_evidence_execution_memory import canonical, '
          'digest\n'
          "print(canonical({'b': 1, 'a': 2}), digest({'b': 1, 'a': 2}) == digest({'a': 2, 'b': 1}))\n",
 'runs': 'python',
 'seen_in': (('records/evolutionary_history_evidence_execution_memory.py', 'the same two functions'),
             ('records/experimental_activity_evidence_execution_memory.py', 'the same two functions')),
 'leads_to': (('records/lessons/sequence_homology_evidence_execution_memory/ExecutionMemory/a_forecast_reads_back_only_attempts_of_the_same_profile_weighted_by_age_and_a_reading_of_a_resource_is_fresh_stale_or_unknown.py',
               'where these two functions do their work: pooling attempts under the digest of their profile, '
               'naming a reading of a resource, and what a profile must hold so that pooling by its digest '
               'joins like jobs and keeps unlike ones apart'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'how a repeated attempt reaches the memory at all: the exit hook and every retry end in one '
               'export, where the same content again changes nothing and a changed one is refused with a '
               'conflict'),
              ('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               'the adjustments other copies of this naming make and when to want each: a strict copy that '
               'refuses a tuple or an integer key rather than coerce it, a short reference with its kind in '
               'front, non-ASCII kept or escaped, and a key given by the caller bound to its content'))}
