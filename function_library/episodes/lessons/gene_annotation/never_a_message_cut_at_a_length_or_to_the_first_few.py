LESSON = {'topic': "Never built: a message between Episodes, or what an Episode's model is shown, made smaller by "
          'cutting its text at a number of characters or by keeping the first few (or the last few) of a '
          'list; it is made smaller by meaning instead',
 'use_when': 'what a child sends up, what a parent passes down or what a deciding model is shown has grown '
             'too long (thousands of items, long pages, many goes, long lists of records) and a designer is '
             'about to shorten it with a cut at so many characters, a slice of the first ten results or a '
             'history kept as the last few goes',
 'files': ('messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/msg_to_child.py',
           'messages/internal_summary.py',
           'task.py'),
 'says': 'What is never built: a message from one Episode to another, or the view a deciding model reads, '
         'that is shortened by cutting its text at a number of characters, or by keeping the first few (or '
         "the last few) of a list. A message exists for the receiver's next decision and holds what that "
         'decision turns on; a cut by length or by position keeps whatever happens to come first, which is '
         'not that. And how much to pass on is itself a decision, which a number written in code makes the '
         'same way in every situation, where it should be made by a means that learns from what each run '
         'meets.\n'
         'Why. The line past the cut may be the very one the choice needed (the feature call a step could be '
         'taken on, the question a judge answered no, the step that already failed), and nothing tells the '
         'receiver it is missing, so it decides as if it held everything. A history kept as the last few '
         'goes lets a thing tried and failed drop out of view, and it is tried again. Where too much would '
         'be shown, the remedy is to pass the elements the decision needs, never a blind cutoff.\n'
         'The exception: a page size that only pages through all of something, losing none of it, is a '
         'practical number and is fine. One read of a web page brings a part of a given number of '
         'characters, says where it ends and how long the whole page is, and the next read goes on from '
         'there; in the answer_question example every part never read goes up to the parent as not looked. '
         "Likewise a view read in the library's windows is cut in two only when the model service refuses it "
         'whole, and the parts are shown in turn: together they are the whole view, and no size is chosen '
         'ahead. A measure that is defined on the leading two (how far a test told apart the two leading '
         'candidates, which the sequence-homology head sends up as its differentials) is not a cut either: '
         'it is a measure, and what it measures is those two.\n'
         "What is built instead: start at the receiver's next decision, let code measure the whole of what "
         'is held, and pass measures, counts, fixed fields and references. In the gene annotation tree the '
         "root keeps of an evidence head's finding every number and flag and reads its rows and claims as "
         "the head's return form gives them, so nothing of a head's is cut: what the root reads crosses "
         "whole, and the text and lists of the finding it does not read stay with the head; the root's model "
         'is shown thousands of feature calls as counts per type, while every feature call a step can be '
         'taken on is a line of the choices and every one already sent stays in the history with how often '
         'and what it earned. The sequence-homology head sends its credit, per target the ranked candidates '
         'with their scores and the counts of the hits that name none, the organisms of the hits as taxon '
         'ids with hit counts, and its records only by reference and only in the fields the root asks for; '
         'its own model sees each list of record references as its count. In the answer_question tree, find '
         'is told the findings its parent already holds, so it sends up only the new ones, whole, each once '
         '(a finding whose quoted words hold, or are held by, those of one the parent holds is the same '
         "evidence and not new); the parent's model sees per point how many findings it has, the most any "
         'shows and whether it is written, and every question the stand-in judge answered no; think, which '
         'writes the report from the findings, is given all of them whole. The same data is counted for the '
         'decision that names none of it and given whole to the one that uses each.',
 'seen_in': (('episodes/gene_annotation/messages/read_from_child.py',
              "read_from_child: of an evidence head's finding only the values that are numbers or flags are "
              "kept; annotation rows and record references are read field by field against the head's own "
              "return form, and claims as its claim form gives them; the finding's text and lists the root "
              'does not read stay with the head, so nothing reaching the root needs cutting'),
             ('episodes/gene_annotation/task.py',
              'feature_calls_view and genome_annotation_view: thousands of feature calls shown as counts per '
              'type (chosen, annotated, lost to a rival); choices: every feature call or claim a step can be '
              'taken on, one line each; history: every feature call and claim already sent, with how often '
              'and the credit earned there, never the last few'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              'RETURN_FORM and final_to_parent: credit, the controlled features and ranked candidates of '
              'each target, counts of hits not asked, without a product or uncharacterized, the '
              'differentials (per test, how far it told apart the top two candidates: a measure defined on '
              'two, not a cut), organisms as taxon ids with hit counts; record lists by reference only in '
              'the fields the root selects; its docstring: no held-record lists, no per-child rows and no '
              'prose'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'counted and reported: each list of record references the model would see is replaced by its '
              "count, and a search's functions by their number, since the candidates already hold them"),
             ('episodes/answer_question/messages/msg_to_child.py',
              'msg_to_child: find is given the findings already kept for its need, so only new ones come '
              'back; think is given every finding whole, because it writes the report from them'),
             ('episodes/answer_question/find/messages/internal_summary.py',
              'same and new: a finding whose quoted words hold, or are held by, those of a finding the '
              'parent holds already is the same evidence and is not new; every other finding kept is new and '
              'goes up, each held once; nothing is left out by its place in the list'),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'final_to_parent: every new finding whole, or one word for the whole run; every failed step, '
              'every read not read through and every stretch of a page never brought goes up under needs, '
              'with its characters'),
             ('episodes/answer_question/task.py',
              '_body: per point a count of findings, the most one shows and whether it is written; findings '
              'the report does not use, by id; every question answered no with how many versions asked it; '
              'every run and hand-in one line; view: the view read in windows only after the service refused '
              'it whole'),
             ('judging/judging.py',
              'answered_no: every question answered no, each once, with no cap; how many to show is the '
              "showing Episode's decision"),
             ('model_asking/windows.py',
              'halves, windows and window_at: a view cut in two once for each refusal of the model service '
              'and shown in turn; the windows together are the whole view and no size is set ahead'),
             ('web_reading/web_reading.py',
              'read_page: PAGE_AT_ONCE is only how many characters one read brings when none is named; '
              'end_character, characters_in_page and cut say where the next read goes on, so the size pages '
              'through the whole page and loses none of it'),
             ('episodes/answer_question/find/task.py',
              "STEPS and _context: characters and first_character are the model's to give each read, the "
              "page's length is said, read_on brings the part after the last; every step made and every page "
              'a search found is a line of what is known so far')),
 'leads_to': (('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "what is built in its place for what a child sends up: start at the parent's decision and "
               'choose what crosses, in the form that decision reads'),
              ('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'what is built in its place for what a deciding model is shown: every line a choice names in '
               'full, the many as counts and measures'),
              ('model_asking/lessons/windows/windows/read_in_windows_never_cut.py',
               'how a view too long for the model service is read in windows, cut only when the service '
               'refuses it whole, with nothing left out'),
              ('web_reading/lessons/web_reading/read_page/reading_a_long_page_in_parts.py',
               'the page size that passes: each read says where it ends and how long the page is, so the '
               'next read goes on from there'),
              ('episodes/lessons/answer_question/find/whose_decision_a_fixed_number_takes.py',
               'the test behind the exception: whose decision a fixed number takes, and why a page size '
               'takes none'))}
