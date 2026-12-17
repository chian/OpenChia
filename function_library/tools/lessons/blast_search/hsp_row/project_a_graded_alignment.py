LESSON = {'topic': 'Making the row of one alignment from its already graded cell, calculating nothing again',
 'use_when': 'an Episode turns the alignments of a graded BLAST report into observations of its own and must carry '
             "the grader's numbers over, with what is missing said and not filled in",
 'files': ('task.py',),
 'says': 'hsp_row(native, component=, program=, query_length=, reference_length=, hit_ordinal=, hsp_ordinal=) checks '
         "the native alignment with native_hsp_metadata, requires the component's denominators to equal the query "
         "and reference lengths and its endpoint spans for both to be present, and returns {'query_interval', "
         "'reference_interval', 'measurements', 'native_blast', 'unavailable_measurements', 'reported_counts', "
         "'reported_percentages', 'component_issues'}. The measurements it copies are bitscore, alignment_score, "
         'evalue, query_start, query_end, query_coverage, target_coverage and identity_fraction, each only when the '
         'cell holds it; a cell that holds none is named in unavailable_measurements and is not given a value. '
         'Nothing is calculated or graded here: pair it with shared_hsp_component, and let a ValueError (a length or '
         'geometry conflict) mean this alignment is left out and counted, as the caller does. HSP_PROJECTION_VERSION '
         'names this projection, for a caller to record on what it made.'}
