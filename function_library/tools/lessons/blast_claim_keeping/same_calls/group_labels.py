LESSON = {'topic': 'Grouping the annotations of one place on a sequence by what they indicate, with one model call that '
          'answers numbers only',
 'use_when': 'merging differently worded descriptions of the same thing into agreeing groups before counting them as '
             'evidence, where wording differs but meaning agrees',
 'files': ('task.py',),
 'says': "same_calls(model, labels) takes the labels of one place on a sequence (each a dict with 'label' and the "
         "database's 'annotations') and returns {label: group number}: labels that indicate the same thing share a "
         'group, different things get different groups, and group 0 is a label that states nothing of what the thing '
         "is (a bare position or serial name; 'conserved hypothetical protein' is not such a label and gets a group "
         'of its own). Zero or one label needs no judgement: one is group 1 and no model is called. Several are '
         "numbered from 1 and sent in one call to the model (kind 'REASONING') whose instructions say to sort by "
         'what the items indicate and not by their wording, with a schema that allows nothing but item and group '
         'numbers. An answer that does not give every item exactly one group raises ValueError, so a partial sort is '
         'never used. Use this where the likeness of descriptions is a matter of meaning that string comparison '
         'cannot settle; the grouping is what lets keep_blast_claims count the hits for one thing together.'}
