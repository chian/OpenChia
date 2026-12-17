LESSON = {'topic': 'Checking that a projection is closed in shape and consistent with itself before anything relies on it',
 'use_when': 'a projection of protein records arrives from storage or from another step and must be shown internally '
             'coherent before it is published or turned into records',
 'files': ('task.py',),
 'says': 'validate_uniprot_projection(parsed) returns nothing and raises ValueError("uniprot_projection_...") naming '
         "the first inconsistency. It checks the closed schema and then the relations the parser keeps: a field's "
         'value is set exactly when its state is present; every pointer is where the native position of that field '
         'would be; ordinals are increasing and equal their pointers; counts agree; observed and reported lengths '
         'relate as stated; feature bindings and intervals are the ones the rules give; each evidence pointer '
         'belongs to its owner; the next-page cursor is the one in its link; the projection state and '
         'whole_query_complete are those the issues give; every issue sits on the page or on the record it names. '
         'The parser calls it on its own result, and the publication of a projection calls it again. It cannot '
         'authenticate a response or prove values against bytes it was not given: that is what the digest in '
         'uniprot_source_records is for. Use it at any boundary where a projection is read back.',
 'shows': 'import json\n'
          'from function_library.tools.sequence_homology_evidence_uniprot_native import parse_uniprot_native\n'
          "b = json.dumps({'primaryAccession': 'P12345', 'sequence': {'value': 'MKV', 'length': 3}}).encode()\n"
          "r = parse_uniprot_native(b, request={'operation': 'record', 'accession': 'P12345'}, response_headers={})\n"
          "assert r['page']['projection_state'] == 'complete' and r['records'][0]['identity']['accession_relation'] "
          "== 'primary'\n"
          "assert r['records'][0]['sequence']['observed_length_aa'] == 3\n"
          'from function_library.tools.sequence_homology_evidence_uniprot_native import validate_uniprot_projection\n'
          'validate_uniprot_projection(r)\n'
          "r['page']['publishable_record_count'] = 5\n"
          'try:\n'
          '    validate_uniprot_projection(r)\n'
          "    raise SystemExit('no error')\n"
          'except ValueError as e:\n'
          "    assert str(e) == 'uniprot_projection_publishable_count_conflict'",
 'runs': 'python'}
