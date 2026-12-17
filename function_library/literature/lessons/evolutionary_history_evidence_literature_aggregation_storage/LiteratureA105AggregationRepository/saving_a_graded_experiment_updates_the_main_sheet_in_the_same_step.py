LESSON = {'topic': 'A total over graded items is kept current by the system: a wrapped save rebuilds the main sheet '
          'in the same step, and no Episode spends a choice on it',
 'use_when': 'a combined result depends on items that get revised, and the Episode above should not have to '
             "choose to refresh it; keeping a received child's total and one's own calculation from "
             'displacing each other',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_storage.py',
              '__init_subclass__ wraps populate of every subclass, so saving a sheet also refreshes what '
              'rests on an older version of it'),
             ('literature/evolutionary_history_evidence_literature_sheet_updates.py',
              'publication, _register, _refresh_dependents and _refresh_main: the dependency table, the '
              'current sheet of each question, the rebuild; _adapter hands read_cells to a class that takes '
              'it'),
             ('literature/evolutionary_history_evidence_literature_sheet_policy.py',
              'family_use (what question a main sheet answers), main_binding and main_plans (what the '
              'rebuilt sheet selects)'),
             ('literature/literature_a105_aggregation_prompt.py',
              'the Episode is told that saving or revising a grading sheet updates the main sheet and that '
              'it should not pick another action to refresh it')),
 'says': 'The class never asks to be refreshed. LiteratureRateRepository wraps the populate of every '
         "subclass when the subclass is made (publication), so the aggregation's populate registers the "
         'sheet it saved and then updates what rests on it, inside one transaction. The registered sheet '
         'gets a family: for a main sheet it is the question it answers (the claim and the comparison) '
         'together with who produced it, so a total received from a child and a total this Episode '
         'calculated over its own inputs do not replace one another merely by arriving later; the latest '
         'sheet of a family is its current sheet and earlier ones are kept, not current.\n'
         'The rebuild. First, a main sheet this Episode owns whose saved selection names a graded sheet that '
         'has a newer current version is run again with the reference swapped for the newer one, under a key '
         'made from the family and the new selection. Then, for each claim, the policy gathers every current '
         'graded sheet of that claim: a main sheet that is already current keeps its selection and receives '
         'each experiment it did not yet hold with every metric null; with no main sheet yet it starts from '
         'an empty selection and receives all of them the same way. Which graded component stands for which '
         'metric is never chosen by code by size, recency or grade order: the missing bindings stay explicit '
         'until the Episode selects them by running the aggregation itself, and the automatic rebuild keeps '
         'that selection when inputs change. Sheets that were admitted from another Episode are not '
         "recalculated. When a rebuilt selection needs a cell the Episode was not given, the dependent's "
         'current value is marked unavailable with the reason and its saved history and bindings stay, so a '
         'later genuine receipt can make it usable. A cycle of dependencies is an error '
         '(literature_sheet_dependency_cycle), not something stopped by a count of rounds or by time.\n'
         'Why: the Episode is told that saving or revising a grading sheet updates the main sheet and that '
         'it should not pick another action merely to copy or refresh those scores. The module that does the '
         'update says it never creates a decision or a credit event, and the receipt of each saved sheet '
         'records that credit belongs to the original scientific action.\n'
         'Fixed numbers: none.',
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'the rest of this system: which sheets count as answers to one question, how the current '
               'total is read back with the gradings under it, and how the two copies differ in who keeps '
               'custody'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               'how the total being kept current is made: declared arithmetic over the one graded cell the '
               'parent chose for each experiment, complete, partial or unavailable'))}
