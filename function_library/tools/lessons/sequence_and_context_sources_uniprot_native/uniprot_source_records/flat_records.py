LESSON = {'topic': 'Flat protein records from a parsed protein-database page, with the original sections copied verbatim',
 'use_when': 'giving an Episode the protein records of a retained answer (accession, sequence, organism, the '
             "database's own name and enzyme numbers, its feature, comment, reference and cross-reference sections) "
             'to ground claims on',
 'files': ('task.py',),
 'says': 'uniprot_source_records(parsed, content) validates the projection, checks that the sha256 of content equals '
         'the digest the projection recorded (ValueError otherwise, so the bytes cannot be swapped under a '
         'projection), and returns one dict per publishable record: accession, entry_type, sequence, taxon_id, '
         'organism, source_name, source_ec_numbers, and the original features, comments, references, cross '
         'references and entry audit copied verbatim from the retained bytes by pointer, with interpretation '
         "'external_annotation_not_target_experiment': what the database says is evidence from outside, not a result "
         'about the thing the Episode is studying. It reinterprets nothing: the accession, sequence and names are '
         'those the parser decided. An answer with no publishable record gives []. The usual line is '
         'parse_uniprot_native (request=None where the request is not known), then this. It does not score, rank or '
         'choose between records.'}
