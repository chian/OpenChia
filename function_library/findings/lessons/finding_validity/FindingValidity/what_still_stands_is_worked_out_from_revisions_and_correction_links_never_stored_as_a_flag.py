LESSON = {'topic': "What still stands is worked out from the records' links, never stored as a flag: a later revision "
          'of the same assessment and explicit replaces links, followed through chains; once for a whole '
          'scope, or for one used assessment from what was received',
 'use_when': 'keeping findings or judgements that are never edited in place but corrected by later records, '
             'and needing to say which still stand, which were replaced and by what; counting or answering '
             'only from what is still current; deciding whether one judgement a decision rested on has since '
             'been revised, corrected or withdrawn, when the store may hold more than the Episode was given',
 'files': ('credit.py', 'task.py'),
 'with': ('correction_eligible',),
 'says': 'The point: no record carries an out-of-date flag. A stored assessment is fixed as written; what '
         'makes it no longer stand is another record: a later revision of the same assessment (the same key, '
         'which the store derives from the claim and the observation the assessment is about, and for an '
         'assessment in a material context also from its account scope), or a later finding that names it, '
         'by its exact reference, in replaces_refs. Whether a finding still stands is worked out from those '
         'links whenever it is needed, chains included (a correction of a correction), with no limit on the '
         'length of a chain: each walk ends because it must reach something not yet reached. Only the '
         'explicit links count: a record that states the same meaning in other words does not retire '
         'anything, so a correction meant to retire several representations of one meaning names each of '
         'them; a representation it does not name still stands, and the progress projection keeps counting a '
         'known finding while a current record carries its finding key. The model writing a finding is told '
         'the same: replaces_refs names the earlier assessment being repaired, while a declaration that two '
         'records carry the same source claim retires neither.\n'
         'Two forms of the same derivation, for two circumstances.\n'
         "FindingValidity(store, scope) answers for a whole scope at once. Its roots are the store's current "
         'assessments in the scope that carry a typed finding and are eligible for a correction; from each '
         'root it walks backward along replaces_refs, and everything reached, at any depth, is retired, '
         'including a root that another root replaces (being the latest revision of its own key does not '
         'keep a finding current if it was explicitly replaced). It gives back current_records(), the roots '
         'not retired; is_replaced(ref); and one_witness(ref), one root that replaces it directly or through '
         'a chain (that root may itself be retired). An ordinary later revision is not its business: the '
         "store's current-revision rule has already decided which revision is a root, and an older revision "
         "is simply not one, so a caller tells 'not_current_assessment_revision' from 'finding_replaced' "
         '(the progress projection gives a known finding that no longer stands, whose typed finding is '
         'neither withdrawn nor outside the scope, one of these two reasons and, for a replacement, the '
         'witness). Withdrawal is not its business either: current_records() keeps withdrawn findings, and '
         "the callers keep only status 'retained'. update_basis(digest) adds to a caller's digest the "
         'version string VALIDITY_VERSION, the roots and the links, in order and as canonical text, and '
         'nothing at all for a scope with no root: a new correction, even of an old finding, or a new '
         "VALIDITY_VERSION (the string that names the rules) changes the digest, while the findings' wording "
         'is not in it; no file of the library calls it yet. The progress policy record carries '
         'VALIDITY_VERSION, so a result names the rules it was worked out under.\n'
         'A correction reaches wider than counting. correction_eligible decides which findings take part in '
         'the walk; target_eligible decides which count. For an ordinary assessment they are the same test. '
         'For one made in a revisable context allocation, a cleared or empty allocation falls back to the '
         'account scope the assessment was made under, because clearing an allocation does not change the '
         'original target domain or cancel a correction its owner legitimately declared (the comment in '
         'finding_target_roots says so). The cleared record therefore still retires what it replaced, while '
         'target_eligible refuses it any count of its own. A replaced finding that is not eligible for the '
         'scope is neither kept nor linked, so no correction reaches outside the scope.\n'
         'assessment_dependencies(store, reference, known, *, anchor=None) answers for one assessment a '
         'decision used, and looks at nothing outside known, the references the caller says were received. '
         'It keeps the original use as it was (assessment_key_ref, assessment_revision, '
         'original_finding_status) and names beside it what overtook it: superseding_assessment_refs, the '
         'highest received revision of the same key when it is higher; and replacement_refs, every received '
         'assessment that is the latest received revision of its own key and names, in replaces_refs, the '
         'used one or one already found to correct it, the search repeated until it adds nothing, so a chain '
         'may cross keys. retired is true when the finding was withdrawn or either list is not empty. The '
         "answer carries scope 'received_assessment_revisions_and_explicit_corrections_only'. It returns "
         'None for a reference that was not received unless an anchor names it: the anchor is for a caller '
         'reading an authenticated saved qualification, whose identity and finding status it supplies while '
         'revisions and corrections are still looked for among the received records (no file of the library '
         'passes one). A received reference that is not an assessment raises ValueError '
         "component_source_assessment_required. The reason, in the module's own words: an immutable "
         'assessment body cannot reveal a later revision, so retain the original use and identify received '
         'corrections separately; never substitute a newer claim or inspect an unreceived assessment. A '
         'decision built on it is a function of what the Episode holds, not of what the store happens to '
         'contain.\n'
         'What differs between the two, and when a designer wants each. (1) Which records: FindingValidity '
         "reads every current assessment of the store it is given (its callers give it the Episode's own "
         'records, and keep what the Episode holds); assessment_dependencies reads only the known set, so a '
         'revision or correction the Episode was not passed leaves the assessment current. Take the second '
         'where the store behind the Episode is wider than what it was passed; where the Episode may use '
         'everything the store holds, pass all of it as known, as the literature storage of evolutionary '
         'history evidence does, and the rule is the same over the whole store. (2) Withdrawal: the '
         'one-assessment form counts a withdrawn finding as retired; the scope form leaves withdrawal to its '
         'caller. (3) Who may correct: the scope form follows the replaces_refs of every finding its walk '
         'reaches, even a revision that is no longer current; the one-assessment form lets only the latest '
         'received revision of each key correct, so revising a correction so that it no longer names '
         'something takes that correction back. (4) Scope: only the scope form tests eligibility. Use the '
         'scope form when a count or an answer is drawn from all the findings of a scope and each lost one '
         'must be reported with its reason and what replaced it, or when a result must be told stale by a '
         'digest; use the one-assessment form when one decision rests on the assessments it used (whether a '
         'link between a measurement and a claim stands; whether an experiment applies to a target).\n'
         'Fixed numbers: none in the derivation. The scope form reads the current assessments 100 at a time '
         'into an on-disk store with a 2048 KiB cache, practical sizes of a read and a cache that change no '
         'result (the lesson on how the index is built); one_witness names the first replacing root by '
         'reference, one name to report, which no decision of an Episode turns on. The three copies of '
         'assessment_dependencies hold the same function.',
 'shows': 'from function_library.findings.finding_validity import FindingValidity\n'
          'from function_library.records.sequence_homology_evidence_component_assessment_dependencies import '
          'assessment_dependencies\n'
          '\n'
          'class Store:\n'
          '    def __init__(self, rows, current): self.rows, self.current = rows, current\n'
          '    def validate_scope(self, scope): return scope\n'
          '    def current_assessments(self, scope, limit, offset): return [self.rows[r] for r in '
          'self.current][offset:offset + limit]\n'
          '    def get(self, ref): return self.rows[ref]\n'
          "    def roots(self, ref): return ['t1']\n"
          "    def assessment_write_extent(self, ref): return [{'target_ref': 't1'}]\n"
          '    def context_mask_overlap(self, mask, scope): return True\n'
          "    def assessment_key(self, row): return row['key']\n"
          '\n'
          'def row(ref, key, revision, replaces=()):\n'
          "    return {'id': ref, 'record_type': 'assessment', 'key': key, 'revision': revision, "
          "'hypothesis_ref': 'h',\n"
          "            'investigation_finding': {'status': 'retained', 'replaces_refs': list(replaces)}}\n"
          '\n'
          '# b corrects a; b was revised to b2, which no longer names a; c corrects the old revision b; a2 '
          'revises a\n'
          "rows = {'a': row('a', 'ka', 1), 'a2': row('a2', 'ka', 2), 'b': row('b', 'kb', 1, ['a']),\n"
          "        'b2': row('b2', 'kb', 2), 'c': row('c', 'kc', 1, ['b'])}\n"
          "store = Store(rows, current=['a', 'b2', 'c'])\n"
          "with FindingValidity(store, {'subject_refs': ['t1']}) as validity:\n"
          "    assert [r['id'] for r in validity.current_records()] == ['b2', 'c']\n"
          "    assert validity.is_replaced('a') and validity.one_witness('a') == 'c'\n"
          "assert assessment_dependencies(store, 'a', ['a', 'b'])['replacement_refs'] == ['b']\n"
          "assert assessment_dependencies(store, 'a', ['a', 'b', 'b2', 'c'])['retired'] is False\n"
          "assert assessment_dependencies(store, 'a', ['a', 'a2'])['superseding_assessment_refs'] == ['a2']\n"
          "assert assessment_dependencies(store, 'a', ['b']) is None",
 'runs': 'python',
 'seen_in': (('findings/finding_validity.py',
              'FindingValidity: the walk back from the current roots, the retired set, current_records, '
              'is_replaced, one_witness and update_basis; correction_eligible, the wider test of who takes '
              'part in a correction, beside target_eligible, the test of what counts'),
             ('findings/scientific_findings.py',
              'finding_target_roots: the account scope is kept as the target domain after an allocation is '
              'cleared, with the comment that gives the reason'),
             ('records/sequence_homology_evidence_component_assessment_dependencies.py',
              'assessment_dependencies, the one-assessment form; here it is one step of the status of each '
              'link between a measurement and a proposed annotation (annotation_assessments)'),
             ('records/evolutionary_history_evidence_component_assessment_dependencies.py',
              'the same function; its module docstring states the rule (retain the original use, never '
              'substitute a newer claim or inspect an unreceived assessment)'),
             ('records/experimental_activity_evidence_component_assessment_dependencies.py',
              'the same function and nothing else: a copy for an Episode that uses assessments but proposes '
              'no annotations'),
             ('findings/investigation_progress.py',
              '_project_snapshot: lends its store to FindingValidity, counts current retained eligible '
              'findings, and gives a known finding that no longer stands the reason finding_replaced (with '
              'one_witness) or not_current_assessment_revision; the policy record carries VALIDITY_VERSION'),
             ('literature/literature_task_answers.py',
              'current_assessments: a task is answered only from current_records() that are held, retained '
              'and eligible'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'direct_target_application: calls assessment_dependencies with the references the Episode '
              'received as known'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'direct_target_application: calls it with every reference the store holds as known'),
             ('records/experimental_activity_evidence_domain.py',
              'the investigation_finding property of the assessment form: where replaces_refs is written, '
              'and what it means'),
             ('literature/experimental_activity_evidence_literature_investigation_prompt.py',
              'what the model writing findings is told: replaces_refs for a repair; a same-source-claim '
              'declaration retires nothing')),
 'leads_to': (('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assessment_transfer/one_status_per_link_folded_into_the_one_a_contribution_carries_and_absence_is_never_invalidation.py',
               'what a retired assessment does to a link between a measurement and a claim, and how many '
               'links fold into the one status a contribution carries'),
              ('findings/lessons/finding_validity/FindingValidity/the_index_is_built_on_disk_in_pages_and_a_caller_may_lend_it_its_own_store.py',
               'how the scope form is built on disk, a page of findings at a time, so that it does not grow '
               'in memory with the findings, and how a caller lends it its own store'),
              ('findings/lessons/finding_validity/target_eligible/a_finding_counts_for_a_scope_only_where_what_it_is_about_and_what_it_wrote_lie_inside_it.py',
               'the stricter test of which findings count for a scope, beside the wider test of which may '
               'take part in a correction'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'the credit built on the scope form: a correction takes away what it retires at once, and its '
               'replacement earns only when the Episode has received it'),
              ('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/direct_target_application/a_total_counts_for_a_proposed_annotation_only_as_a_bounded_signed_index_and_only_through_direct_current_links.py',
               'the one-assessment form inside a decision: a total counts for a claim only when every '
               'experiment it sums is tied by a current link, read either from what the Episode was passed '
               'or from the whole store'),
              ('findings/lessons/scientific_findings/FindingIdentity/a_finding_is_keyed_by_its_meaning_alone_so_quoting_importing_or_reassessing_it_again_adds_nothing.py',
               'how records that state one meaning in other words are joined under one key, the declaration '
               'that retires nothing here'))}
