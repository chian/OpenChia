LESSON = {'topic': 'Send one child to look through the sources before any part is chosen, and keep what it finds in a '
          'form that every later step can use as it stands',
 'use_when': 'parts, questions or columns have to be chosen from sources nobody has read yet: reading '
             'documents or data first, with an open question, to find out what to ask of them; what one '
             'child finds could save another from searching again',
 'files': ('task.py',
           'messages/msg_to_child.py',
           'messages/final_to_parent.py',
           'messages/internal_summary.py'),
 'says': 'Look first, with an open question, and choose afterwards. A child that fills given columns finds '
         'only what its columns ask for; this one is asked what the sources themselves say that a reader '
         'would compare, so the parent chooses columns from what is there and not from what its model '
         'expects to be there. Looking is one of the choices on every go, the first included, and earns a '
         "small share of the parent's credit by the aspects it establishes; nothing forces it to come first. "
         'One form of finding then serves four later decisions: an aspect, and for each paper its own words '
         'on it, what it has in a few words, and whether code found the words. To choose parts, the parent '
         'reads which aspects come up in which papers. To fill a part, the second child is given the '
         "aspects, and words already found count as that paper's own text, so a cell can be filled from them "
         'with no search. To change the criteria, the same words are the evidence a change may rest on. To '
         'look again, the next exploration is given what is known, and a paper already held on an aspect '
         'earns nothing when it is found again. That works because the words themselves go up, already '
         'checked, and not a summary of them: a summary would be enough to choose parts and to look again, '
         'but no cell could be filled from it and no change of the criteria could rest on it. Aspects are '
         'matched by their names, so the model that reads a page is shown the names already held and asked '
         'to use the same name for the same aspect. No child knows the other exists; the parent holds what '
         'one found and gives it to the next. Looking is worth repeating during the run, with what the '
         'parent wants explored now. Leave the first look out when the parts are given by the task.',
 'seen_in': (('episodes/choose_columns/find_aspects/goal.py',
              'the open question, and the one piece that comes back'),
             ('episodes/choose_columns/find_aspects/task.py',
              '_reading_text shows the names of the aspects held by this run and by the parent'),
             ('episodes/choose_columns/find_aspects/messages/internal_summary.py',
              '_stand and _aspects: words checked against the pages read, and papers the parent already '
              'holds not counted'),
             ('episodes/choose_columns/find_aspects/messages/final_to_parent.py',
              "what goes up: the aspects with each paper's words"),
             ('episodes/choose_columns/task.py',
              'explore is one of the choices; _aspect_lines shows each aspect with its papers and their '
              'words where columns are chosen; _revise shows the held words where a change is asked for'),
             ('episodes/choose_columns/messages/internal_summary.py',
              'aspects_of merges all explorations; _held_in makes their words evidence for a change of the '
              'criteria'),
             ('episodes/choose_columns/credit.py', 'learned: what the explorations earn the parent'),
             ('episodes/choose_columns/messages/msg_to_child.py',
              'the aspects go down to the next exploration as known, and to every filling'),
             ('episodes/choose_columns/fill_cells/task.py',
              "_texts: words the aspects hold as found count as that paper's own text")),
 'leads_to': (('episodes/lessons/choose_columns/keep_every_part_made_and_try_the_whole_many_ways.py',
               'What the parent does with the parts it chooses from this.'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "One child's evidence counted on another's result, where the two work on different kinds of "
               'evidence.'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'How to decide what a child should bring back.'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'Two children that feed each other, where one writes the answer.'))}
