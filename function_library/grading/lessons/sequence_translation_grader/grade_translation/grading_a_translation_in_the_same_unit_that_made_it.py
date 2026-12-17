LESSON = {'topic': 'Grading a translation in the same step that made it, in the two places the library translates: an '
          "Episode's chosen translation action, and every coding feature call",
 'use_when': 'an action or a step translates DNA into protein (a chosen interval, or each coding feature '
             'call found) and the protein must carry a grading of every codon and the map of its residues '
             'back to the original sequence',
 'files': ('task.py',),
 'says': 'grade_translation(native, input_sequence=..., subject_ref=..., parent_mapping=..., request=..., '
         'genetic_code=None) builds the sheet (build_translation_sheet) and calculates its scores from it '
         "(calculate_translation_scores), and returns {'sheet', 'scores'}. It raises ValueError on what the "
         'sheet refuses (see build_translation_sheet). Where it is used, twice, each time passing the '
         'genetic code snapshot the translation returned: 1. The sequence.translate action of the sequence '
         "homology evidence Episode's tool registry (tools/sequence_homology_evidence_tools.py, _derive), "
         "offered as 'Derive one translation under an explicitly chosen code, interval and orientation; "
         "preserve the input.' The request is bound with its defaults (no end means the whole sequence); a "
         "ValueError is caught (_grade_supplied_result) and kept as the grading's failure ({'sheet': None, "
         "'scores': None, 'failure': {'code', 'category': 'grading_input'}}). The grading is retained beside "
         "the native result, and the 'coordinate_mapping' observation of the protein carries the genetic "
         "code, start, end and the summary's numbers except invalid_output_symbol_count. 2. "
         'tools/feature_translation.translate_feature_call, which the feature record keeping '
         '(tools/feature_record_keeping.settle_feature_records) runs, under the genetic code held, for every '
         "coding sequence or mature peptide feature call on strand '+' or '-' whose length is a multiple of "
         "three: it joins the call's segments, translates the whole stretch on the call's strand in frame 0 "
         'with cds false (so a call without a start or stop, or with a stop inside, is translated and not '
         "refused), grades it with the request {'code', 'strand', 'frame': 0, 'start': 0, 'end': the "
         "stretch's length, 'cds': False}, and keeps the grading beside the native result and labelled as a "
         "tool_grading_sheet. Here nothing is caught: its module says an error after a passed check 'is the "
         "unit's failure as the runner records it'. The root Episode of the gene annotation example offers "
         'its annotation choice for each feature call that holds such a protein. Why: a translation is tied '
         'to the original positions so that whatever is found on the protein can be placed on the original '
         'sequence. A translation is a tool that is not often needed: it is wanted for distant homologs, '
         'because proteins are more conserved than DNA and a six-frame search of the DNA spends statistical '
         'significance, so it sometimes returns nothing where a search of the translated protein does. '
         'Grading follows the translation on the same step, automatically, with no model call to assess it.',
 'shows': 'from itertools import product\n'
          'from function_library.grading.sequence_translation_grader import grade_translation\n'
          'from function_library.readers.sequence_mapping import VERSION\n'
          '\n'
          'amino = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"\n'
          'codons = ["".join(letters) for letters in product("TCAG", repeat=3)]\n'
          'table = {"code": 11, "names": ["Bacterial"], "start_codons": ["TTG", "CTG", "ATT", "ATC", "ATA", '
          '"ATG", "GTG"],\n'
          '         "stop_codons": ["TAA", "TAG", "TGA"], "biopython_version": "1.84",\n'
          '         "forward_table": {codon: aa for codon, aa in zip(codons, amino) if aa != "*"}}\n'
          'joined = "GTGAAACTGTAA"\n'
          'request = {"code": 11, "strand": "+", "frame": 0, "start": 0, "end": len(joined), "cds": False}\n'
          'native = {"sequence": "VKL*", "code": 11, "strand": "+", "frame": 0, "input_interval": [0, 12],\n'
          '          "translated_interval": [0, 12], "trailing_untranslated_bases": 0, "cds": False,\n'
          '          "internal_stop_positions": [], "terminal_stop": True, "biopython_version": "1.84",\n'
          '          "genetic_code_snapshot": table}\n'
          'mapping = {"version": VERSION, "units_per_symbol": 1, "symbol_length": 12,\n'
          '           "path": [{"subject_ref": "contig1", "start": 500, "end": 512, "unit": "nt", "strand": '
          '"+"}]}\n'
          'graded = grade_translation(native, input_sequence=joined, subject_ref="feature1", '
          'parent_mapping=mapping,\n'
          '                           request=request, genetic_code=native["genetic_code_snapshot"])\n'
          'summary = graded["scores"]["summary"]\n'
          'assert summary["compatible_codon_count"] == 4 and summary["terminal_stop_symbol_count"] == 1\n'
          'assert summary["mapped_output_symbol_count"] == 4 and graded["scores"]["status"] == "complete"\n',
 'runs': 'python',
 'leads_to': (('tools/lessons/feature_translation/translate_feature_call/protein_with_mapping_to_original.py',
               "The second place in full: a feature call's joined segments translated as they stand, the "
               'protein kept with the map of every residue to the original sequence, and what the tool gives '
               'back.'),
              ('grading/lessons/sequence_translation_grader/calculate_translation_scores/a_saved_sheet_checks_the_same_later_its_rule_kept_with_it_and_a_changed_cell_made_unknown.py',
               'How the sheet built here is checked later against the code table the translation kept, and '
               'what a changed codon row becomes.'),
              ('calculations/lessons/sequence_ops/translate/a_translation_says_what_it_translated_on_which_strand_and_frame_under_which_code_and_refuses_an_unclear_request.py',
               'The translation whose record this grader takes: the stretch, strand, frame and leftover '
               'bases it reports, and the code table it copies for the grader.'),
              ('readers/lessons/sequence_mapping/map_interval/a_derived_sequence_maps_back_to_its_sources_through_the_path_its_making_reported.py',
               'How the parent mapping becomes the map of each residue back to the original sequence, and '
               'why a residue counts as mapped only where the whole chain checks out.'))}
