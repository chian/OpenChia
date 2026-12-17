LESSON = {'topic': 'What a decider that reads no text is shown each go: the parts left with their scores, what each '
          'child brought, the sheet, and its own yield',
 'use_when': 'choosing what to show a model whose one decision is which part of an input a child reads next, '
             'when the model itself reads none of the input',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'The decider is shown the commission (the objective word and its meaning, the task, the proposed '
         "annotation), the relation the claim states, the paper's assignment and the credit's definition. It "
         "is shown what has happened: its last outcome; each child's return (slot, credit, counts, the part "
         "or windows it was handed, the methods its records name); the paper's length in bytes and the byte "
         'windows the returned records already cover, each with its method and slot; the record references; '
         'and the latest sheet update (state references, number of graders, scores, credit channel, row '
         "features). It is shown what is left: the parts not yet read, those used up, the measuring model's "
         'assessment over the unread parts, and each valid child with what it would read (byte ranges; for a '
         'table its parser kind and exact beginning; for report its windows in document order). Last, the '
         'time measured so far and the yield table of its own credit: the gains so far, the forecast of the '
         'next gain, the threshold and whether a stop is requested. It is shown no text of the paper beyond '
         "a table's beginning and no record's content. Its instructions say what returns to its parent and "
         'that picking a child does not end its work: only the stop rule does.',
 'leads_to': (('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               "the general rule for a decider's view: every line a choice names in full, the many as counts "
               'and measures, never a cut at a length'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/every_part_measured_once_and_chosen_with_those_probabilities.py',
               "how the measuring model's assessment it is shown is made, and what the views over the unread "
               'parts hold'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               'how the yield table and the time measured that it is shown are read from the record by code, '
               'nothing estimated and a figure not yet there shown as absent'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/its_fixed_numbers.py',
               "which numbers shape this view, and that the table's 512-character beginning and the top 3 "
               "cut it by length and by position, so a designer shows each part's measures and byte range "
               'instead'))}
