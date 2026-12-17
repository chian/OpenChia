LESSON = {'topic': 'Bringing the feature records of a sequence in line with its candidate feature calls after a tool kept new '
          'statements',
 'use_when': 'any tool that keeps statements about the features of a sequence (calls of genes, RNAs, hits) and so '
             'may move, merge or add the candidate feature calls the Episode reasons about',
 'files': ('task.py',),
 'says': 'settle_feature_records(ctx, subject_ref=..., source_ref=...) is the step every such tool runs after '
         "keeping its statements. A tool's statements stay in its graded sheet, unaltered, as evidence; the "
         'candidate feature calls are settled from all the statements held (feature_table), and each candidate has '
         "one 'feature' record. A candidate with no record gets one, written. A candidate whose record exists keeps "
         'its reference: when the evidence moves its positions or its strand the record is changed in place, its '
         "earlier positions and strand are added to its 'changes' with source_ref, the source whose statements moved "
         'them, and its protein reference is reset; when two candidates have become one, the records of the later '
         "ones are marked with the earlier one's reference (joined_ref). A coding sequence or mature peptide that "
         'has a strand and a whole number of codons, when a genetic code is held, is translated under that code '
         '(translate_feature_call) if it has no protein yet or its protein was made under another code. It returns '
         "the references of every candidate's record and of every record a translation made, and writes only through "
         "ctx.store, in one transaction. Use it after keeping a tool's statements, as keep_blast_claims and the gene "
         'and RNA callers do, and not for tools whose statements are not about the features of a sequence.'}
