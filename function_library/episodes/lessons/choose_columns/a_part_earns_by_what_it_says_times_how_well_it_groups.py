LESSON = {'topic': 'Score a compromise as a product of two measures that pull against each other: how much each entry '
          'says, times how well the entries sort into groups',
 'use_when': 'the best answer lies between two extremes, such as too fine and too coarse, and a score on one '
             'measure alone would push the work to one end; choosing the level of detail of categories, '
             'columns, clusters or summaries',
 'files': ('credit.py', 'messages/internal_summary.py', 'task.py'),
 'says': 'Where the best answer is a compromise, find the two measures that pull against each other and '
         'multiply them, so the highest score lies between the two ends. Here a column of a table must say '
         'something particular of each paper and must also put the papers side by side. Scored by what its '
         'entries say alone, the best column gives every paper an entry of its own and compares nothing. '
         "Scored by shared categories alone, the best column says one empty thing of all of them. A column's "
         'value is its grouping times the sum, over its cells, of amount times the share of the checks shown '
         'for the cell. amount is log2(1 + n), n the facts of the cell whose words code found in the source, '
         'the same words counting once in the whole table, so splitting one passage into many facts adds '
         'nothing: a further fact always counts more, and each adds less than the one before. grouping is 4 '
         'p (1 - p), p the share of pairs of papers in the same category, among the papers whose cell counts '
         'a fact and names a category: 0 when every paper has a category of its own, 0 when all have the '
         'same one, and most when half the pairs share. Because it is a product, adding facts cannot rescue '
         'a column that separates every paper or none. So that both can be high at once, each cell holds two '
         'things: a category in a few words, the same words for every paper in it, and an entry with the '
         "facts of that paper. The model is shown each column's sum, grouping and product, and so can see "
         'which of the two holds a column back and make a coarser or a finer one. Add measures instead where '
         'doing well on one can truly make up for the other. The numbers: 4 only puts the top of the '
         'grouping at 1. With fewer than three papers counted there is at most one pair, p could only be 0 '
         'or 1 and the product always 0, so grouping is set to 1. A column filled for only two papers of '
         'many gets that 1 too; what it costs is in the score of the table, which is the sum of its columns '
         'times the share of its cells that are filled. Keep that factor when you keep this exception. That '
         'the top lies where half the pairs share is a setting of the level wanted: half the pairs share '
         'when the papers fall into about two equal groups. Where more and smaller groups are wanted, use a '
         'form with its top at a smaller p. All of these are arithmetic of the score, the same for every '
         'column, and the model still chooses which columns to make.',
 'shows': 'from function_library.episodes.choose_columns.credit import amount\n'
          '\n'
          '\n'
          'def grouping(categories):\n'
          '    pairs = [(a, b) for i, a in enumerate(categories) for b in categories[i + 1:]]\n'
          '    p = sum(a == b for a, b in pairs) / len(pairs)\n'
          '    return 4 * p * (1 - p)\n'
          '\n'
          '\n'
          'facts = [3, 2, 3, 2, 3]\n'
          'said = sum(amount(n) for n in facts)\n'
          'own, shared, grouped = ["a", "b", "c", "d", "e"], ["a"] * 5, ["a", "a", "a", "b", "b"]\n'
          'assert grouping(own) * said == 0 and grouping(shared) * said == 0\n'
          'assert grouping(grouped) * said > 0.9 * said\n',
 'runs': 'python',
 'seen_in': (('episodes/choose_columns/messages/internal_summary.py',
              '_scored: the amounts, the share of checks shown, the grouping of each column, their product, '
              "and the share of cells filled that multiplies the table's sum"),
             ('episodes/choose_columns/credit.py', 'amount, and what a table counts for the credit'),
             ('episodes/choose_columns/task.py',
              'SCORED_HOW tells the model the product in a few words; _table_lines shows each column its '
              'sum, grouping and product'),
             ('episodes/choose_columns/fill_cells/task.py',
              'a cell that gives facts must also name its category, and _category_lines shows how the papers '
              'sort so far')),
 'leads_to': (('episodes/lessons/choose_columns/keep_every_part_made_and_try_the_whole_many_ways.py',
               'How columns scored this way are tried together.'),
              ('episodes/lessons/gene_annotation/spread_over_several_kinds_of_evidence_earns_more.py',
               'A product with an offset, for measures that support each other and where one at nothing '
               'should erase nothing.'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               'A product used for another purpose: one part is worth nothing until another is settled.'))}
