LESSON = {'topic': 'The three operations through which an Episode finds and reads instruction sections: search, entry, read',
 'use_when': 'every Episode of a design is to be able to look up the instructions of its tools and resources by '
             'itself, when it chooses to, and the operations must be offered with their schemas',
 'files': ('task.py',),
 'says': 'catalog() gives the definitions, each with name, description and an input_schema that forbids extra '
         'fields: knowledge.search (query, offset, limit), knowledge.entry (entry_id) and knowledge.read (entry_id, '
         'section_id, offset, limit). Offset is a non-negative integer and limit an integer of at least 1; there is '
         'no upper bound on limit, so how much an Episode reads at once is its choice. Search matches literally on '
         'entry metadata and is not a verdict that a tool suits the work; entry lists the sections and tool names '
         'without loading any manual; read gives a stretch of one section by line, with a next_query to continue. A '
         "tool named in an entry is not thereby enabled for the Episode. Offer these three beside the Episode's "
         'other operations when instructions are kept as a library; ToolKnowledge answers them.',
 'shows': 'from function_library.tools.tool_knowledge import catalog\n'
          "assert [item['name'] for item in catalog()] == ['knowledge.search', 'knowledge.entry', 'knowledge.read']",
 'runs': 'python'}
