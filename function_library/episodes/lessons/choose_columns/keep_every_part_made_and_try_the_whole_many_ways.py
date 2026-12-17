LESSON = {'topic': 'An answer that is a whole made of parts: make each part once and hold it, put wholes together '
          'from the parts held, and let code score every whole',
 'use_when': 'the answer is a set or combination of parts (columns of a table, trained models combined into '
             'one prediction, features of a model, sections) where making a part is slow and trying another '
             'combination of the parts already made is quick, and it is not known beforehand which parts go '
             'well together',
 'files': ('task.py',
           'credit.py',
           'messages/internal_summary.py',
           'messages/msg_to_child.py',
           'messages/final_to_parent.py'),
 'says': 'Make the parts apart from the whole. One choice adds parts, one or several: a child Episode makes '
         'the ones named, each with everything a score of any whole will need of it, and the part is held '
         'from then on and never thrown away. Another choice names held parts and puts a whole together from '
         'them, with no new search. More parts are held than the answer can have, the limit on their number '
         'binds only the whole that is handed in, and code scores every whole and keeps them all. Why: the '
         'slow work is paid once for each part, so trying one more whole costs little, and a part that was '
         'no use in one whole is still there for another. A whole that differs from the best in one part, '
         'scored under the same scoring, shows what that part is worth beside the others, because everything '
         'else in the two is the same; with the score of every part inside every whole in view, the model '
         'sees which part of the best is weakest and can make, or pick, one to take its place. What makes it '
         'work is that a part comes back complete. Here a part is a column: the child returns every cell '
         'with its entry, its category and its facts, each with the words it rests on and whether code found '
         'them, the answers to the checks, and the pages it read. Putting a table together then asks the '
         'checks of a column only when it has no answers yet, or has answers made under another scoring or '
         'of other entries; the entries, the words and the pages held are what they are then answered from. '
         'What cannot be known of a part alone is scored in the whole: the same evidence held by two columns '
         'counts once in a table, for the column that comes first, so the same columns in another order are '
         'another table with a score of its own. The other design is an answer that each new version '
         'replaces whole, as a written report is. Take that one where the parts mean nothing apart from the '
         'text around them. Take this one where a part can be made, checked and held by itself.',
 'seen_in': (('episodes/choose_columns/task.py',
              'add_columns sends only new columns to be filled; assemble names held columns by number; '
              '_assembled builds the table from the cells held and asks only for the answers that are not in '
              'hand'),
             ('episodes/choose_columns/messages/msg_to_child.py',
              'what the child is given to make a part: the columns to fill, the checks in use and what was '
              'learned so far, never the tables assembled'),
             ('episodes/choose_columns/fill_cells/messages/final_to_parent.py',
              'a part goes up complete: its cells, facts with their words, its answers to the checks, and '
              'the pages read'),
             ('episodes/choose_columns/messages/read_from_child.py',
              'the parent takes the columns and the pages as the child gave them, with what it could not '
              'settle'),
             ('episodes/choose_columns/messages/internal_summary.py',
              'columns_held numbers every column and keeps every filled cell; _scored counts a table from '
              'the parts, each piece of evidence once across it'),
             ('episodes/choose_columns/credit.py',
              'best_table picks the best whole among those of the number of parts asked for'),
             ('episodes/choose_columns/messages/final_to_parent.py',
              'the best whole goes up as the answer, and beside it every part and every whole with its '
              'score')),
 'leads_to': (('episodes/lessons/choose_columns/a_part_earns_by_what_it_says_times_how_well_it_groups.py',
               'How each part is scored inside a whole, so that the best whole is not just the one that says '
               'most.'),
              ('episodes/lessons/choose_columns/find_aspects/look_before_choosing_and_let_every_later_step_draw_on_it.py',
               'Where the ideas for parts come from before any is made.'),
              ('episodes/lessons/answer_question/credit_for_the_best_handed_in.py',
               'The other design, an answer that each new version replaces whole.'),
              ('episodes/lessons/gene_annotation/coherence_is_how_the_whole_picture_scores.py',
               'How to score a whole whose parts must also agree with each other.'),
              ('episodes/lessons/gene_annotation/an_action_that_could_be_made_again_left_out_forecast_or_taken_off.py',
               'What to do about a whole that has been put together before: the same parts in the same order '
               'under the same scoring, once every check is answered, can only give the same score.'))}
