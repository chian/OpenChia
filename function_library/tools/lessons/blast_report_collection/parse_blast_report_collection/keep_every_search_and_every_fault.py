LESSON = {'topic': 'Reading every search of a set of BLAST report files at once, keeping what is wrong with each instead of '
          'stopping',
 'use_when': 'an Episode holds the report files of a local or remote BLAST run (JSON, a zip of JSON, or tabular) '
             'that may hold several searches or a damaged one, and must keep every valid search and record what is '
             'wrong with the rest',
 'files': ('task.py',),
 'says': 'parse_blast_report_collection(contents, artifacts=, invocation=) takes contents (key to exact bytes), '
         'artifacts (key, role, format json15, json2, json2_archive, tabular6 or tabular7, fields, delimiter) and '
         "the invocation's facts (programs, mode pairwise or database, resource, operands, limits, completion), and "
         "returns {'schema', 'invocation', 'artifacts' (with sha256 and size), 'searches', 'issues'}. Each search "
         'holds its normalized hits, the address of every row in the original (JSON array ordinals and tabular line '
         "numbers are never compacted), the program's geometry, the operand its query was bound to, and its own "
         "issues. A fault of the caller's input raises ValueError with a code; a fault in a report (bad JSON, a "
         'duplicate key, a missing hit array, a conflicting query, an unsupported layout) becomes an issue and the '
         'sibling searches survive; a program that cannot be resolved has no geometry. Nothing is run, scored or '
         'chosen here, and a repeated query is kept as its own search. Use document() instead for a single-query '
         'report that must be exact or refused.',
 'shows': 'import json\n'
          'from function_library.tools.blast_report_collection import parse_blast_report_collection\n'
          "report = {'BlastOutput2': [{'report': {'program': 'blastp', 'results': {'search': {'query_title': 'q1', "
          "'query_len': 10, 'hits': []}}}}]}\n"
          "invocation = dict(execution_program='blastp', scientific_mode='database', resource_kind='local', "
          "query_kind='sequence', reference_kind='sequence',\n"
          "    request={}, effective_options={'requested_hit_limit': None, 'requested_hsp_limit': None}, "
          'operands=[],\n'
          "    completion={'native_returncode': 0, 'producer_complete': True})\n"
          "artifacts = [dict(artifact_key='r.json', role='primary_report', format='json2', fields=None, "
          'delimiter=None)]\n'
          "collection = parse_blast_report_collection({'r.json': json.dumps(report).encode()}, artifacts=artifacts, "
          'invocation=invocation)\n'
          "assert len(collection['searches']) == 1 and collection['issues'] == []",
 'runs': 'python'}
