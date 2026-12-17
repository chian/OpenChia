LESSON = {'topic': 'Reading a retained UniProt JSON body into records whose every field says whether it was present, null, '
          'absent or invalid',
 'use_when': 'a retrieved set of protein records must be put in a form later steps can rely on, while what is wrong '
             'with the source stays visible instead of being corrected or dropped silently',
 'files': ('task.py',),
 'says': 'parse_uniprot_native(content, request=, response_headers=) takes the retained bytes, the canonical request '
         '(or None when it is not known) and the observed response headers (or None), and gives back {"version", '
         '"content_sha256", "page", "records", "issues"}. Each field is {"state", "value", "pointer"}: the state is '
         'present, null, absent or invalid, the value is set only when present, and the pointer addresses the field '
         'in the retained JSON, so a claim can always be traced to its bytes. A fault never repairs the source: it '
         'becomes an issue with an effect (page_unusable, record_unpublishable, field_partial or qualification) and '
         "the page's projection_state is invalid, partial or complete by the worst effect found. A record with no "
         'primary accession, not an object, or not matching the accession asked for is left out of the records but '
         'its issue is kept, and native ordinals are never renumbered. With request=None the request is recorded as '
         'unverified and the operation is taken from the shape of the body; it never invents a requested accession '
         'or query. Sequence length is observed and compared with the length reported. A feature gets a 0-based '
         "half-open interval only when both ends are EXACT, it is on the entry's own sequence and it lies inside the "
         'observed length; otherwise the interval is None with an issue. The source name and enzyme numbers are '
         'taken from the recommended name or the submitted names and marked as external annotation, not an '
         'experiment on the target. Use it where records are read once and every later step must see the same '
         'decisions. This is the copy of the module that holds only this pure reading, with no check of how the '
         'response was retrieved. It raises ValueError for content that is not bytes or a request that is not '
         'canonical.',
 'shows': 'import json\n'
          'from function_library.tools.sequence_homology_evidence_uniprot_native import parse_uniprot_native\n'
          "b = json.dumps({'primaryAccession': 'P12345', 'sequence': {'value': 'MKV', 'length': 3}}).encode()\n"
          "r = parse_uniprot_native(b, request={'operation': 'record', 'accession': 'P12345'}, response_headers={})\n"
          "assert r['page']['projection_state'] == 'complete' and r['records'][0]['identity']['accession_relation'] "
          "== 'primary'\n"
          "assert r['records'][0]['sequence']['observed_length_aa'] == 3",
 'runs': 'python'}
