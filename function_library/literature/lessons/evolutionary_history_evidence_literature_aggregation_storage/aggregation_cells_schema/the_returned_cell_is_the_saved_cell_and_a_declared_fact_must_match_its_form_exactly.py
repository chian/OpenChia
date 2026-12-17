LESSON = {'topic': 'The form of what goes up from an aggregation: the saved cell itself with its sheet reference, '
          'closed, and a form a parent declares for it must equal it exactly',
 'use_when': 'defining what a child returns of a saved total so that the parent receives typed values with '
             'their status, missing inputs, units and contributing cells, and cannot receive a wider or '
             'looser form than what was saved',
 'files': ('messages/final_to_parent.py', 'task.py'),
 'seen_in': (('forms/evolutionary_history_evidence_communication.py',
              'the check at the report boundary: a fact bound to this source must have a schema equal to '
              'this one'),
             ('literature/evolutionary_history_evidence_literature_aggregation.py',
              'aggregation_cell_schema, the cell as saved, from which this form is made'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              'assay_grading_cells_schema, the same construction for the graded cell that an aggregation '
              'cell carries inside it')),
 'says': "aggregation_cells_schema() is a list form whose items are the aggregation sheet's cell schema plus "
         'the sheet reference, tagged as the source literature_a105_aggregation_cells. It is not written for '
         "each parent: it is the saved cell's own form, so what is returned and what is saved cannot drift "
         'apart, and populate checks the rows it returns against it before handing them up. At the report '
         'boundary a parent that asks for these cells with the alias of this source gets the exact schema; '
         'one that declares a different form for them is refused (the A105 aggregation fact schema must '
         'match its registered source), and the binding applies to a whole top-level field only.\n'
         'What a cell carries: its metric, the reducer used, the value, which is null unless every selected '
         'experiment has an available number, and, apart from it, the available_value of the partial total; '
         'a status of complete, partial or unavailable; the unit (mixed_native_units when the inputs differ, '
         'unknown when none), the input units, the names and meanings of the source components; which '
         'experiments were selected, available and missing, and why each missing one is missing; the '
         'contributing graded cells themselves; the measurement keys, source references, origins and '
         'conditions; and the formula and meaning in words. The comparison is marked parent-declared when '
         'one was given. annotation_credit is typed as null, so a cell can never carry credit. A parent '
         'therefore receives typed values, status, missing inputs and the identities of what contributed, '
         "not the child's local processing or its credit.\n"
         'cell_record_refs(cells) lists every record a returned cell names (its sheet, claim, comparison, '
         'experiments and sources, and the records of each contributing graded cell), without repeats, so '
         'that the identities needed to interpret and check a received cell travel with it; the private '
         'numbers behind a metric nobody asked for do not.\n'
         'Fixed numbers: none.',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_aggregation/aggregate_a105/a_total_across_graded_experiments_is_declared_arithmetic_over_the_one_cell_the_parent_chose_for_each.py',
               "how each cell's total is made, and why its value stays empty unless every selected "
               'experiment has a number'),
              ('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/direct_target_application/a_total_counts_for_a_proposed_annotation_only_as_a_bounded_signed_index_and_only_through_direct_current_links.py',
               'what is done next with the overall cell: one signed contribution to a proposed annotation, '
               'withheld unless every experiment it sums is tied to the target'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the general rule for any form that crosses between steps or Episodes: closed, every field '
               'required, null for what is absent, checked on a plain copy and refused whole, never '
               'repaired'))}
