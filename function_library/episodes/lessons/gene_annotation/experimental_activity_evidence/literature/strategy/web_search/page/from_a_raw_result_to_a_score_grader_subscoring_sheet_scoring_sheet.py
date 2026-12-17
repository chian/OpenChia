LESSON = {'topic': 'From a raw result to a score in three steps of code: a grader that states facts, a subscoring '
          'sheet per kind of evidence that judges them on one scale, and a scoring sheet that adds the kinds '
          'so that a kind not measured erases nothing',
 'use_when': 'turning the raw outputs of several different tools, tests or experiments into one score per '
             'candidate answer; deciding where thresholds and judgements belong, how results on different '
             'scales are made comparable, and how kinds of evidence are merged so that a kind not yet '
             'measured neither adds nor takes away',
 'files': ('credit.py',
           'task.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py'),
 'says': 'Every raw result reaches a score in three steps, all code, each doing one thing. A grader, one for '
         'each tool or kind of experiment, states the facts of one result as the tool or the paper gives '
         'them and judges no number against a limit: no threshold of how good a result is, no overall grade, '
         'and a value that was not given is unknown, never 0 and never read as met or unmet. A converter '
         'puts those facts on the subscoring sheet of the kind of evidence they bear on and judges them '
         'there, onto one scale: every threshold and every judgement of how good a result is lives on this '
         'side, in one place where it can be read and corrected with experts. A scoring sheet per question '
         'then merges the subscoring sheets by adding them, so a kind that was never measured adds nothing '
         'and takes nothing from what the others established. Build this whenever quite different tests '
         'speak to the same question.\n'
         'Why three steps. Quite different experiments evidence the same thing, and one result can bear on '
         'several questions, so the sheet that judges is classed by what is evidenced, not by which tool '
         'ran, and the grader stays a plain record any question can read. A database search report is graded '
         'once, by the one grading every Episode that searches shares, and three converters read such a '
         'sheet for three questions: the claims about the features of the sequence, the claims about its '
         'organism, and the candidate annotations; the feature calling Episode reads its searches for the '
         'first two, the sequence homology Episode for the last two. A new question needs a new converter, '
         'not a new run and not a changed grader. The subscoring step is where raw scales meet (a share of '
         "k-mers, a lineage score, a gene finder's confidence, an alignment's subscore, a dissociation "
         'constant) and where many statements of one test count once: the hits of one place in a search are '
         'one statement with one value, judged as a ranked list by its top hit, how far the ranking agrees '
         'with it and how closely its taxa sit. Each sheet carries a weight so that a strong result of any '
         'kind counts about the same: one over the value a strong result of that sheet typically has, for '
         'candidate taxa and candidate annotations; 1 for the feature calls, whose values are already shares '
         'near 1 for a firm result. A test speaks only of what it can measure: an index of viruses says '
         'nothing for or against a bacterium.\n'
         "How each example adds. Feature calls: a call's support S is the sum over tests of weight times "
         'values, worth S/(S+1), plus what lies within it. Candidate taxa: the weighted values summed along '
         "each candidate's lineage. Candidate annotations: the weighted sheet values summed, a sheet being "
         'the sum of its tests (the largest per dataset). A claim checked in papers: in each class the '
         "claim's predicate needs, support and opposition are averaged within each group of dependent "
         'results and summed over the independent groups; over the classes, rows that rest on one dataset or '
         'one source are averaged as one unit and the units summed; the net is scored tanh(net / 2); a '
         'needed class with no result is a row of status unknown that never enters the score, neither as 0 '
         'nor as opposition. Scores go up with a status, measured, measured as zero or unknown, and an '
         'unknown number is left out rather than written as 0; the parent that merges independent heads '
         'takes a head of unknown status as a factor of 1 in its offset product.\n'
         'When the other choice is right. A pure multiple, which a missing part rightly zeroes, is for a '
         "part the answer cannot do without: an annotation's score is multiplied by the score of the feature "
         "call it sits on and by the organism's factor, because an annotation cannot be better than the "
         'feature it sits on and the organism alone earns it nothing; with no organism held the score is 0. '
         'Credit, which measures progress and not the answer, counts a missing kind as not yet settled: the '
         "page's credit is the rise of the mean resolution over every class the claim needs, a class with no "
         "row counting as unresolved, while the claim's score leaves that class out; the two are read from "
         'the same sheet and never read each other. Where one handed-in file is read by one stand-in judge, '
         'as in the answer_question example, there is one kind of result and no subscoring sheet: code '
         "tabulates the judge's yes-or-no answers into a share, and the credit adds half of that share to "
         "the half the report's points earn, so a file not yet judged adds 0 to its half and takes nothing "
         'from the other.\n'
         'All three steps run by code, with no model choosing whether or when: on the go that brings the '
         "result, or, for a paper, on the page's next go, which code makes the sheet update whenever leaf "
         'records are not yet grouped. No model is asked between a graded result and its score but in one '
         "place: before a search's hits become claims about the features, one model call per place sorts the "
         "hits' annotations into calls by what they indicate and answers with group numbers only, because "
         'which annotations name the same thing is a judgement of meaning that a comparison of wording gets '
         'wrong. The fixed numbers sit inside scoring code and no decision of an Episode turns on them: the '
         'sheet weights (settings that trade how much one kind counts against another), S/(S+1), the divisor '
         "2 and the parent's offset. A sheet with no stated weight raises, so a new kind is not scored until "
         'its weight is stated, and in the sheets of feature calls and of candidate taxa the same test held '
         'twice raises.',
 'seen_in': (('episodes/gene_annotation/feature_calling/task.py',
              'prodigal_find_genes and cmscan_find_rna_genes: one tool run is one unit that runs, grades and '
              'keeps; no model step stands between the run and its grading'),
             ('tools/prodigal_gene_calls.py',
              'prodigal_gene_calls: the run, the grader, the converter and the keeping in one transaction; '
              "both gradings are kept beside the run's source, where every later reading finds them"),
             ('gene_annotation_episode/prodigal_grader.py',
              "the grader: per gene its interval, strand, edges, protein and the finder's own confidence and "
              'score, and no overall grade'),
             ('grading/prodigal_calls.py',
              'the converter: each gene one statement, a call or a claim by the ends it states, with one '
              "value (confidence / 100); on import it enters its reader and its family's weight (1.0) into "
              'the scoring sheet; findings under different genetic codes are alternatives and never add'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              'extract: the fetch, the grading of the report and the keeping of its claims follow one '
              'another in one go'),
             ('tools/bvbrc_blast_search.py',
              'fetch_and_grade_search: the one grading of a search report, the same for every Episode that '
              'searches'),
             ('grading/sequence_homology_evidence_blast_database_grader.py',
              'the grader of a database search: the facts of every hit and alignment and what the database '
              "says of each hit; no function is inferred from a hit's title"),
             ('tools/blast_claim_keeping.py',
              'keep_blast_claims and keep_taxon_claims: one graded search read by two converters, one for '
              'each question; same_calls: before the feature converter, one model call per place sorts the '
              "hits' labels into calls by meaning and answers with group numbers only"),
             ('grading/blast_claims.py',
              'the converter for the feature calls: the hits of one place are one statement and the place '
              'carries one value; reading a hit list is judged here, not in the grader'),
             ('grading/hit_list_claim.py',
              "claim_value: the top hit's value x run / (run + 1) x the taxa factor, the one judgement of a "
              'ranked hit list that the converter for the feature calls (blast_claims.claim_bit) and the '
              'sheet of candidate annotations (differential_credit.test_value) share; the converter for the '
              'organism values a taxon by its best hit instead (search_taxon_claims)'),
             ('grading/search_taxon_claims.py',
              'the converter for the organism question from the same graded search: one claim per taxon its '
              'hits name, the values of one search summing to at most 1'),
             ('grading/feature_candidates.py',
              'the scoring sheet of feature calls: feature_tests reads every held graded source through the '
              'readers the converters entered; target_table adds weight x values into S per slot, worth S / '
              '(S + 1), plus the slots within it; a test that found nothing is a test with no row; a family '
              'with no stated weight raises'),
             ('episodes/gene_annotation/feature_calling/credit.py',
              'importing the converters enters them; held_table is the one sheet the credit, the answer and '
              'the return all read'),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              'the summary reads held_table once: target_findings, the feature calls with their scores that '
              'the return sends up, and the genetic code held, come from the same table as the credit'),
             ('episodes/gene_annotation/feature_calling/messages/final_to_parent.py',
              'each feature call goes up with its score and the facts of its rivals; the graders stay below'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'kraken2_classify, genomad_classify, vitap_assign: each one unit that runs and grades by the '
              "library's one function"),
             ('tools/kraken2_classification.py', 'kraken2_classification: run, grade and keep in one unit'),
             ('grading/kraken2_grader.py',
              'the grader: per taxon the k-mers of its own and of its clade, with no threshold and no '
              "judgement; how much a count is worth is the scoring sheet's"),
             ('grading/taxon_candidates.py',
              "the subscoring readers (_kraken2, _genomad, _vitap) put each tool's sheet into values that "
              "sum to at most 1 per test; SHEET_WEIGHT is one over each sheet's typical strong value; "
              "target_table adds the weighted values along each candidate's lineage; a test measures only "
              'the part of the taxonomy its database holds; search claims add and never admit a candidate'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'held_table and credit read the one scoring sheet'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/task.py',
              'extract: the same grading of the report, the taxon claims kept from it, in the go that '
              'fetches it'),
             ('grading/scoring.py',
              "compile_native_sheet: a hit's value, the subscore of its alignments over the target's "
              'regions, from 0 to 1'),
             ('grading/candidate_measurements.py',
              'the converter for the annotation question: _read reads every held graded source by its '
              "sheet's schema (search, profile scan, pairwise, alignment, clustering, conserved-site report) "
              'into one value per candidate per test; a label of ignorance names no candidate; a hit never '
              'asked for its function is counted as not asked, apart from one asked that has none'),
             ('grading/differential_credit.py',
              'test_value, _sheet_value and SHEET_WEIGHT: a subscoring sheet is a kind of test, its value '
              'the sum over its tests (the largest per dataset), and the score the sum of the weighted sheet '
              'values'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "held_candidate_table: the credit and the candidates' scores read from one table"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'each candidate goes up with its score; its measurements stay below'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/credit.py',
              "fill_scoring_form: what a passage reports is filled into the grader's own input form, quoted "
              'and checked; no judgement is made here'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'update_sheet: on the go after a leaf returns records, code groups them into graders, '
              'finalizes them and updates every sheet in one step; no model is asked'),
             ('literature/literature_identity.py',
              'group_leaf_records: one experiment in one document is one grader, merged by default and split '
              'on a stated identity conflict'),
             ('literature/literature_page_update.py',
              'page_update: per grader its merged record, then GRADERS[type], then CONVERTERS[type], then '
              'relevance and who was measured for each claim; then the subscoring rows, the main sheet and '
              'the axis output, all in the same step'),
             ('literature/literature_spr_criteria.py',
              'each criterion with its question and rule; missing information is never read as met and never '
              'as unmet'),
             ('literature/literature_spr_grader.py',
              'the grader: statuses of the yes-or-no facts; every number that would be compared with a limit '
              'is recorded for the sheet with its references, unjudged'),
             ('literature/literature_spr_converter.py',
              'the converter: judges those numbers against its expert-review constants into graded degrees '
              "and puts the result on the ligand_binding sheet's scale"),
             ('literature/literature_row.py',
              'the first merger: one subscoring row per class of what an experiment shows and per claim, '
              'support and opposition from the independent groups of its results'),
             ('literature/literature_resolution.py',
              'row_weight and row_resolution: the weight that feeds the score and the resolution that feeds '
              'the credit, judged from the same criteria and never mixed'),
             ('literature/literature_main_sheet.py',
              'merge_main, the second merger: one row per class the claim needs; a class with no subscoring '
              'row is a placeholder of status unknown with no scores'),
             ('literature/literature_axis_output.py',
              '_score: a row of unknown status never enters the score, neither as 0 nor as opposition; the '
              'credit is the mean over the needed classes, a missing class counting as unresolved'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit.py',
              'credit: the most any sheet update has reached, while the score follows the latest update'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/final_to_parent.py',
              'only the scores and the controlled features of the rows go up; graders and converted results '
              'stay in the page'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "each head's rows are read with their status (measured, measured as zero, unknown); an unknown "
              'number is absent, never written as 0'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              '_line and annotation_score: a head of unknown status takes a value of 0, a factor of 1, in '
              "the offset product; the organism's factor and the feature call's score are pure multiples; "
              'organism_table reads the same graded sources and taxon claims the heads kept'),
             ('episodes/gene_annotation/credit.py',
              'hypervolume and axis_gain: the offset product in which a head at 0 is a factor of 1'),
             ('judging/judging.py',
              "judge_file and sheet_of: a stand-in judge's yes-or-no answers about one handed-in file, "
              'tabulated by code into a share'),
             ('episodes/answer_question/credit.py',
              "credit: the judge's share added to the points half, a file not yet judged counting 0 in its "
              'half and nothing in the other')),
 'leads_to': (('literature/lessons/literature_page_update/page_update/from_finalized_graders_to_scores_in_one_awaited_call.py',
               'the three steps as the page runs them for one paper in one call: each kind through its '
               'grader and converter tables, the checks of what was asked and who was measured, then the '
               'rows, the main sheet and the score'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the first step in full for experiments in papers: what a grader records and decides, and how '
               'a number it would compare with a limit is recorded for the sheet instead'),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               "how each subscoring sheet's weight is read from its typical strong result and written down "
               'beside it, and why a sheet with no stated weight is refused'),
              ('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               'the last step for a claim in full: rows resting on one dataset counted as one unit, tanh(net '
               '/ 2), a class of unknown status left out of the score, and the credit read apart'),
              ('episodes/lessons/gene_annotation/a_two_level_scoring_sheet_merged_by_code.py',
               "the other choice worked through: a parent's sheet where an annotation's score is a product "
               "with the organism's factor and the feature call's score, so a missing part rightly zeroes "
               'it'))}
