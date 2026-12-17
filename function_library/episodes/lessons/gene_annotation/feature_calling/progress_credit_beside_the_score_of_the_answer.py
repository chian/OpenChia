LESSON = {'topic': 'Why this credit counts progress and is not the score of the answer, and how it differs from the '
          'credit of the child below and the parent above',
 'use_when': "deciding whether an Episode's credit should count each thing the work adds or the rise of the "
             'best task score so far, and how a parent, its child and its own parent should each be credited',
 'files': ('credit.py', 'messages/read_from_child.py', 'messages/final_to_parent.py'),
 'says': "Credit follows progress; the task score follows the final answer. The answer is each slot's score "
         '(S/(S+1) at it plus at every slot within it), returned with each call and used by the parent to '
         'score what sits on that feature; the credit is what this Episode gained in finding, refining and '
         'separating slots. Progress here is each thing the sheet gains, because the answer is a sheet of '
         'many candidates, each of which counts, built by many tests each adding a part; nothing is handed '
         'in and no one best answer stands for the run. Where one file is handed in and later versions may '
         'replace it, the other design fits: progress is a version better than the best so far, and credit '
         "is the rise of the best task score. The search child's credit is a completion credit: four units, "
         'each once, toward a finite target its commission sets, so it stops the moment that is reached; '
         "this Episode reads it as information, never into its own. The parent takes this Episode's latest "
         'credit as the base v_f that its organism credit and annotation axes multiply (v_o * (1 + S * v_f * '
         'prod_i (1 + K * v_i) ** w_i)), because annotations belong to features: none earns until features '
         'are credited.',
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/credit_is_what_the_sheet_gained.py',
               'The progress credit worked out term by term over the sheet of feature calls, and the one '
               'case in which it steps down.'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               "How the parent's credit multiplies this credit by the organism's credit and by the evidence "
               'axes, so that the order of the work (organism, features, annotations) comes out of the '
               'credit.'),
              ('episodes/lessons/gene_annotation/feature_calling/feature_calling_bvbrc_blast/credit_counts_four_milestones_each_once.py',
               "The search child's four milestones one by one, why learning that a search failed earns as "
               "learning that it finished, and how each counts only where the commission's target put it."),
              ('episodes/lessons/answer_question/progress_is_the_best_where_answers_replace_the_sum_where_work_adds.py',
               'The other design worked through: where each new answer replaces the one held, progress is '
               'only a rise of the best, and how to tell which case a task is.'))}
