LESSON = {'topic': 'Searching, listing and reading instruction sections from a frozen library, by line, with a failure '
          'returned as an outcome',
 'use_when': 'an Episode looks up instructions in a frozen library: finds entries by words, sees what an entry '
             'holds, and reads a section a page at a time, and a bad request must come back as a recorded failure '
             'rather than stop the run',
 'files': ('task.py',),
 'says': 'search(query=, offset=, limit=) keeps the entries whose metadata (every field but the section list, as '
         'sorted JSON) contains every whitespace-separated term of the query, case ignored; an empty query lists all '
         'entries; entries come in entry_id order, with the total and a next_query when more remain. entry(entry_id) '
         'gives one entry with its sections (path left out) and its tool names. read(entry_id, section_id, offset, '
         'limit) first checks the section file still has the stored sha256 (else knowledge_section_bytes_changed), '
         'then returns lines offset to offset+limit counted from zero, with the exact text including its newlines, '
         'the digest, returned_lines, total_lines and a next_query. Positions are lines of the instruction file, not '
         'positions in any scientific source. entries_for_tool(name) lists the entries naming a tool. execute(name, '
         "arguments) validates the arguments against the operation's schema and gives {status: completed, result, "
         'record_refs: [], changed_record_refs: [], feedback: None}; a ValueError becomes {status: failed, result: '
         'None, feedback: {code, operation, exception_type}} with the error text as the code, and a file or encoding '
         'error becomes the code knowledge_storage_unavailable, so a wrong entry, a wrong section or bad arguments '
         'are outcomes an Episode can read and correct rather than exceptions. The library is not scientific '
         'evidence: results say so in content_role.',
 'shows': 'import json, tempfile, pathlib\n'
          'from function_library.tools.tool_knowledge import ToolKnowledge\n'
          'root = pathlib.Path(tempfile.mkdtemp())\n'
          "(root / 'src').mkdir()\n"
          "(root / 'src' / 'a.md').write_text('line one\\nline two\\nline three\\n')\n"
          "(root / 'src' / 'index.json').write_text(json.dumps({'version': 'tool_knowledge', 'entries': "
          "[{'entry_id': 'e', 'tool_names': ['t'], 'sections': [{'section_id': 's', 'path': 'a.md'}]}]}))\n"
          "library = ToolKnowledge.freeze(root / 'frozen', source=root / 'src')\n"
          "got = library.execute('knowledge.read', {'entry_id': 'e', 'section_id': 's', 'offset': 1, 'limit': 1})\n"
          "assert got['result']['text'] == 'line two\\n' and got['result']['next_query']['offset'] == 2\n"
          "assert library.execute('knowledge.entry', {'entry_id': 'nope'})['status'] == 'failed'",
 'runs': 'python'}
