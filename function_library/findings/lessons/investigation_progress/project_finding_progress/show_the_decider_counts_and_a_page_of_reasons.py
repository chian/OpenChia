LESSON = {'topic': 'Show a deciding Episode the count, the reasons credit was lost, and one page of details; the '
          'whole is measured in code',
 'use_when': 'putting a large set of findings or records in front of a model that must choose its next go; '
             'deciding how much of a measured set to pass and how to keep the rest reachable',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'The credit is computed over the whole known set; what is returned for reading is paged. '
         "'retained_finding_count' is the whole count, 'inactive_dependencies' lists the known findings that "
         "no longer count with the reason for each, 'source_contributions' lists known findings with their "
         "key, the current record that holds the same meaning and the unit, and 'detail_pages' says the "
         'offset, the limit and the totals (source_contributions_total, inactive_dependencies_total) so the '
         'reader knows how much more there is and can ask for a later page through read_details(..., '
         'details_limit, details_offset). The page is cut by position (source_contributions in order of key, '
         'then record; inactive_dependencies in order of record), after the whole has been counted, so what '
         'is cut never changes the credit. Several known records with one key are several rows (a row is '
         "'one known representation and current validity witness') but one unit; each row's 'credit_unit' "
         "says 'one_distinct_finding_key_not_each_representation_row', so the rows are not to be added up to "
         'get the credit.\n'
         '\n'
         "Fixed numbers, each one: the page of 24 in the Episode's credit.py (DETAILS_LIMIT, and "
         'ScientificFindingProgress.loss_preview_size) is a page size: the count is whole, and '
         'inactive_dependencies_total says how many reasons lie beyond the page shown, so no decision of an '
         'Episode turns on where the page ends. The working store is a temporary database on disk (cache 2 '
         'MiB, temp store on file) so that the closure of corrections over many records does not need them '
         'in memory: a practical limit, not a decision. Both detail lists use the same limit and offset.',
 'seen_in': (('episodes/gene_annotation/experimental_activity_evidence/task.py',
              "decide shows 'retained_finding_count', 'inactive_dependencies' and 'detail_pages' of the "
              'progress, not the detail rows'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'DETAILS_LIMIT is the preview size passed as details_limit')),
 'leads_to': (('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'the credit whose whole count is shown here: what one unit is, why a finding stops counting, '
               'and each reason a lost finding is listed with'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               "the same way of showing applied to an Episode's own outcomes, and why a page loses nothing "
               'only where something reads on from where it ends'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the rule across the example Episodes for what a deciding model is shown in full and what as '
               'counts, by what its choice turns on'))}
