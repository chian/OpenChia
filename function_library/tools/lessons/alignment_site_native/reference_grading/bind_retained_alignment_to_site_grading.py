LESSON = {'files': ('task.py',),
 'says': 'reference_grading(store, alignment, selection, sequence_reader=, grade_result=) is the adapter that '
         'supplies real retained bytes and checked operands to the pure functions that read selected sites of an '
         'alignment. It checks the identity of the alignment and its source, builds the source descriptor, loads the '
         'native result, and by provider: for a pairwise alignment checks the source operands and takes the molecule '
         'from the retained sheet; for phmmer checks them and takes protein; for a minimap2 mapping reads the one '
         'row with paf_row_bytes, requires its query and reference names, strand, mapping quality and alignment type '
         "to equal those saved with the alignment and its operand intervals to equal the row's, reads both sequences "
         'through sequence_reader as dna and takes the read quality. It then returns grade_result(reader, native, '
         'arguments) with the right pure reader and calculator. It never runs an aligner, chooses a result, acquires '
         'a reference or assigns credit. Every failure of custody (a record, a locator, an operand or a source that '
         'does not match) is raised as a ContractError before anything is published, and only a failure inside the '
         'pure grading inputs is left to grade_result, which the caller supplies to decide how a partial result is '
         "kept. Another provider raises ContractError('native_alignment_site_mapping_unavailable'). Use it as the "
         'one place where the site grading of retained alignments enters.',
 'topic': 'Bind retained alignment to site grading',
 'use_when': 'grading, site by site, a pairwise alignment, a phmmer result or a minimap2 mapping row that was '
             'retained, from its native bytes and the stored sequences'}
