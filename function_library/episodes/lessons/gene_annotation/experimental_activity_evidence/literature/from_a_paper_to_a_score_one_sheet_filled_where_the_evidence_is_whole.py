LESSON = {'topic': "From a paper to a claim's score as one small system: one graded sheet per claim goes down by "
          'reference, is filled by code at the one level where a unit of evidence is whole, and comes back '
          'up as numbers and references from which the page and every level above it read their own credit',
 'use_when': 'laying out a chain of Episodes that searches sources, opens them, reads them in parts, '
             'extracts what each kind of measurement reports, grades it and turns it into a score for one '
             'claim; deciding at which level grading happens, what each level hands down and hands up, and '
             'how each level is credited; deciding whether what goes up is numbers and references or the '
             'found words themselves',
 'files': ('messages/msg_to_child.py',
           'task.py',
           'credit.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py'),
 'says': 'Build the chain around one graded sheet per claim, and fill that sheet by code at the lowest level '
         'that holds every piece of one unit of evidence. The claim and its sheet go down by reference. '
         'Between the claim tester and that point, each level makes one choice of what to read next and '
         'grades nothing; the levels below it only fill forms. Back up go only numbers, words from fixed '
         "lists and references: the credit, the claim's scores, the features of each sheet row, and the "
         "sheet's states by reference so that the next round continues the same sheet. From the page up, "
         'every level reads its own credit from the sheet, as how much more it holds than the sheet that '
         "level was handed; a reading leaf's credit is the share of its forms' fields it stated, and no "
         'level adds it.\n'
         'The path, step by step. The claim tester is handed one claim by reference and, when an earlier run '
         'already worked on that claim, the sheet states that run returned. It sends the literature Episode '
         "with the claim, the sheet and every record it holds; literature's model writes only the round's "
         'objective. The claim tester may also commit an interpretation of its own with its grading, but '
         'that changes neither the sheet states it hands up nor its credit. The strategy writes queries, '
         'each kept as a record of its own, and hands the search one query by reference. The search runs it, '
         'has a measuring model score every result once, and its model picks one result; code fetches the '
         'paper and commissions the page on it with a fixed word as its objective, since no one above has '
         "read the paper. The page's model chooses only which part of the paper a reading leaf takes next (a "
         'prose chunk, a table region, or the remaining text window by window); the leaf is given the '
         'relation the claim states, not an experiment type. The leaf names every method its text reports '
         "and fills, for each, the form that method's grader takes, with quotes code finds in the text; it "
         'keeps each filled form as an unchangeable record and sends up its credit (the share of the fields '
         'its forms asked that its records newly state), three counts of fields and the references of its '
         "records. On the page's next go code, with no model asked, groups every record of the paper into "
         'one grader per experiment, grades and converts each, checks what the experiment asked and who was '
         "measured against the claim, updates the claim's subscoring rows, its scoring sheet and its score, "
         "and works out the page's credit, all in one step. The page sends up its credit, the scores and row "
         'features of its latest update, and the sheet states by reference; the records and graders stay in '
         "the page. Each level above takes the latest child's sheet states as its current sheet, measures "
         "its credit on them at once, shows its model the child's credit without adding it, and hands up the "
         "scores and features unchanged. The claim tester's parent reads, of all that, the credit as a rise "
         "it adds to that kind of evidence's credit, and each claim's status, support and opposition, which "
         'it places on the line of the annotation the claim was made from; it keeps the sheet states to hand '
         'back on its next commission on that claim.\n'
         'Why grading sits at the page. One version of one experiment is one grader, and an experiment is '
         'described within one document but may be spread over several passages and tables. No leaf holds '
         'all of it, and no level above holds more of it than the page does; and once the page updates the '
         "claim's subscoring sheet, the scoring sheet, the score and the credit update with it, so no higher "
         'level has to grade. Every update regroups all the records from the sheet the page was given, so a '
         'grader whose members grow is graded again, never counted twice. Where one step holds everything '
         "its grader reads (a program's output, a fetched report), grade in that step instead; the rule is "
         'the first place where the whole unit is held.\n'
         'Why only numbers and references go up. The decision above each child is only whether that child '
         'was productive and whether another round is worth sending; the credit says that, and the row '
         'features say what kind of evidence came back and how strong it is, which is what the next query or '
         'the next round is aimed by. The answer above is a score that code builds from the sheet, so the '
         'evidence stays on the sheet and travels by reference. No paragraph a model wrote goes up: what '
         'goes up is controlled data that can be validated, and a written paragraph would be an opening for '
         "prompt injection into the parent's model. The return is made small by what it carries, never by "
         'cutting text.\n'
         'Why the page and every level above it read their own credit from the sheet. From the page up, '
         'credit is earned only by the grading sheet being filled: a written query, a picked result, a fetch '
         'or a write-up earns nothing. A reading leaf has a credit of its own, the share of the fields its '
         'forms asked that its records newly state; the page shows it to its model and never adds it, so '
         'what a leaf read earns nothing above the leaf until it is on the sheet. Up the chain, credit is '
         'how much more is known and how surely, not a trade in the credit numbers children report: the page '
         "is credited by how much its updates settled the claim's open questions (the most any update "
         'reached), and every level above by the rise of the strongest evidence in each independent group of '
         'results over the sheet it was handed. A parent that sends the chain again on the same claim with '
         "the returned sheet therefore pays only for what is new. The claim's score travels beside the "
         'credit and is never read by it, so contrary evidence may lower the score while the round that '
         'found it still earns.\n'
         'The papers examined go up from the search to the strategy and to literature, which hands them to '
         'each later round, so no paper is opened twice in one run of literature; they go no higher than '
         'literature. A round that changed nothing hands back the sheet it was given and no finding, so each '
         'level hands up the scores and features of its latest child return that carried some.\n'
         "The other circumstance. When the parent's answer is made of the found words themselves, as a "
         'report that quotes its sources, the words go up instead of references (the cited-report example). '
         "Its search-and-read child keeps each finding as the page's own words, which code checks against "
         'the text read, with how much of the need those words show, from 0 to 1, as its model judged it; it '
         "sends only findings the parent does not hold, or one word for the whole run; the parent's credit "
         'reads that number and its report quotes the words, and the report is judged whole once handed in. '
         'There no grading level sits between the reader and the parent, because what is judged is the '
         'written answer, not each measurement. Use the sheet chain where the answer is a score code makes '
         'from graded measurements of many kinds; send the words where the answer is written from them.\n'
         'The path adds no fixed number of its own: the objectives handed to the page and to a leaf are '
         "fixed words, because no one above them knows where a paper's evidence is, and the numbers of each "
         "step are taught in that step's lessons. A commission its child's form does not admit fails where "
         'the child is built; a credit that is not finite raises.',
 'seen_in': (('episodes/gene_annotation/messages/msg_to_child.py',
              'experimental_activity_evidence: the claim goes down by reference, and once a sheet exists for '
              'that claim its sheet states go with it, so the next run continues that sheet; a sheet belongs '
              'to one claim'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              "commission and literature_message: the claim tester's model fills the objective, the scope "
              "and the claim's reference, each checked against what it holds; code adds the sheet states and "
              'every record held; the return fields asked for are the sheet states and the source leads'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              'internal_summary: the sheet states the claim tester was handed are kept as '
              "given_sheet_state_refs, the latest child's states become its current sheet, and its scores "
              'and features are those of the latest child return that carried any'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/msg_to_child.py',
              "objective_of and msg_to_child: the model writes only the round's objective; code adds the "
              'claim, the latest sheet states and the papers already examined, and asks back the sheet '
              'states, the papers examined and the leads'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/task.py',
              'write_search: a query is kept as a record and earns nothing; the child is handed one written '
              'query by reference, never a paper'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              "decide and offered_actions: the search, the listing, the measuring model's scores, the fetch "
              "and the page's commission are code; the model's one choice is which result is examined next"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/msg_to_child.py',
              'msg_to_child: the page is handed one paper, the sheet states and the fixed word '
              'evidence_location_unknown; no text a model wrote reaches it'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'offered_actions, decide and update_sheet: the model chooses only which part a leaf reads; '
              'while a returned record is ungrouped the one action is the sheet update, run by code, which '
              'groups, grades, converts and updates the sheet, the scores and the credit in one step'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/msg_to_child.py',
              'msg_to_child: a leaf is handed a byte window and the relation the claim states, never an '
              'experiment type, and is asked back only its record references'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/task.py',
              'decide, action and extract: the leaf names every method its text reports and fills each '
              "method's form; it grades and judges nothing (the report and table leaves do the same over "
              'other windows)'),
             ('literature/literature_leaf_extraction.py',
              "keep_leaf_record and field_counts: the form filled is the grader's input form, every quote is "
              "found in the text by code, the record is kept unchanged, and the leaf's counts are made by "
              'code'),
             ('literature/literature_spr_extraction.py',
              "one kind of experiment: the extraction's answer form is derived from that kind's grader input "
              'form, so what a passage reports of this kind is kept in exactly the shape its grader reads'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/messages/final_to_parent.py',
              "FINDING_FORM and final_to_parent: the leaf's whole return is its credit, three counts and the "
              'references of its records'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/credit.py',
              "credit: the leaf's own credit, the share of the fields its forms asked that its records newly "
              'state (newly_stated_share); the page shows it and never adds it'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              'leaf_record_refs and unused_leaf_record_refs: the records arrive, one standing per experiment '
              'reference, and a record not yet grouped is what makes the next go the sheet update; '
              "sheet_update_credits keeps every update's credit"),
             ('literature/literature_identity.py',
              'group_leaf_records: one experiment in one document is one grader, merged by default and split '
              'only on a stated conflict; this is why grading waits for the page'),
             ('literature/literature_spr_converter.py',
              "the judgement of the grader's recorded facts against their criteria and the conversion into "
              "the class sheet's input; the grader of each kind records facts and holds no threshold"),
             ('literature/literature_page_update.py',
              'page_update: every grader graded and converted, what was asked and who was measured checked '
              'against the claim, the subscoring rows merged with the sheet the page was given, then the '
              'scoring sheet, the scores and the credit, in one call'),
             ('literature/literature_resolution.py',
              'row_weight and row_resolution: the weight that feeds the score and the resolution that feeds '
              "the credit are kept apart; credit_change is the page's credit of one update"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit.py',
              'credit: the most any sheet update has settled; what a leaf read or stated earns nothing until '
              'it is on the sheet'),
             ('literature/literature_finding_forms.py',
              'SCORE_FORM, SHEET_FEATURES_FORM and sheet_finding_of: every field that goes up is a number, a '
              'count, a word from a fixed list or a reference, and a number that is null is left out, never '
              'written as 0'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/final_to_parent.py',
              'final_to_parent: the page hands up its credit, the scores and row features of its latest '
              'update and the sheet states by reference; records, graders and converted results stay in the '
              'page'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              "sheet_state_refs, given_sheet_state_refs, scores and features: the latest page's states are "
              'the current sheet, and the finding handed up is that of the latest page that carried one; '
              'prior_page_outcomes shows the model each page as counts'),
             ('literature/literature_strongest_evidence.py',
              'evidence_gain: the credit of every level above the page, the rise of the strongest result in '
              'each independent group over the sheet that level was handed'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/credit.py',
              "credit: evidence_gain of the latest sheet states against the given ones; the child's credit "
              'is never added (the strategy and literature credit.py are the same)'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/final_to_parent.py',
              'final_to_parent: the same scores, features and sheet states passed up unchanged, with the '
              "papers its pages examined; literature's own return form leaves the papers examined out"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_child.py',
              'read_from_child: the claim tester takes the credit, the scores, the features and the sheet '
              'states, and computes nothing from them'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'credit and grade_reasoning: the same rise of the strongest evidence, read from the sheet '
              "states held; the model's own reasoning commit grades into sheets of its own, which the credit "
              'does not read, and earns nothing'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'final_to_parent: its credit, the scores and features of the latest round that carried any, '
              'and the sheet states when asked'),
             ('episodes/gene_annotation/messages/read_from_child.py',
              'experimental_activity_rows, CREDIT_RETURNED and SHEET_FIELDS: of the finding the parent reads '
              "only each claim's status, support and opposition; the credit is read as a rise and the sheet "
              'states are taken as their own field'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'claim_axis_row: those numbers are placed on the line of the annotation the claim was made '
              'from; in internal_summary a rise is added to the axis credit, and claim_sheets keeps each '
              "claim's latest sheet states"),
             ('episodes/answer_question/messages/msg_to_child.py',
              'the other circumstance: find is told that each finding becomes a sentence of the report '
              'citing it, and is passed the findings already kept for its need'),
             ('episodes/answer_question/find/task.py',
              '_admit_for and _quoted: a finding is kept only when its quote is words of a page read or of '
              'what a search said of it, and is kept as the page has them'),
             ('episodes/answer_question/find/credit.py',
              'credit: each paper counts once, by the most its distinct new findings show of the need; '
              'finding the same words again earns nothing'),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'final_to_parent: the new findings themselves go up, or one word for the whole run, with every '
              'failure under needs'),
             ('episodes/answer_question/credit.py',
              "bearing and established: the parent's credit reads how much of its point each cited finding "
              'shows; the report is judged whole once handed in')),
 'leads_to': [('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/each_level_holds_only_its_own_role.py',
               'Why this Episode is given no search, fetch or reading tool and commits no interpretation of '
               'its own, so that every piece of evidence reaches the sheet by one path.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/the_form_filled_is_the_graders_input_checked_by_code.py',
               "What the leaf's form holds besides the grader's input (the block that says which experiment "
               'it is), how each field is stated or marked unavailable, and how every quote is checked by '
               'code before a record is kept.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/records_kept_unchanged_and_regrouped_into_one_grader_per_experiment.py',
               'The rule by which the page decides which records are one experiment: which record stands for '
               'a window, merging by default, splitting only on a stated difference, and why every update '
               'regroups from the given sheet.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'Why grading is split into a grader that states facts, a subscoring sheet that judges them '
               "and a scoring sheet that adds the kinds, and how the claim's score is built from those "
               'steps.'),
              ('literature/lessons/literature_strongest_evidence/evidence_gain/above_the_grading_credit_is_the_gain_in_the_strongest_result_of_each_independent_group_over_the_sheet_given.py',
               'The credit of every level above the page worked out in full: the strength of a result, the '
               'independent groups, and why the gain over the given results is taken and not a difference of '
               'the evidence held.'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'The general rule of which this chain is one case: how what goes up is chosen from the '
               "parent's next decision, and which form the thing found takes when the parent merges it, "
               'grades it, or writes its answer from it.'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'The test for where grading goes in other Episodes, in the step that makes a result or on the '
               "parent's next go, and how the stop rule is kept out of the gap between a result and its "
               'grading.'),
              ('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               'The other circumstance, where the found words themselves go up: how code checks each quote '
               "against the text read, so that the words kept are the page's own.")]}
