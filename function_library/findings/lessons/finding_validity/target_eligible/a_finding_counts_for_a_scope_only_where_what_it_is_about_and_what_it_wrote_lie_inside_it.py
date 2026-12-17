LESSON = {'topic': 'A finding counts for a scope only where both what it is about and the extent it was written over '
          'lie inside that scope',
 'use_when': 'deciding whether a finding bears on one target region of a larger body of work, so that '
             'findings about other targets, or about other contexts of the same target, are not counted',
 'files': ('credit.py', 'task.py'),
 'says': 'The point: a yes or no on whether a finding is about the scope. Two tests, both needed. First, its '
         'target roots (the targets recorded as the roots of the assessment) must share at least one subject '
         "with the scope. Second, the extent it was written over must overlap the scope's context mask: that "
         'extent is the recorded write extent of the assessment, or, where none was recorded, the coverage '
         "of its hypothesis record; the extent's targets and segments are put together as a mask and "
         'compared with the scope. An assessment with neither extent nor coverage is not eligible.\n'
         'An assessment made in a context allocation takes a shorter route: it counts only if its allocation '
         'names at least one subject and that allocation overlaps the scope. A cleared or empty allocation '
         'is therefore not eligible as a target, although it is still eligible for a correction (see '
         'correction_eligible).\n'
         "What each test looks at: the first compares targets with the scope's subjects; the second compares "
         "the regions and contexts the finding was written over with the scope's context mask.\n"
         'Where it stands: the projection of progress keeps a current retained finding only if it passes, '
         "and reports a known finding that fails as 'finding_target_outside_scope' rather than dropping it "
         'without a word; the answers of a literature task keep only assessments that pass.\n'
         'Fixed numbers: none.',
 'seen_in': (('findings/investigation_progress.py',
              '_project_snapshot: filters the current findings, and gives the reason '
              'finding_target_outside_scope to a known one that fails'),
             ('literature/literature_task_answers.py',
              'current_assessments: a held assessment answers a task only if it passes'),
             ('findings/scientific_findings.py',
              'finding_target_roots: what the first test compares with the scope')),
 'leads_to': (('findings/lessons/scientific_findings/finding_target_roots/the_target_domain_of_a_finding_stays_the_original_when_its_allocation_is_cleared.py',
               "what the first test compares with the scope's subjects, and why a cleared allocation keeps "
               'the original target domain'),
              ('findings/lessons/finding_validity/FindingValidity/what_still_stands_is_worked_out_from_revisions_and_correction_links_never_stored_as_a_flag.py',
               'the wider test of who takes part in a correction, under which a cleared allocation still '
               'retires what it replaced although it counts for nothing here'),
              ('records/lessons/prepared_data/prepared_credit/progress_of_a_gathering_episode_is_one_unit_per_distinct_usable_thing_held.py',
               'the credit in which this test decides what is usable: a known finding that fails it stops '
               'counting and is listed with the reason finding_target_outside_scope'))}
