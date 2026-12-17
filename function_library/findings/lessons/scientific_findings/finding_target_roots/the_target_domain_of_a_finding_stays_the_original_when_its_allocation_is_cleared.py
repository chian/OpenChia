LESSON = {'topic': 'The subjects a finding was written about, kept as the original target domain even when its '
          'revisable allocation has been cleared',
 'use_when': 'deciding whether a finding or a correction of one bears on the subjects in scope, when a '
             "finding's allocation of attribution can be changed or cleared later",
 'files': ('credit.py',),
 'says': 'finding_target_roots(store, assessment) gives the set of subject references the finding is about. '
         "If the assessment carries a context_account_scope, that scope's subject_refs are the answer; "
         'otherwise it is the roots the store finds for the assessment. The comment in the code gives the '
         'reason: clearing a revisable allocation does not change the original target domain, and does not '
         'cancel a correction declaration that its owner legitimately made. So a correction of a finding '
         'stays tied to the subjects it was written about after the allocation is cleared. In this library '
         'its only caller is target_eligible, which handles an assessment that carries an allocation scope '
         'itself and reaches this function for the others: there a finding whose roots do not overlap the '
         "scope's subjects is out of the scope before the extent of what it wrote is looked at.",
 'shows': 'from function_library.findings.scientific_findings import finding_target_roots\n'
          '\n'
          'class Store:\n'
          '    def roots(self, ref):\n'
          '        return ["from_store"]\n'
          '\n'
          'store = Store()\n'
          'assert finding_target_roots(store, {"id": "a"}) == {"from_store"}\n'
          'scoped = {"id": "a", "context_account_scope": {"subject_refs": ["s1", "s2"]}}\n'
          'assert finding_target_roots(store, scoped) == {"s1", "s2"}',
 'runs': 'python',
 'seen_in': [('findings/finding_validity.py',
              'target_eligible: the first check for an assessment with no allocation scope, that the roots '
              "overlap the scope's subjects")],
 'leads_to': (('findings/lessons/finding_validity/target_eligible/a_finding_counts_for_a_scope_only_where_what_it_is_about_and_what_it_wrote_lie_inside_it.py',
               'the whole test of whether a finding counts for a scope, of which this is the first step, '
               'with the check of the extent it was written over and the shorter route for an assessment '
               'made in an allocation'),
              ('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               'the correction this keeps tied to the subjects a finding was written about, and how what '
               'still stands is worked out from the correction links'))}
