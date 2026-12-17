LESSON = {'topic': "What a MetaCATS job is built from: the groups, the target, the sources and the alignment's columns, read "
          'from records',
 'use_when': 'building the groups of an analysis by code from a held alignment of a target with reference sequences '
             'of product candidates',
 'files': ('task.py',),
 'says': 'plan(reader, alignment_ref) reads the held alignment product and the sheet of its source and returns the '
         'target, the groups, the source and query references, the alignment artifact, the columns and the conserved '
         "sites; it raises ValueError with the product's problem code if the product is not held or not of kind "
         'multiple_sequence_alignment. The groups are built by code (build_groups): one per candidate with at least '
         'two reference sequences, the target in none, because the service would make a sequence of no group a group '
         'of its own. The alignment file is not opened, so the head, which holds only records, can call it. Building '
         'the groups by code and not by the model makes the same alignment give the same analysis whoever asks.'}
