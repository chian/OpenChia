LESSON = {'topic': 'Keeping saved sheets current: a small policy says which sheets answer the same question and what '
          'a rebuilt total keeps, the current total of each claim is read back with the gradings under it, a '
          'received sheet is registered but never recalculated, and the two copies differ only in who keeps '
          'custody',
 'use_when': 'several layers of saved results are calculated from one another and revised over time, only '
             'the latest answer to each question should count, a total must follow new inputs without anyone '
             'choosing to refresh it, and an Episode must read back the present state of a total (or take up '
             'results handed up by a child) without spending a model call or a grading on it',
 'files': ('task.py', 'credit.py', 'messages/final_to_parent.py'),
 'says': 'Saving a sheet refreshes what rests on it by code, inside the save (the mechanism is the lesson '
         'named first under leads_to). This lesson is the rest of that system: the policy it asks, what is '
         'read back afterwards, what happens to a sheet that was received, and the two copies of the refresh '
         'code, which differ in custody only.\n'
         'The same question. The refresh code knows nothing of experiments or claims; it finds a policy by '
         "the saving store's provider and asks it. family_use is the identity of the question a sheet "
         'answers; the newest sheet of a family is its current sheet, earlier ones stay saved and are not '
         "current. A grading sheet's question is its experiment, claim, assay type, kind of quantity and the "
         'identity of the effect it measured (the measurement keys found in the saved effect, or, with none, '
         "the effect as selected with each input sheet put by its own family). The policy's comment gives "
         'the reason for the last part: a partial grading about another quantity does not withdraw the '
         'measurement, so only a grading that matches in all five replaces the current one. A scoring '
         "sheet's question is its claim and its comparison only: the experiments it adds up are what it "
         'holds, not what it is about, so a newer total over other experiments replaces the older. When a '
         'scoring sheet is registered, who produced it is added to its family, so a total received from a '
         "child and one calculated here over this Episode's own inputs do not replace each other merely by "
         'arriving later (the comment at that line says so). A provider the policy does not name gets its '
         "whole arguments as its question, with each input sheet replaced by that input's family, so a new "
         'version of an input leaves the question above it the same and the calculation is rerun rather than '
         "treated as new. The grading stores of both copies, and the experimental copy's aggregation store, "
         'call the same family_use to key their own tables of current sheets, so those stores and the '
         'refresh count the same things as one question. Two small differences: the stores pass it no input '
         "families, so where a grading's effect carries no measurement keys their family names its input "
         "sheets as they are; and the aggregation store adds no producer to a scoring sheet's family. The "
         "evolutionary copy's aggregation store keeps no such table: its saves are registered by the refresh "
         'itself.\n'
         'What a rebuilt total keeps. main_binding names the provider whose current sheets feed the total, '
         'the store class that saves it and the assignment key by which it is asked for its components. The '
         'refresh groups the current gradings by claim and target context, and main_plans (which is given '
         'the target but does not use it) gives the selections to save for each group: the current total '
         'this Episode owns for the claim, kept as it is, or an empty one if there is none, with every '
         "graded experiment it does not yet name appended with each metric null. If this Episode's total "
         'exists but is not current (marked unavailable), no plan is made and nothing is rebuilt. Which '
         "graded component stands for which metric is never chosen by code: the policy's comment says "
         'missing bindings stay explicit and are not chosen by magnitude, recency or grade order. The '
         "store's description has the Episode select one assessment of each experiment, so duplicate reports "
         'or revisions do not become more experiments, and the Episode is told that saving or revising a '
         'grading updates the total and that it should not pick another action to refresh it; an explicit '
         'run of the aggregation is how a binding is chosen, and later rebuilds keep it. includes_grade says '
         'whether a current grading is shown under a total (here always). A policy may also define '
         'dependent_revision and revised_arguments, which the refresh uses when present; neither policy '
         'defines them, so a dependent simply has its input references replaced by their current versions.\n'
         'What is read back. current_scoring_sheets(store, context) gives one record for each scoring sheet '
         'that is the current one of its family: the axis, the sheet, its claim, its cells (none unless its '
         'status is current), and for a sheet marked unavailable its missing_inputs, the saved reason (a '
         'rerun that needed a cell the Episode was never given leaves the older sheet and its bindings '
         'saved, so a later genuine receipt can make it usable); under it the current gradings of the same '
         'claim, each with its cells, its available components and the input versions it was calculated '
         'from; and the dependency receipt, which records that credit belongs to the original scientific '
         'action. Cells are read through the class that made each sheet; no grading runs. The record names '
         'its own rules: the update is automatic, before the credit of the original action; the combination '
         "is the axis's own calculator over the declared bindings; and the Episode's progress is kept "
         'separate from this score of the evidence. current_sheet_refs lists the current sheets, optionally '
         "of one provider. A store that takes its totals from this view (the evolutionary copy's aggregation "
         'store) falls back to the sheets it holds only when the view has no entry at all; with entries but '
         'none current it gives no cells.\n'
         'A received sheet. admitted is the registration for sheets a parent has just been handed: each is '
         'registered with the arguments of its saved request, under the class and method that made it if '
         "that registration is found, else as made by the receiving store's populate, with custody admitted; "
         'then, if this is the outermost update, the refresh runs. An admitted sheet is never rerun by the '
         "receiver; the receiver's own calculations over it are. The docstrings say what this keeps: a "
         'handle to a sheet grants no private cell, and the refresh never acquires a component a child did '
         'not return.\n'
         'The variation: who keeps custody. Both copies register a sheet only once, register only completed '
         'or partial saves, hand a class that asks for read_cells one that reads through the class '
         "registered for the sheet's provider, wrap a method only once, and merge the references of every "
         'sheet the refresh saved into those the original save returns. The experimental-activity copy keeps '
         'custody itself, for a store shared by the run with explicit run and Episode ids: its tables are '
         "selected by run and Episode id; a sheet is owned when the store's _sheet_owner is this Episode; "
         'each row keeps the references the Episode possessed when it was saved. Because there a sheet can '
         'be read only if its reference is among those the context carries (fact_cells refuses it '
         "otherwise), the refresh widens them: a rerun gets the row's possessed references and the current "
         'sheets, the rebuild gets every registered sheet and the possessed references of its gradings, and '
         'the read-back gets the current sheets. The references a save returned are kept in its receipt; a '
         "call whose operation key the store already holds runs the store's method again with no refresh and "
         'returns the kept references (it refuses if the receipt kept none for that operation), and the '
         'read-back drops them from the receipt it shows. admitted there takes the received cells, finds the '
         "child's registration by the child's Episode id, and adds the cells' references to what the "
         'receiver holds; it is called where a parent records the cells a child handed up. The '
         'evolutionary-history copy leaves custody to a store the system scopes to each Episode: its module '
         "docstring says every read and write goes through that store and the rows are the Episode's own, so "
         "its two tables are selected with no run or Episode filter, ownership is read from the store's "
         "receipt for the sheet (produced or not) and the producer named there goes into a scoring sheet's "
         'family, no possessed references are kept, and a repeated call runs the wrapped method again. Its '
         'admitted takes sheet references, not cells. Build the scoped copy: receipts and custody are the '
         "system's part, and the system gives each Episode a store holding only its own records and what it "
         "was handed; the ledger copy shows what that custody holds. The experimental-activity copy's "
         'rebuild and read-back fit only a total store built as a subclass of its rate store: they make the '
         'store main_binding names as factory(store, run_id) and call its populate(context, arguments, key) '
         'and fact_cells.\n'
         'Scope: only stores whose provider begins with literature.a105. take part, and a save by any other '
         'store runs unchanged. The wrapper is applied to the measurement-family stores, the subclasses of '
         "LiteratureRateRepository (and the base class's own populate and populate_native); in the "
         'evolutionary copy the aggregation store is such a subclass, so its saves register as scoring '
         "sheets. The grading stores of both copies, and the experimental copy's aggregation store, are "
         'separate classes on the scoped store that keep their own current table with the same family_use.\n'
         'Fixed numbers: none. The provider prefix is a scope, not a number.',
 'with': ('admitted', 'current_scoring_sheets', 'current_sheet_refs'),
 'shows': 'import json\n'
          'from types import SimpleNamespace\n'
          'from function_library.literature.evolutionary_history_evidence_literature_sheet_policy import '
          'SCORING_PROVIDER, family_use, main_plans\n'
          "older = family_use(SCORING_PROVIDER, {'assertion_ref': 'claim_1', 'comparison_ref': None, "
          "'experiments': ['e1']}, None, {}, None, None)\n"
          "newer = family_use(SCORING_PROVIDER, {'assertion_ref': 'claim_1', 'comparison_ref': None, "
          "'experiments': ['e1', 'e2']}, None, {}, None, None)\n"
          'print(older == newer)\n'
          "main = SimpleNamespace(provider=SCORING_PROVIDER, components=('overall',))\n"
          "total = {'provider': SCORING_PROVIDER, 'arguments': json.dumps({'assertion_ref': 'claim_1', "
          "'comparison_ref': None, 'experiments': [{'experiment_ref': 'e1', 'metrics': {'overall': "
          "'chosen_cell'}}]}), 'receipt': json.dumps({'custody': 'owned'}), 'current_status': 'current'}\n"
          "gradings = [{'arguments': json.dumps({'experiment_ref': name})} for name in ('e1', 'e2')]\n"
          "print(main_plans([total], gradings, main, 'claim_1', None, None, None))\n"
          "print(main_plans([{**total, 'current_status': 'unavailable'}], gradings, main, 'claim_1', None, "
          'None, None))',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_sheet_updates.py',
              'the copy that leaves custody to the scoped store: _rows reads its two tables unfiltered; '
              "_register takes custody and the scoring sheet's producer from store.receipt; publication has "
              'no replay; admitted takes sheet references; current_scoring_sheets reads with the context as '
              'it is'),
             ('literature/experimental_activity_evidence_literature_sheet_updates.py',
              'the copy that keeps custody in its own tables: rows selected by run and Episode id; the '
              'possessed column and _context, _refresh_main and current_scoring_sheets widening the '
              'references each step may read; _replay_publication and _retain_publication; admitted takes '
              "cells and finds the child's registration by its Episode id"),
             ('literature/evolutionary_history_evidence_literature_sheet_policy.py',
              'family_use, main_binding, main_plans, includes_grade; its comments give the reasons (a '
              'partial about another quantity does not withdraw the measurement; missing bindings stay '
              'explicit)'),
             ('literature/experimental_activity_evidence_literature_sheet_policy.py',
              "the same policy line for line, without the two comments, naming the experimental copy's "
              'aggregation store in main_binding'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              "__init_subclass__ wraps populate and populate_native of every subclass; the base class's own "
              'two are wrapped at the bottom of the file'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              'the same wrapping; receive_cells records the cells a child handed up and then calls admitted'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'a subclass of the rate store, so its saves register as scoring sheets; '
              'current_annotation_cells takes the overall cells from current_scoring_sheets'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              "family() keys the grading store's own table of current sheets with the policy's family_use"),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'the same family() over the same family_use'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              "family() keys its table of current totals with the scoring provider's family_use; its "
              'operation description asks for one assessment per experiment and keeps missing values '
              'explicit'),
             ('literature/literature_a105_aggregation_prompt.py',
              'the Episode is told that saving or revising a grading updates the total and not to pick '
              'another action to refresh it')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_sheet_updates/publication/saving_a_sheet_refreshes_what_was_calculated_from_it_by_code.py',
               'The mechanism this lesson rests on: the save, the registration, the reruns of dependents, '
               'the rebuild, the unavailable mark and the refused cycle.'),
              ('literature/lessons/evolutionary_history_evidence_literature_aggregation_storage/LiteratureA105AggregationRepository/saving_a_graded_experiment_updates_the_main_sheet_in_the_same_step.py',
               "The total's side of the rebuild: why the Episode above spends no choice on refreshing it."),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               "The grading sheet's question (experiment, claim, kind, quantity and measured effect) and the "
               'store that keeps one current sheet for each.'),
              ('literature/lessons/experimental_activity_evidence_literature_aggregation_storage/family/the_question_of_an_aggregation_is_its_claim_and_comparison_not_its_experiments.py',
               "The scoring sheet's question, its claim and comparison but not its experiments, and the "
               'store that keeps its current sheet.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'The same choice of who keeps custody, made for the stores whose saves this code wraps.'))}
