LESSON = {'topic': 'Keeping a finding only when its quote is words of the text it names',
 'use_when': "findings must be exact quotes with where they are from, and a model's copy may differ from the "
             'page in spacing, marks or capitals',
 'files': ('task.py',),
 'says': "What the model keeps from a part is a list, each entry what the words show, the quote, the page's "
         'address, its title and how much of the need the words show from 0 to 1. Code checks each quote '
         'against what was brought for that address: every part of the page read so far, parts that touch '
         'joined, and what a search said of the page. The comparison is by letters and digits in order, so '
         "spacing, a line's hyphen, markdown marks, a ligature and a capital at the start do not make the "
         "page's own words another text, and the finding kept holds the words as the page has them. A quote "
         'that joins two places, or changes or leaves out a word, is refused, and the refusal says the '
         'longest run of the quote that stands there and on which side the quote parts from it. A refused '
         'answer is a go the run spent: it counts, so a run whose every answer is refused still ends by its '
         'own stop rule.',
 'leads_to': (('model_asking/lessons/model_asking/form_and_check/entries_of_a_list.py',
               'how the check is wired into the answer: one form for each kept entry, and the then= that '
               'refuses a quote not found, naming the entry, and hands back the entries as admitted'),
              ('model_asking/lessons/model_asking/Rejection/a_refused_answer_is_a_go_spent.py',
               'what a go returns when its answer is refused, how the next go is shown what it gave and why, '
               'and why that go is not marked nothing_done'),
              ('literature/lessons/literature_leaf_extraction/keep_leaf_record/every_stated_value_is_quoted_and_the_quote_is_found_once_by_code.py',
               'the variation where a quote must point to one place: it must occur exactly once, its span is '
               'kept in bytes, and a value whose quote only implies it is kept with a support word rather '
               'than refused'),
              ('episodes/lessons/answer_question/find/never_code_that_looks_for_words_to_decide_what_counts.py',
               'why exact words are matched only where the task is itself about exact words, as a copied '
               "quote is: what a finding is worth is the model's bears, and the quote check only tells "
               'whether words were copied'),
              ('episodes/lessons/choose_columns/fill_cells/words_that_belong_to_one_source_and_to_no_other.py',
               'What to check besides when several similar sources are compared: whose words they are.'))}
