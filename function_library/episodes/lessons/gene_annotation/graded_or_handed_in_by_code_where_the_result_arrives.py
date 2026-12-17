LESSON = {'topic': 'Whatever must be graded or handed in before it can earn credit is done by code on the go that '
          'brings the result, never by a choice of the model: where a result arrives, where code grades it, '
          'where credit reads it',
 'use_when': 'work must be graded, scored, judged, kept or handed in before credit can count it; deciding '
             'whether grading or submitting a result should be a step the model chooses; deciding whether '
             'grading belongs in the step that produced the result or in the parent after its children '
             'return; keeping a stop rule from ending a run while a result waits to be graded',
 'files': ('task.py', 'credit.py', 'yield_estimator.py', 'messages/internal_summary.py'),
 'says': 'Make grading and handing in a reflex of code, never a choice of the model. Credit counts progress, '
         'and if a result is graded or handed in only when a model remembers to, everything done before that '
         'step earns nothing, progress cannot be tracked, and the stop rule may end a run that holds its '
         'best work ungraded or not handed in. The test is whether a sensible run could choose not to take '
         'the step once the result is there: if none would, it is code, joined to the step that brings the '
         "result. It is there for the credit, so where the grading is the Episode's own code and not a "
         'library function, it is kept in credit.py and called by the unit that makes the result (the '
         "experimental activity head's grade_reasoning). A model may be asked inside such a step (a stand-in "
         'judge reading a file, one call that sorts candidate names by what they mean), but whether the step '
         "runs is asked of no one. What stays the model's choice is what to make: which run, which child, "
         'which query. Where the grading goes depends on where the result arrives. When the result is made '
         "by this Episode's own step (a program run, the fetch of a finished outside job), grade it in that "
         'same step: one library function runs, grades and keeps, the settling that follows from the graded '
         'sheet (joining candidate names, claims for the two leading annotations) runs after it in the same '
         'unit, and no go passes between the result and its credit. When the result comes from children and '
         'the grading needs what several returns hold together, grade it in the parent on the next go: '
         "children return only after a go ends, so the next go is the first moment the parent's code can "
         'act, and while anything returned is ungraded that go is the grading itself, taken by code before '
         'any model is asked. The page does this because one experiment can be spread over records from '
         'several reading leaves, so no leaf can grade alone (each leaf fills only the inputs a grader needs '
         'and grades nothing); the cited-report parent does it because the file handed in is built from what '
         'two kinds of child wrote and found, and is judged whole. Grading in the producing step is right '
         'whenever one step holds everything the grader reads; it is wrong for the page, whose grader is '
         "finished only where all its leaves' records are held. Where a go does pass between result and "
         "credit, keep the stop rule out of that gap: the report parent's fit adds what handing in the "
         'report as it stands could add and holds the stop while that is worth a go; the page tells its stop '
         'rule no count of what is left while returned records wait; an Episode with an outside job left '
         "running does not stop, and takes the job's continuation where it would have stopped, so the job is "
         'fetched and graded. Credit then reads what was graded, at once, from what the Episode holds: the '
         'graded sheets and sources, counted as soon as they are held, with no assessment or write-up '
         "switching them on, a child's credit shown as information and never added; or, for a file handed "
         "in, the best report handed in with the judge's reading of it. A parent receives a child's graded "
         'result as references and controlled features of the sheet, and its own credit reads the sheet, not '
         "the child's say-so.",
 'seen_in': (('episodes/answer_question/task.py',
              'go: the first branch hands in the report as it stands whenever that text was never handed in, '
              'before the model is asked anything; _hand_in writes the file, has the stand-in judge read it, '
              "and writes the best back when a worse report was judged. The model's choices stay think or "
              'find; handing in is not among them'),
             ('episodes/answer_question/messages/final_to_parent.py',
              "report_of: the file to hand in is built by code from think's sections and the findings they "
              'cite, so the result exists as text the moment a child returns'),
             ('judging/judging.py',
              'judge_file: the grading of a handed-in file, a model asked by code; a failed ask comes back '
              'said, raises nothing, and the next report is judged'),
             ('episodes/answer_question/messages/internal_summary.py',
              "where the children's returns arrive and the report text is rebuilt (report_text); every text "
              'handed in is kept in tried however it came out, so the same text is never handed in twice, '
              "and the best report handed in is kept with its judge's reading; a failed write or judge goes "
              'into needs'),
             ('episodes/answer_question/credit.py',
              "credit: reads only the best report handed in and its judge's score, so it rises on the go the "
              'report is handed in, from the first report on'),
             ('episodes/answer_question/yield_estimator.py',
              'unhanded and fit: the one go between a written report and its hand-in is covered by u, the '
              'most handing in the report as it stands could add; the stop is held while u is above the cost '
              'of a go'),
             ('episodes/gene_annotation/organism_identification/task.py',
              "kraken2_classify, genomad_classify, vitap_assign: the model's one choice is the run; each "
              "runs as one unit of the library's one function, run, grade, keep, and grading is a choice of "
              'no one'),
             ('tools/kraken2_classification.py',
              'kraken2_classification: run on the resource, grade the output into the sheet, keep the '
              'grading and one record per taxon, in that order and one unit (the geNomad and VITAP tools are '
              'built the same way)'),
             ('grading/taxon_candidates.py',
              "taxon_table and held_sources: the credit's reader of every graded sheet the Episode holds, in "
              'the order it obtained them'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'credit: the taxon credit of the held graded sheets, counted as soon as a graded sheet is '
              'held; no model step stands between a graded result and its being counted'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'prodigal_find_genes and cmscan_find_rna_genes: run, grade and keep in the unit, and the calls '
              "a scan's hits make are kept in the same unit; resume_action: while a search is left running "
              'the Episode does not stop, and once due its continuation is the only action offered'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'output_schema: once a status shows the search finished, extract is the only action offered; '
              "extract fetches, grades and keeps the claims as one unit ('nobody chooses the grading or the "
              "claims: they follow the fetch')"),
             ('tools/bvbrc_blast_search.py',
              'fetch_and_grade_search: no step stands between the fetch and the grading; a report that '
              'cannot be graded comes back once as grading_refused'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/credit.py',
              "credit: graded_unit is earned by the completed extract, so the child's credit reaches its "
              'target on the go the result is graded'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/final_to_parent.py',
              'what goes up of the graded result: graded_refs (the source, the grading, the observations) '
              'and the controlled features of the sheet, never its text'),
             ('episodes/gene_annotation/feature_calling/messages/read_from_child.py',
              "read_from_child: the graded records are taken by kind; the child's credit is information for "
              'the summary, never added'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'credit: the feature credit of the held graded sheets, those of its own runs and those the '
              'child returned, counted as soon as held'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "pairwise_blast and profile_scan: run, fetch and grade by the library's one function, then "
              'settle_annotations in the same unit; resume_action: a parked job is always finished, the '
              'Episode does not stop while one is parked'),
             ('yield_estimators/yield_control.py',
              "the forecast controller's stop rule: stop only when no offered action is worth its cost and "
              "must_continue is false; must_continue comes from the Episode's resume_action, so while a job "
              'it started is left running the controller does not stop, whatever the forecasts'),
             ('tools/annotation_settling.py',
              'settle_annotations: the joining of candidate names and the claims of the two leading '
              'annotations, run by code after every unit that keeps a graded result; no model decides '
              'whether it runs'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/task.py',
              "extract: fetch and grade, keep the taxon claims, then settle_annotations for the commission's "
              'scope, one unit; extract is the only action once the search is finished'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/task.py',
              'extract: the alignment fetched and graded by tools/bvbrc_msa_alignment.extract, then the '
              'annotations settled, in one unit'),
             ('tools/bvbrc_msa_alignment.py',
              'extract: fetch and grade in the same unit; a fault of the grading returned once as '
              'grading_refused'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_metacats/task.py',
              'extract: the table fetched and graded by tools/bvbrc_metacats_search.extract, then the '
              'annotations settled, in one unit'),
             ('tools/bvbrc_metacats_search.py', 'extract: fetch and grade in the same unit'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/task.py',
              'cluster is a try and nothing is graded; the model chooses which held try to commit, and '
              'commit_clustering grades it and settles the annotations in the same unit; that the grading '
              "waits on the model's commit is the part not to copy: built anew, each try is graded on the go "
              'that made it'),
             ('tools/all_vs_all_run.py',
              'commit_clustering: the committed clustering graded into the cluster sheet and kept as the one '
              'graded test the parent reads'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/credit.py',
              'credit: graded_unit only for the committed, graded clustering; tries neither add nor dilute '
              'it'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_child.py',
              "read_from_child: graded_refs are what this Episode's credit reads; the child's credit is "
              'never added'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              'credit: the differential credit of the held graded sources, counted as soon as a graded sheet '
              'is held; no assessment or reasoning commit switches it on or off'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              "the leaf: the model names the method a passage reports and fills that method's grader inputs "
              "with quotes; it grades and judges nothing, and code picks the grader by the record's type"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              "where the leaves' records arrive: unused_leaf_record_refs, the records the latest sheet "
              'update did not group, and sheet_update_credits, the credit of every update'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'offered_actions and decide: while a returned record is ungrouped the only action is '
              'update_sheet and decide returns that tool call itself, with no model asked; update_sheet '
              'groups the records into graders, grades, converts and updates sheets, scores and credit in '
              'one step'),
             ('literature/literature_row_contract.py',
              'the rulings at the head of the module: the facts of one experiment may be spread over many '
              'chunks and tables, so several leaves contribute to one grader; the page finalizes each grader '
              'and updates the sheet, the scores and the credit in the same step; the leaves are extractors '
              'only, and the levels above the page only receive credit and scores'),
             ('literature/literature_identity.py',
              'group_leaf_records and finalize_grader: records of one paper and one kind of experiment '
              'become one grader, which is why the grading waits for the page'),
             ('literature/literature_page_update.py',
              'page_update: every finalized grader graded and converted, and the subscoring rows, the '
              'scoring sheet, the scores and the credit updated in the same call'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit.py',
              'credit: the most any sheet update has reached; what a leaf read or stated earns nothing until '
              'it is on the sheet'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/yield_estimator.py',
              'items_remaining: no count of what is left while returned records wait for the update, so the '
              'list running out cannot end the page before they are graded'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/final_to_parent.py',
              'what goes up: the credit, the scores and controlled features of the latest update, and the '
              'references of the sheet states; the records and graders stay'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/credit.py',
              'credit: the evidence gained on the sheet states the page returned, counted on the go the page '
              'returns; nothing the model writes turns it on or off (the strategy and literature levels read '
              'the same way)'),
             ('literature/literature_strongest_evidence.py',
              "evidence_gain: the credit's reader of the persisted sheet states, at every level above the "
              'page'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'reason: a model-chosen interpretation whose grading sheets are committed with it in the same '
              'unit, through credit.grade_reasoning'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grade_reasoning: the grading of an interpretation kept in credit.py and called by the unit '
              "that makes it; credit: reads the sheet states the literature chain returns, and reason's max "
              'potential is 0 here')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/grading_and_settling_run_in_the_same_go.py',
               'the first case as a single point: a result graded, its names joined and its claims made by '
               'code in the unit that produced it'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/graded_by_code_on_the_go_after_records_return.py',
               'the second case in full: a parent whose next go after records return is the grading itself, '
               "with no model asked, and how the page's list is kept from ending it while records wait"),
              ('episodes/lessons/answer_question/grading_and_handing_in_done_by_code.py',
               'the handing-in case in full: a report built, handed in and judged by code on the next go, '
               'and the one amount the stop rule adds while a written report waits'),
              ('yield_estimators/lessons/yield_control/ForecastYieldController/started_work_pending_units_refusals_and_outages.py',
               'how a forecast stop is held while a job an Episode started is still out, so its result is '
               'fetched and graded'))}
