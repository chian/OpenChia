LESSON = {'topic': 'Checking where one alignment of a BLAST report lies, and what its coordinates are counted in',
 'use_when': 'an Episode turns a native alignment (HSP) of a report into a row of its own and must first be sure its '
             'coordinates fit the actual query and reference and know whether they count residues or bases',
 'files': ('task.py',),
 'says': 'native_hsp_metadata(native, program=, query_length=, reference_length=, hit_ordinal=, hsp_ordinal=) checks '
         'that query_from, query_to, hit_from and hit_to are whole numbers of at least 1 and that none lies beyond '
         'the query or reference length, and returns the record of where the alignment came from: program, report '
         'ordinal 0, hit and alignment ordinals, the four ends, and the units the program counts the query, the hit '
         'and the alignment in (nt or aa, from PROGRAM_UNITS: blastn all nt, blastp all aa, blastx query nt and hit '
         'aa, tblastn query aa and hit nt, tblastx nt, nt, aa). Frames, if given, must be whole numbers, and '
         "strands, if given, 'Plus' or 'Minus'. A start larger than its end is allowed (a reverse alignment); only "
         'the larger of the two is held to the length. It measures nothing. A program that is not one of the five '
         'raises KeyError.',
 'shows': 'from function_library.tools.blast_search import native_hsp_metadata\n'
          "row = native_hsp_metadata({'query_from': 1, 'query_to': 5, 'hit_from': 9, 'hit_to': 5, 'hit_strand': "
          "'Minus'},\n"
          "    program='blastx', query_length=20, reference_length=30, hit_ordinal=0, hsp_ordinal=0)\n"
          "assert row['query_coordinate_unit'] == 'nt' and row['hit_coordinate_unit'] == 'aa'",
 'runs': 'python'}
