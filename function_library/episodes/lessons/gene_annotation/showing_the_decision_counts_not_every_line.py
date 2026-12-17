LESSON = {'topic': "Densifying what the parent's model is shown: counts by type where the lines are not needed to "
          'decide, every line where a choice is made',
 'use_when': "the state a parent's model decides from grows with the input (thousands of parts) and must "
             'stay readable without cutting text at a length',
 'files': ('task.py',),
 'says': 'What the model is shown is densified, never cut at a length: counts where the lines are not needed '
         'to decide, every line where a choice is made. A chromosome has thousands of feature calls, and '
         "listing them at every decision would pass the model's input limit. So `decide` shows the feature "
         'calls and the genome annotation as counts per type (`feature_calls_view`, '
         '`genome_annotation_view`), while the `choices` list every feature call a step can be taken on, '
         'with what tells it apart. The return to the caller is not densified: it carries every feature '
         'call.',
 'leads_to': (('episodes/lessons/gene_annotation/the_deciders_view_dense_by_what_the_choice_turns_on.py',
               'the whole path: what each deciding model of the library is shown in full and what as counts, '
               'and why what was tried stays in view'),
              ('episodes/lessons/gene_annotation/never_a_message_cut_at_a_length_or_to_the_first_few.py',
               'why a cut at a length or to the first few is never the way to keep the view small, and which '
               'page sizes pass'))}
