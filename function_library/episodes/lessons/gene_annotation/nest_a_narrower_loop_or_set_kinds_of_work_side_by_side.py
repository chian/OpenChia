LESSON = {'topic': 'When to nest a child under the Episode whose decision it serves and when to set Episodes side by '
          'side as sisters under one parent that chooses between them, and what each shape does to who '
          'decides, who grades and credits, and what passes',
 'use_when': 'laying out a tree of Episodes: deciding whether a piece of work becomes a child under the '
             'Episode whose choice it carries out, a sister beside other kinds of work under one parent that '
             'chooses between them, or a tool of the Episode that decides on it; and then what each level '
             'decides, where grading and credit happen, and what goes down and comes back up',
 'files': ('task.py',
           'credit.py',
           'yield_estimator.py',
           'messages/msg_to_child.py',
           'messages/read_from_child.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py'),
 'says': 'Nest a child under the Episode whose decision it serves when carrying out that decision is a loop '
         'of its own: the parent decides what to cover, hands down one piece of it (an aim, a query, a '
         'paper, one part of a paper), the child iterates on that piece and sends back only a summary, and '
         'the parent judges its own choice by what came back. Set Episodes side by side as sisters under one '
         'parent when they are different kinds of work on the same answer, none of them a narrowing of '
         'another: different kinds of evidence about one subject, or two kinds of work that each need what '
         'the other found. The parent then chooses each go which kind is worth its cost, and it is the only '
         'place where what one sister found reaches another. Work that needs no iteration and no summary '
         'before it goes up stays a tool of the Episode that decides on it. A job at a service that queues '
         'it may still be a child of its own, for the sake of managing its time rather than because the call '
         'iterates. Nesting, as the literature chain does it. Each level holds one decision at its own '
         'grain, and its one child carries out one item of it: literature decides whether another round is '
         "worth sending and writes that round's aim; strategy writes queries and hands down one, by "
         'reference; web_search runs it and its model picks one hit; page picks one part of that paper; a '
         'leaf extracts what that part reports. Strategy, web_search and page each keep the list of their '
         'items (queries not handed out, hits not picked, parts not read), and an item handed down leaves '
         'the list, so nothing is done twice and no rule is needed for it. No level above web_search is '
         'offered a search, fetch or read tool: a paper reaches the chain only through a query the strategy '
         'wrote and web_search ran, and what it reports is graded only by code at the page. The claim tester '
         'above the chain is offered the chain and a narrower copy of itself, to be chosen when a narrower '
         'question warrants iteration. Feature calling shows the other reason to nest: its gene and RNA '
         'finders are tools, run, graded and kept within one go, while a database search, which takes '
         'minutes at a service, is a child with its own loop (estimate, launch, monitor, fix, extract) so it '
         "can be left running and come back to. Sisters, as both trees do it. The root's heads (feature "
         'calling, organism identification, sequence homology, experimental activity) each bring a different '
         'kind of evidence about one sequence, and the root, which holds no tool, chooses one commission a '
         'go with its item: which feature call goes to the homology head, which claim to the '
         'experimental-activity head. think and find each need what the other found: think works out the '
         'points, writes the report as far as the findings support it and names the evidence still needed; '
         "find takes one such goal and brings back quoted findings or one outcome word; the parent's model "
         'chooses think, or find with the goals to look for, which run at once. Work that another sister can '
         'do goes back up to the parent, which commissions that sister; nested inside the sister that found '
         "the need, it would repeat the other sister's work instead of handing the parent a piece for that "
         'sister to evaluate. A decision that spans the kinds, such as whether candidate names two sisters '
         "gave are one function, is the parent's, made where all the evidence is; among one sister's own "
         'candidates that sister decides. Who decides. A nested level decides one kind of thing: whether '
         'another run of its one child is worth sending and what it aims at. Its model is shown what each '
         'earlier child brought back, and its stop rule ends it when another round stops paying. The root '
         'chooses between kinds of work of very different cost (a claim check takes hours), so it is shown '
         'the credit of feature calling and of each axis after each return, what one more unit of each '
         "sister's credit would add now, and a forecast of gain and seconds for each kind of step, kept "
         'apart by situation; its stop rule ends it when no kind of step is worth its seconds and no started '
         'work is owed. The answer_question parent is shown no forecast: the points with their findings, the '
         "goals with how finding each came out, the stand-in judge's reading and what was done. Who grades "
         'and credits. In the nest, grading is done once, by code, where the records meet: the page merges '
         'what its leaves read into one grader per experiment on the go after a leaf returns (its three '
         'leaves, chunk, table and report, are sisters inside the nest: different ways of reading parts of '
         'one paper, whose records may describe one experiment between them). Every level above receives the '
         'scores and passes them up unchanged. Every level above the page measures one progress on the one '
         'sheet passed down and handed back, the rise of the strongest evidence over the sheet it was given, '
         "so each is paid only for what is new; a child's reported credit is shown to its decider and never "
         'added, because up the chain credit is how much more is known and how certain, not a trade in '
         'credit numbers. Sisters measure different things, so their parent says how they combine. The root '
         'reads, for each sister, whether its returned credit is standing or a rise, and multiplies the '
         "sisters' credits by how the kinds depend on each other: nothing earns before an organism is "
         'called, an annotation earns nothing before its feature is credited, and the evidence axes multiply '
         'that base by the offset product, so the order of work comes out of the credit with every step '
         'still offered. It also measures some progress itself from what several sisters returned: it scores '
         "the organism from the organism head's classifications and the taxon claims the searches of feature "
         "calling and of the homology head kept, and that sheet's credit is the organism's factor in the "
         'product, so a search earns there with no commission of the organism head; and it puts each '
         "sister's score of one annotation on one line of its own sheet. The answer_question parent reads no "
         'credit of its sisters, since what either brings counts only once it is in the report (a finding '
         'only when a section cites it): its credit is measured on the report its own code builds from both '
         "sisters' pieces, hands in and has judged, half from the points that report writes citing a finding "
         "of the point, half from the stand-in judge's score of it. What passes. Down a nest goes one item "
         "narrower than the parent's own, by reference, with the shared sheet and the papers already "
         "examined, so each run continues where the last left off. The aim is written by the parent's model "
         "where it is a judgement (a round's objective, a query's objective) and is a fixed word where the "
         'parent has not seen inside the item (the page is told evidence_location_unknown, a leaf '
         'find_applicable_evidence). Up comes the same small controlled form at every level above the '
         "leaves: the credit, the claim's scores, the features of the sheet's rows and the sheet's "
         'references. Between sisters everything goes through the parent, which turns what one found into '
         "what another is told: think's goals become find's commissions, one goal each, with the earlier "
         "runs for it and the findings already kept; find's findings, and what the stand-in judge found "
         'missing, go to think; the claims the homology head made are put by code on the line of their '
         "annotation and offered to the head that checks that kind of claim; the root's model chooses which "
         'organism candidates the homology head is told. Each sister is passed back the records it returned '
         'itself and, of what other sisters returned, only what its own item stands on: feature calling the '
         "organism head's classifications, the homology head the feature record it is commissioned on with "
         'what that names, the claim checker the claim with its records. Sisters never call each other: what '
         'one needs of another goes up in its return, and the parent decides whether to commission it.',
 'seen_in': (('episodes/gene_annotation/task.py',
              'CHILD_SLOTS: the four sister heads, each a different kind of evidence about one sequence; '
              'choices, decide and action: the root only chooses, one commission a go with its item (a '
              'feature call for the homology head, a claim for the experimental-activity head), shown the '
              'credit of feature calling and of each axis after each return, gain_of_one_credit and the '
              'forecast of each kind of step; TOOLS is empty; CLAIM_CHECKERS offers a claim one head made to '
              'the head that can check its kind'),
             ('episodes/gene_annotation/credit.py',
              "root_credit: the sisters' credits combined by how the kinds depend on each other (the "
              'organism multiplies everything, feature calling is the base, the axes multiply it through '
              'hypervolume); max_potential gives 0 to a step whose prerequisite has no credit; situations '
              "splits one kind's forecast by the situation of the step (for the homology head: the feature "
              "call's type, whether a database hit lies behind it, a first or a further commission)"),
             ('episodes/gene_annotation/yield_estimator.py',
              'the forecast stop for a parent choosing among steps of very different cost: each kind '
              'forecast on its own against the seconds it takes'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              'one commission function per sister: each is passed back the records it returned itself and, '
              "of other sisters' records, only what its item stands on (feature_calling the organism head's "
              'records; sequence_homology_evidence the custody of its feature record; '
              "experimental_activity_evidence the claim's records); sequence_homology_evidence is told the "
              "organism candidates the root's model picks; experimental_activity_evidence is told one claim "
              "another head made, with that claim's sheet"),
             ('episodes/gene_annotation/messages/read_from_child.py',
              "CREDIT_RETURNED: whether each axis head's credit is standing or a rise; organism_report and "
              'feature_report read the two heads that are no evidence axis, and read_from_child reads an '
              'axis head through its tables; numbers, flags, rows and references only'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              'where the sisters meet: organism_table scores the organism from records several sisters '
              "returned (taxon_sources: the organism head's classifications, the taxon claims of feature "
              "calling's and the homology head's searches), and its credit becomes the organism's credit; "
              "scoring_sheet with on_line puts each sister's row for one annotation on one line; passed_down "
              'is what the homology head may be told of the organism; per item, a standing credit replaces '
              'and a rise is added'),
             ('grading/taxon_candidates.py',
              "taxon_table: the sheet the root's own code scores from the organism head's classifications "
              'and the taxon claims of the searches feature calling and the homology head ran, with the '
              'credit of the whole sheet'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'the docstring and CHILD_SLOTS: gene and RNA finders are tools run within one go; the database '
              'search is a child because it takes minutes and can be left running'),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/task.py',
              "the job child's own loop (estimate, launch, monitor, fix, extract): nested for the time of a "
              'queued job, making no choice of what to search'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'a sister of the root that is also the top of a nest: CHILD_SLOTS holds the literature chain '
              'and a narrower copy of itself, CHILD_GUIDANCE says to select a child when a narrower question '
              'warrants iteration, and no search or read tool is offered'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              "credit: the head's own rise of the strongest evidence on the sheet, children's credits never "
              'added; the root reads it as a rise'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/task.py',
              'one child and one decision: send another strategy round or read a record it holds; '
              'offered_actions holds no tool that searches for, fetches or reads a paper'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/msg_to_child.py',
              "objective_of: the model writes only the round's aim from what earlier rounds brought; code "
              'passes the claim, the latest sheet states and the papers already examined by reference'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/msg_to_child.py',
              'one query by reference (search_query_ref), never its text; the model fills only what the '
              'search child should look for in its results; code passes the sheet states and every paper '
              'already examined'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/yield_estimator.py',
              'a level with one kind of child stops when another round stops paying'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/task.py',
              'write_search keeps a query as a record; the child is offered only while a written query not '
              'handed out remains, and takes one by reference'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              "decide: the search, the measuring and the page's commission are code; the model's one choice "
              'is which hit not yet picked goes to a page'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/msg_to_child.py',
              'one paper by reference, with a fixed word for an objective, since the search has not read the '
              'paper'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py',
              'sisters inside the nest: CHILD_SLOTS chunk, table and report, one chosen a go from the parts '
              'not yet read; update_sheet grades by code what they returned, on the go after a leaf returns'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/msg_to_child.py',
              "each leaf is handed one part of the page's paper (chunk or table: one candidate; report: "
              'every remaining prose chunk) with the fixed objective find_applicable_evidence, since whether '
              'the part holds an experiment is what the leaf finds out'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/read_from_child.py',
              'a leaf sends up its credit, three counts and the references of its records; the page reads '
              'the records themselves through the store'),
             ('literature/literature_identity.py',
              'group_leaf_records: records of different leaves merged into one grader per experiment, which '
              'is why grading sits at the page'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/credit.py',
              'the page earns by filling the grading sheet, and by nothing its leaves report'),
             ('literature/literature_finding_forms.py',
              'sheet_return_fields: the one controlled form the page, web_search, strategy and literature '
              'hand to their parents (web_search and strategy add the papers examined); the head returns the '
              'same finding form, SHEET_FINDING_FORM, to the root'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/read_from_child.py',
              'each level above takes from its child only the credit, scores, features and references of '
              'that form, and computes nothing from them'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/final_to_parent.py',
              'where the nest meets the sisters: the head hands the root the same controlled finding as the '
              "chain below it (credit, the claim's scores, the row features, the sheet states), combining "
              'and recomputing nothing; the root reads the scores as claim rows'),
             ('literature/literature_strongest_evidence.py',
              'evidence_gain: the one progress measured at every level above the page, against the sheet '
              'that level was given'),
             ('episodes/answer_question/goal.py',
              'GOAL: two kinds of work on one answer, each side asking the other for what it lacks'),
             ('episodes/answer_question/task.py',
              'go: one choice a go, think or find with the goals to look for, which run at once; a report '
              'never handed in is handed in and judged by code before anything is chosen'),
             ('episodes/answer_question/messages/msg_to_child.py',
              'what one sister found, as the other is told it: think gets the findings, the goals with how '
              "finding each came out and what the judge found missing; find gets one goal's need with the "
              'earlier runs for it and the findings already kept'),
             ('episodes/answer_question/messages/read_from_child.py',
              "think's pieces and find's findings or outcome word are taken; no credit of either is read"),
             ('episodes/answer_question/messages/internal_summary.py',
              "think's goals become ids find is sent on, and find's findings become ids a section can cite: "
              'the parent is where the two meet'),
             ('episodes/answer_question/credit.py',
              "credit measured on the report built from both sisters' pieces and handed in: half from the "
              "points it writes citing a finding of the point, half from the stand-in judge's score; no "
              "sister's credit enters it"),
             ('episodes/answer_question/think/messages/final_to_parent.py',
              'what think sends: points, sections and goals, and what it left unaccounted for'),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'what find sends: only findings the parent does not hold, or one outcome word, with every '
              'failure')),
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_tool_called_in_the_go_or_put_in_a_child_for_its_iterating.py',
               'the third choice in full: when a piece of work stays a tool called in a go and when it needs '
               'a child Episode of its own, decided by whether there is iterating to control'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/one_child_sent_round_after_round.py',
               'one nested level as a single point: an Episode whose one real choice each go is whether to '
               'send its one child again, and with what aim'),
              ('episodes/lessons/gene_annotation/choosing_one_commission_each_go.py',
               'the parent over sisters as a single point: no tools, one commission a go from a list rebuilt '
               'at every decision'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "how what one sister finds reaches another sister's part of the answer through the parent: "
               'scored by its code, offered for checking, or passed in a later commission'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/each_level_credits_its_own_progress_and_adds_none_below.py',
               'how each level of the nest measures its own progress and never adds the credit its child '
               'reports'))}
