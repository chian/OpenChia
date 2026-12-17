LESSON = {'topic': 'On the go that fetches the result, code names the hits, grades the report into its sheet, '
          "converts the sheet into claims about the searched sequence and keeps them, so the parent's "
          'scoring sheet reads them with no further call',
 'use_when': "a job's result must be graded before it can earn credit or show progress, and the graded facts "
             "must be converted into statements that another Episode's scoring sheet merges with the results "
             'of other tools',
 'files': ('task.py', 'credit.py'),
 'says': 'Extract is one unit and nobody chooses what follows the fetch: what must be graded to earn credit '
         'and to track progress happens automatically. In order: the report is fetched; its hits are named '
         "by the service's data API in batches of 100, highest bit score first (this Episode's order, since "
         'its programs search with nucleotides), until a batch admits no new product and moves no '
         "candidate's score by more than 0.01, or all are named; the grader puts the report, with those "
         'names as reference metadata, into the database sheet of the searched sequence, and refuses a '
         'report of another sequence or another database; the converter turns the sheet into the claim sheet '
         '(each place on the sequence where hits say the same of letters they share, its hits blocked by the '
         'call they make, and one value for the place by the hit-list rule: its top hit times how far the '
         'ranking agrees with it before a different call times how closely the taxa of that run sit '
         'together, a simple example of coherence) and into the taxon claim sheet of the same hits for the '
         'organism side; both are kept as graded sources, and the feature records of the sequence are '
         "settled. The one model call is inside the converter, fixed by code: per place, the hits' "
         'annotations sorted into groups that mean the same thing, because names differ in wording. Grader '
         "and subscoring run here, in this Episode's go; the scoring is the parent's: its sheet of feature "
         'calls reads the claim sheets of every tool and weighs them by family, and the taxon sheet is read '
         "by the organism's scoring. The graded term of this credit is earned on the same go, so progress is "
         'counted the moment the result is held.',
 'leads_to': (('episodes/lessons/gene_annotation/sequence_homology_evidence/a_hit_list_claim_valued_by_its_top_hit_run_and_taxa.py',
               "the hit-list rule each place's value comes from, as a formula, and why it reads a ranked "
               'list as an expert does'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the three steps of code from a raw result to a score, of which this go makes the first two, '
               "and how the parent's scoring sheet weighs these claims with other kinds of evidence"),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'where grading goes in the other circumstance, when a result comes from several children and '
               'can only be graded by the parent on its next go'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/fetched_graded_and_kept_in_the_one_extract_go.py',
               'the same extract adjusted for a parent that ranks candidate annotations: hits named in the '
               'order of the value its credit reads of each, and the graded sheet settled into those '
               'annotations'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "where the taxon claims this go keeps are counted: the root's code scores them on its own "
               'sheet of candidate taxa, so a search earns on the organism side with no commission of the '
               'organism Episode'))}
