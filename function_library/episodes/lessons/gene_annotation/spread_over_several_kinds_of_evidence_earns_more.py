LESSON = {'topic': 'The offset product over evidence axes: progress on one axis rewarded linearly, the same progress '
          'spread over several axes rewarded more',
 'use_when': "merging several independent kinds of evidence, as credit or as a candidate's score, so that "
             'agreement across kinds counts for more than the same amount from one kind, and a kind with '
             'nothing yet erases nothing',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'says': '`hypervolume`, prod_i (1 + K * v_i) ** w_i - 1 with K = (1 - epsilon) / epsilon, rewards more '
         'progress on one axis linearly and lets evidence of several kinds always outweigh the same amount '
         'on one: with weights 1, one axis gives K * v, and T split over n axes gives (1 + K * T / n) ** n - '
         '1 > K * T. It is the offset product prod_i (epsilon + (1 - epsilon) * v_i) ** w_i divided by its '
         'value with no evidence, so an axis at 0 is a factor of 1 and erases nothing; a negative score '
         'discounts the others, and one at or below -1 / K raises. It is not also divided by 1 - H(0), '
         'because axis credits have no upper bound. The same arithmetic merges the axis credits into the '
         "credit and an annotation's axis scores into its score, and the two never read each other. Fixed "
         'numbers, settings that no decision of the model turns on: EPSILON 0.5, so K = 1 and a pair of axes '
         'weighs as much as a single axis (a smaller epsilon weighs agreement more); every weight 1, keeping '
         "each axis linear alone; each axis's credit unit 1.0, written into its commission so that the "
         'scales are comparable and no single axis dominates by accident.',
 'shows': 'from function_library.episodes.gene_annotation.credit import AXIS_WEIGHTS, hypervolume\n'
          'none = {slot: 0.0 for slot in AXIS_WEIGHTS}\n'
          "print(hypervolume({**none, 'sequence_homology_evidence': 2.0}))   # one axis: 2.0\n"
          "print(hypervolume({**none, 'sequence_homology_evidence': 1.0, 'experimental_activity_evidence': "
          '1.0}))   # spread: 3.0\n',
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'where the offset product sits among the other forms of agreement factor, and when a pure '
               'multiple or a share is the right form instead'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               'the credit around the axes: a product in which the organism and the feature calls multiply '
               'what depends on them'),
              ('episodes/lessons/gene_annotation/a_two_level_scoring_sheet_merged_by_code.py',
               "the score side: how the axes' rows on one annotation line are built before the offset "
               'product merges them'),
              ('episodes/lessons/choose_columns/a_part_earns_by_what_it_says_times_how_well_it_groups.py',
               'A plain product, for two measures that pull against each other, where either at nothing '
               'should leave nothing.'))}
