LESSON = {'topic': 'Freezing a folder of instruction sections as a snapshot with its identity, so a run reads one fixed '
          'library',
 'use_when': 'tool and resource instructions are kept as documents that Episodes read on demand, and a run must be '
             'sure that every Episode of it, and a resumed run, reads the same bytes',
 'files': ('task.py', 'episode.py'),
 'says': 'ToolKnowledge.freeze(directory, source=) copies the library at source (an index.json with version '
         '"tool_knowledge" and entries, each with an entry_id and sections listing paths) into directory: each '
         'section file is copied under a generated name, and its sha256, byte size and line count are put in the '
         'index; the index gets a library_id that is the hash of its own content. A section path leading outside '
         'source or to a missing file, a duplicate entry id or section id, or a version other than tool_knowledge, '
         'raises ValueError. The copy is made in a staging folder and renamed into place, so a failed freeze leaves '
         'no half library. If directory already holds an index.json it is opened as it is, without comparing it to '
         'source, so a resumed run keeps the library it began with. ToolKnowledge(directory) opens a frozen library '
         'and refuses it (knowledge_snapshot_identity_mismatch) if its index no longer hashes to its library_id. The '
         'class is a document library and nothing else: it is no executor, no gate that decides what is relevant and '
         'no Episode; only the small index is held in memory and sections are read from disk when asked; retrieval '
         'gives no scientific records and no credit, and the text says the instructions do not select work, supply '
         'evidence or add abilities and that no read is mandatory (the INSTRUCTIONS text it carries for an Episode). '
         'The 65536 in the digest is the size of a read chunk while hashing: it takes no decision from an Episode.',
 'shows': 'import json, tempfile, pathlib\n'
          'from function_library.tools.tool_knowledge import ToolKnowledge\n'
          'root = pathlib.Path(tempfile.mkdtemp())\n'
          "(root / 'src').mkdir()\n"
          "(root / 'src' / 'a.md').write_text('line one\\nline two\\n')\n"
          "(root / 'src' / 'index.json').write_text(json.dumps({'version': 'tool_knowledge', 'entries': "
          "[{'entry_id': 'e', 'tool_names': ['t'], 'sections': [{'section_id': 's', 'path': 'a.md'}]}]}))\n"
          "library = ToolKnowledge.freeze(root / 'frozen', source=root / 'src')\n"
          "assert library.context()['entry_count'] == 1\n"
          "assert library.entries_for_tool('t') == ['e']",
 'runs': 'python'}
