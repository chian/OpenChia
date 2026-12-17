LESSON = {'topic': 'A protein read from a coding feature call, kept with the map of every residue back to the original '
          'sequence',
 'use_when': 'a head that works out what a protein is needs the protein of a gene call, and whatever it finds on the '
             'protein has to be placed back on the original sequence',
 'files': ('task.py',),
 'says': "translate_feature_call(ctx, feature_ref=, code=) joins the letters of the feature call's segments in the "
         "order of their positions, translates the whole stretch in frame 0 on the feature's strand (on - the "
         'reverse complement), and keeps in one transaction the native result, its grading, a source and a context '
         'for the translation, the protein as a product record carrying a mapping (three letters of the original per '
         "residue) and a footprint, and the grading as a data product. It returns the protein's product reference, "
         'its length, the number of stop codons inside it, and every reference kept. The translation is never '
         'refused for looking wrong: a call with no start codon, no stop codon or an inner stop is translated as it '
         'stands, because a feature call may be wrong and that is a fact for the caller; a stop at the end is left '
         'out of the protein and of its mapping, an inner stop stays as *, and an alternative start codon gives its '
         "ordinary amino acid, not M. Grading follows the translation in the same unit and is nobody's choice. "
         'Nothing is caught: a failure after a passed check (a feature of one stop codon only has no residue) is the '
         "unit's failure. Pass the request through check_translation_request first."}
