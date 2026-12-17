LESSON = {'topic': 'The reference-metadata rows a database grader matches hits against, built from the looked-up records',
 'use_when': 'BV-BRC records of hits have been looked up and a grading step needs one reference row per hit, with the '
             'protein name, who assigned it and the family and feature facts kept alongside',
 'files': ('task.py',),
 'says': 'reference_metadata(found) takes what lookup (or name_hits) gave and returns one row per feature: '
         'accession (the feature\'s patric_id without fig|), taxid (BV-BRC\'s taxon_id, None when absent), source '
         '(bvbrc_data:genome_feature), functions and origin (genome id, genome name, feature id). A feature with a '
         'product has one function: its name is BV-BRC\'s product, its source is BV-BRC\'s annotation (who assigned '
         'the name, not a label), bvbrc_feature is the feature record as the service gave it (every one of the '
         'known feature fields it returned) and bvbrc_families is the records of its pgfam and plfam families. A '
         'feature without a product still gets a row, with no functions, so the grader can tell a named hit from '
         'an unnamed one; a hit that was never returned has no row at all, and the grader counts it as missing. It '
         'makes no request and reads no value it carries.',
 'shows': 'from function_library.tools.bvbrc_hit_metadata import reference_metadata\n'
          'found = {"features": [{"patric_id": "fig|1.2.peg.3", "feature_id": "F", "product": "kinase", '
          '"annotation": "PATRIC", "pgfam_id": "PGF_1", "genome_id": "1.2", "taxon_id": 5}], "families": '
          '{"PGF_1": {"family_id": "PGF_1", "family_type": "pgfam", "family_product": "kinase"}}, "genomes": '
          '{"1.2": {"genome_id": "1.2", "genome_name": "Gen"}}}\n'
          'print(reference_metadata(found))',
 'runs': 'python'}
