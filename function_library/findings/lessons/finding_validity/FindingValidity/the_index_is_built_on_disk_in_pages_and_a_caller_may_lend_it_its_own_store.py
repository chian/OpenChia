LESSON = {'topic': 'A closure over corrections is built in a temporary on-disk store, a hundred current findings at a '
          'time, and a caller may lend it its own store so that one build serves several projections',
 'use_when': 'working out which items are retired by a chain of corrections when the number of findings in a '
             'long run is not small and the chains cannot be kept as an all-pairs table in memory',
 'files': ('credit.py',),
 'says': 'The point: the closure is not computed over Python dictionaries. It is built in SQLite tables that '
         'spill to disk (temp_store=FILE, a page cache of 2048 KiB), and read back with queries. The tables '
         'are fv_nodes (the finding records reached, as canonical text), fv_roots, fv_pending (what remains '
         'to be walked), fv_visited, fv_edges (replacer, prior) and fv_retired. The links are kept as rows '
         '(replacer, prior), not as a map held in memory.\n'
         'How it runs. The roots are read from the store 100 at a time. Then the pending references are '
         'taken one at a time in order of reference; a reference already visited is skipped, so a finding '
         'reached by many corrections, or by a loop of links, is walked once. The retired set is one '
         'recursive query over the edges starting from the roots, and a UNION (not UNION ALL) keeps it from '
         'repeating or looping. current_records() streams the roots that are not retired in order of '
         'reference, one decoded record at a time; one_witness() runs a recursive query upward from a '
         'retired finding to the first root, so only the one requested witness is ever materialized, not '
         'every replacement.\n'
         'Lending a store: FindingValidity(store, scope, spool=...) builds into a store the caller already '
         "holds. The table names all begin fv_ so the caller's own tables can sit beside them (the progress "
         'projection keeps its current, known and inactive findings in the same store), and the closure is '
         'released when the caller closes that store: close() closes the store only if FindingValidity '
         'opened it. A build that fails closes what it opened and raises. It is meant to be built once '
         "within the caller's read snapshot of the records, as a context manager, and released on close.\n"
         'Fixed numbers: the page of 100 current assessments per read, and the cache of 2048 KiB, are '
         'practical sizes of a read and of a memory cache; no choice of an Episode turns on either, and the '
         'result is the same for any page size.',
 'seen_in': (('findings/investigation_progress.py',
              '_project_snapshot: creates the store, lends it to FindingValidity, adds its own tables, and '
              'closes it in finally'),
             ('literature/literature_task_answers.py',
              'current_assessments: the index is opened with no store lent, so it owns and closes its own')),
 'leads_to': (('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               'what the closure works out: which findings it retires, from which links, and what it leaves '
               'to its callers, such as withdrawal and older revisions'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'how the findings this index leaves standing are counted, one unit for each distinct meaning, '
               'as the credit of a gathering Episode, and the reason each finding that stops counting is '
               'listed with'))}
