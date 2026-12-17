LESSON = {'topic': 'The hits of a report ordered by their value to the query',
 'use_when': 'a tool that must name the hits of a search in order of value, highest first, so that a limited number '
             'of naming requests go to the hits that matter most',
 'files': ('task.py',),
 'says': 'ordered_hits(report, grading, length) gives [(accession, value)], highest value first and ties by '
         "accession. The value is the per-hit value that the sequence homology head's credit reads "
         "(candidate_measurements.search_hits): the sheet value of the hit's alignments over the whole query. It "
         'reads protein-to-protein alignments only; an Episode that searches with other programs passes its own '
         'ordering to fetch_and_grade_search.'}
