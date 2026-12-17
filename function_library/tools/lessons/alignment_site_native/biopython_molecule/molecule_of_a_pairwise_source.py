LESSON = {'files': ('task.py',),
 'says': 'biopython_molecule(store, source, body) takes the molecule from the one retained pairwise sheet that the '
         "source's gradings hold, after checking that the sheet's saved native result is the same JSON as the native "
         "body. It raises ValueError('site_processing_model_unavailable') when there is not exactly one such sheet, "
         "ContractError('site_native_source_conflict') when the saved result differs from the body, and "
         "ContractError('site_processing_model_conflict') when the molecule is none of dna, rna, protein. The "
         'molecule is not guessed from the letters: use it so that the unit of the sites follows what the alignment '
         'was run as.',
 'topic': 'Molecule of a pairwise source',
 'use_when': 'finding whether a retained pairwise alignment was of dna, rna or protein, from the sheet saved when it '
             'was made'}
