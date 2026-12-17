LESSON = {'topic': 'The parent names the candidates; code takes every distinct sequence of their hits, so no one '
          'chooses how many sequences go in',
 'use_when': "an analysis's result could be moved by choosing more or fewer inputs, and that choice should "
             'not be open to the model, so the inputs are taken whole by code from what the commission names',
 'files': ('messages/read_from_parent.py', 'messages/internal_summary.py', 'task.py'),
 'says': 'An alignment takes all its input sequences. The commission names two or more candidate annotations '
         'admitted from one held graded search; code then takes every hit of that search that names one of '
         'them and carries a sequence, ordered by its value in the search, one per distinct sequence '
         "checksum (its first), each in the group of its own hit's function name, with the target always in. "
         'No number or cap is chosen by anyone, because a size that can be chosen lets an alignment earn '
         'just by dropping sequences while learning nothing new: the first alignment should already be at '
         "its right size, so the deciding model is not tempted to play with size alone (the grader's "
         'pseudocount weight is set so that a subset of a group scores no higher than the whole group). A '
         'different set of candidates is a new combination that may matter, so it can earn, but only above '
         "the best of that search's alignments; the same set again earns nothing. The plan is a function of "
         "the job's identity (the target, the search, the candidates sorted), never of the order the "
         'commission lists them in, so a later commission that continues the job plans exactly the job that '
         'was launched. The planned size (sequences, residues, longest) is shown to the model and read by '
         'the duration estimate. The hits go to the service as a feature group of their ids and the target '
         "as pasted sequence in the same job, so the service reads the hits' sequences itself and the grader "
         "checks each aligned row against its hit's checksum. The clustering Episode beside it takes the "
         'other design: its commission carries a number of sequences per candidate, within 2 to 20, which '
         "its parent's model fills.",
 'leads_to': (('tools/lessons/bvbrc_msa_alignment/alignment_rows/what_it_does.py',
               'the function that takes the sequences: which hits qualify, how they are ordered, and which '
               'candidate a sequence goes to when two candidates share it'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/what_it_is_told_and_what_it_hands_up.py',
               'the design for the other circumstance: the clustering Episode whose commission carries how '
               'many sequences of each candidate (2 to 20), and how code then picks that many'),
              ('grading/lessons/msa_alignment_sheet/grade_alignment/an_alignment_graded_against_candidate_groups.py',
               'why taking every sequence cannot be gamed by dropping some: the pseudocount weight that '
               'keeps a subset from scoring above its whole group, and the eight sequences a group needs '
               'before a column counts as conserved'),
              ('grading/lessons/differential_credit/differential_credit/re_analyses_of_held_data_earn_only_what_they_add.py',
               'how a later alignment of the same search earns only what it adds above the best one held, '
               'and a repeat earns nothing'))}
