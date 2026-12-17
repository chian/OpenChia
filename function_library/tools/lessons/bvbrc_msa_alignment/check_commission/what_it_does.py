LESSON = {'files': ('task.py', 'messages/read_from_parent.py'),
 'says': 'check_commission(request, *, scope_subjects, sequences, options, resources, jobs) gives a list of '
         'problems, empty when the commission may go: the query must be a protein sequence of the scope; the search '
         'must be a held graded search of that query (options is msa_options); each candidate must be admitted from '
         'that search; there must be at least MINIMUM_CANDIDATES (2) distinct candidates; the resource must be a '
         'bound service; and an outstanding job of this commission is continued while another job blocks it. Each '
         'problem names the field and the choices still open, so the next try can choose among them. The '
         "two-candidate minimum is the module's own check of a commission; no other count is checked, since "
         'alignment_rows takes all the distinct sequences.',
 'topic': "the things to fix in a parent's commission of an alignment, before anything is launched",
 'use_when': 'checking a request to align the sequences of chosen candidates of a held search, and giving back each '
             'fault with the choices open'}
