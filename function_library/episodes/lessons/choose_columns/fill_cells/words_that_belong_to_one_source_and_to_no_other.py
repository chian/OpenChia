LESSON = {'topic': 'When several sources are compared, a quote counts for one of them only if it stands in that '
          'source and in none of the others',
 'use_when': 'findings must be credited to the right one of several similar sources (papers, products, '
             'samples, sites) that cite each other or share wording',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'Check whose words they are, as well as that they were copied. With one source, finding the quote '
         'in the text is enough. With several on one subject, a page about one names the others, and a '
         'sentence they all share says nothing of any one of them. So there are two checks, both by code. A '
         "page belongs to a paper only when the paper's title stands in it and so does a run of eight words "
         'of its abstract: a page that only cites the paper has the title and not the abstract. Where no '
         'abstract is given, the title alone decides. This is judged on what was read of the page so far, so '
         'a page is read from its start first. A page that holds none of the given papers, or more than one, '
         "belongs to none. And a fact counts for a paper when its words stand in that paper's own text (its "
         'title, its abstract, the pages that belong to it, and words already held as found for it) and in '
         "no other given paper's. Words are compared by their letters and digits in order, so spacing, "
         'hyphens and marks of emphasis do not turn a copied sentence into another. A fact that fails is '
         'kept and shown as not found, and the model can look for better words as long as no fact of the '
         'cell holds; once one does, the cell is filled and kept as it is. Both children of this tree tell '
         'whose page it is in the same way. The one that explores checks its words against the pages alone, '
         'not the title and abstract given, and words once found stay found whatever is read later. The one '
         "that fills then takes those words as that paper's own text with no page read, and they still count "
         "only if no other paper's text holds them. The run of eight words is a setting of the matching: "
         'shorter, and pages that share a phrase pass; longer, and a page whose abstract differs slightly '
         'from the one given fails. Where there is one source to a claim, the plain check is enough.',
 'seen_in': (('episodes/choose_columns/fill_cells/messages/internal_summary.py',
              'papers_of_page, text_of_papers and norm: which page is whose, and how words are compared'),
             ('episodes/choose_columns/fill_cells/task.py',
              "_texts gathers what counts as each paper's own text; _cells_right marks each fact found or "
              'not'),
             ('episodes/choose_columns/find_aspects/messages/internal_summary.py',
              'the same test of whose page it is; _stand checks words against the pages alone, and words '
              'once found stay found')),
 'leads_to': (('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               'The plain check, for a quote and the one page it names.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/the_same_evidence_is_paid_once_whatever_way_it_comes_back.py',
               'What to do when words that do count come back a second time.'))}
