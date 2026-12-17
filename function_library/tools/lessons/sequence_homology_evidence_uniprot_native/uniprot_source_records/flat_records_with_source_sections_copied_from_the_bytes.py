LESSON = {'topic': 'Making flat source records from a checked projection, with the original sections copied verbatim from the '
          'retained bytes',
 'use_when': 'later steps need plain records of accession, sequence, taxon and annotations, and the sections the '
             'parser does not interpret must stay exactly as the source gave them',
 'files': ('task.py',),
 'says': 'uniprot_source_records(parsed, content) validates the projection, then requires the bytes to hash to the '
         'digest the projection holds (ValueError uniprot_native_content_digest_conflict otherwise), so a projection '
         'can only be joined to the very bytes it was made from. For each record it gives accession, entry type, '
         'sequence, taxon id, organism, source name and enzyme numbers, as the parser decided them (it reads none of '
         'these again), and copies features, comments, references, cross-references and the entry audit unchanged '
         'from the native JSON, with the interpretation "external_annotation_not_target_experiment": what a database '
         "says about a protein is a source's annotation, not an experiment on the target. A projection with no "
         'records gives an empty list. Use it where records are handed on to analysis and nothing may have been '
         'interpreted twice in two different ways.',
 'shows': 'import json\n'
          'from function_library.tools.sequence_homology_evidence_uniprot_native import parse_uniprot_native\n'
          "b = json.dumps({'primaryAccession': 'P12345', 'sequence': {'value': 'MKV', 'length': 3}}).encode()\n"
          "r = parse_uniprot_native(b, request={'operation': 'record', 'accession': 'P12345'}, response_headers={})\n"
          "assert r['page']['projection_state'] == 'complete' and r['records'][0]['identity']['accession_relation'] "
          "== 'primary'\n"
          "assert r['records'][0]['sequence']['observed_length_aa'] == 3\n"
          'from function_library.tools.sequence_homology_evidence_uniprot_native import uniprot_source_records\n'
          'rec = uniprot_source_records(r, b)[0]\n'
          "assert rec['accession'] == 'P12345' and rec['sequence'] == 'MKV' and rec['interpretation'] == "
          "'external_annotation_not_target_experiment'",
 'runs': 'python'}
