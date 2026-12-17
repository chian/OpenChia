LESSON = {'topic': 'Reading a finished BLAST report that holds exactly one query, and keeping its exact bytes',
 'use_when': 'an Episode holds the JSON (or the zip of a JSON) report of a finished single-query BLAST search and '
             'needs its report and hits, with the original bytes kept for later checks',
 'files': ('task.py',),
 'says': 'document(content) takes the bytes of the report, as plain JSON or as a zip archive, and returns '
         "{'json_bytes', 'member', 'report', 'search'}: json_bytes are the exact bytes of the one JSON member (never "
         "a re-written merge), member is {'ordinal', 'name'} for an archive and None otherwise, report is the "
         "entry's report object and search is results.search. In an archive the one report is the file the BlastJSON "
         'manifest names, or, with no manifest, the only member holding BlastOutput2. It raises ValueError with a '
         'code for what is wrong: more than one manifest, a manifest of other than one file, no single payload, more '
         'than one query, no results.search (a multi-query, iterative or two-sequence report is refused and not '
         'combined), or hits that are not a list. Use it where exactly one query was submitted; for any other shape '
         'of report, or when the problems of a report must be kept and not raised, use '
         'parse_blast_report_collection.',
 'shows': 'import json\n'
          'from function_library.tools.blast_search import document\n'
          "report = {'BlastOutput2': [{'report': {'program': 'blastp', 'results': {'search': {'query_title': 'q1', "
          "'query_len': 10, 'hits': []}}}}]}\n"
          'parsed = document(json.dumps(report).encode())\n'
          "assert parsed['member'] is None and parsed['search']['hits'] == []",
 'runs': 'python'}
