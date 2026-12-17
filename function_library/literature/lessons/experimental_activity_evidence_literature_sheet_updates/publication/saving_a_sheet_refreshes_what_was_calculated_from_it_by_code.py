LESSON = {'topic': 'Saving a measurement sheet refreshes, by code and in the same transaction, every saved '
          'calculation of this Episode that used an older version of it, and rebuilds the scoring sheet of '
          'each claim from the gradings it has registered; no model step and no new credit',
 'use_when': 'several layers of sheets are calculated from one another (measurement sheets, gradings of '
             'experiments, a scoring sheet per claim) and a new or corrected lower sheet must reach every '
             'sheet above it at once, without anyone choosing to update it',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_storage.py',
              '__init_subclass__ wraps populate and populate_native of each subclass of '
              "LiteratureRateRepository, and the base class's own two are wrapped at the bottom of the file; "
              'admitted is called where a parent records the cells a child handed up'),
             ('literature/experimental_activity_evidence_literature_sheet_policy.py',
              'what a particular family of sheets contributes: family_use (its identity), main_binding and '
              'main_plans (what the rebuilt scoring sheet is made of), includes_grade'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'the store that main_binding names: its populate is what _refresh_main calls')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_sheet_updates/publication/keeping_sheets_current_the_same_question_the_rebuilt_total_the_read_back_and_who_keeps_custody.py',
               'the rest of this system: what counts as the same question, what a rebuilt scoring sheet '
               "keeps, what happens to a received sheet, and the two copies' custody"),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               "how the grading store keeps one current sheet for each experiment's graded effect by its own "
               'table, with every earlier one still readable'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/LiteratureA105AggregationRepository/only_the_current_aggregation_of_each_question_is_reported_and_counted.py',
               'how the aggregation store reports and counts only the current total of each question, by its '
               'own table')],
 'says': "publication(method) wraps a store's populate (and populate_native). For a call that is new (a "
         "repeated operation key returns the outcome retained the first time), inside the store's "
         'transaction it: saves the sheet; registers it under its use (family_use of the sheet policy; where '
         "the policy gives none, the call's arguments with each input sheet replaced by the use of that "
         'input), so that a new sheet of the same use becomes the current one and the older one stays saved '
         'but is no longer current; records the input sheets the call named; then, if this is the outermost '
         'call, reruns every dependent calculation this Episode owns whose inputs now have a newer current '
         'version, with the newer references put in; rebuilds the scoring sheet of each claim from the '
         'current gradings (main_plans keeps the experiments and the selections of the current scoring sheet '
         'and adds each newly graded experiment with every metric unselected); and refreshes dependents once '
         'more. Each rerun goes through the same wrapped populate, but as an inner call it only saves and '
         'registers, so a refresh does not start another refresh; its operation key is made from the use and '
         'the new arguments, so repeating it is a replay. A dependent whose needed cell this Episode was '
         'never given is marked unavailable, with the reason, and the older saved sheet and its bindings '
         'stay; a cycle of dependencies is refused with an error, not stopped by a count of rounds. A sheet '
         'that arrived from another Episode (custody admitted) is registered but never recalculated here.\n'
         'Why: grading is automatic, and updating a sheet updates the sheets above it, so the Episode above '
         'never spends a choice on refreshing a total; each dependency record states its update rule as '
         'automatic, before the credit of the original action. The receipt of each registered sheet records '
         'that credit belongs to the original scientific action, and the refresh makes no decision and no '
         'credit event of its own; the module says so in its opening words.\n'
         'Scope as the code stands: only stores whose provider name begins with literature.a105. take part; '
         'a store of another provider (the ones named literature.experimental.) saves its sheet without a '
         'refresh. The wrapping is applied to the measurement-family stores, which are subclasses of '
         'LiteratureRateRepository; the grading store and the aggregation store of this folder are separate '
         "classes that do not apply it, so no grading is registered and the rebuild of a claim's scoring "
         "sheet finds none: as wired, gradings and totals are kept current only by those two stores' own "
         'CURRENT tables.\n'
         'Fixed numbers: none. The provider prefix is a scope, not a number.'}
