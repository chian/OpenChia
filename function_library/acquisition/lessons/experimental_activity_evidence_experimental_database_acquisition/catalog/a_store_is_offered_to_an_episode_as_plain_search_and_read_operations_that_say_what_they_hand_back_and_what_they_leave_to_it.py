LESSON = {'topic': 'Offer a store (a public database, a frozen library of guidance, a library of instructions) to an '
          'Episode as a few plain search and read operations, each with a closed argument schema and a '
          'description of what it hands back and what it is not, with a refusal coming back as an outcome '
          'with a code',
 'use_when': 'an Episode is to look things up while it decides: records in outside databases, entries of a '
             'library of ways to investigate, instructions for a resource; writing the tool descriptions and '
             'argument schemas of such lookups, choosing what a search and a read hand back and how paging '
             'continues, and how a wrong call or a failed fetch comes back to the Episode',
 'files': ('task.py', 'episode.py'),
 'says': 'The point. A store is offered as a handful of operations, listed by catalog(): each has a name, a '
         'description the deciding model reads, and a closed input schema (no extra fields, the required '
         'ones named). A search finds things a page at a time; a read (or entry) opens one thing the Episode '
         'picked, by the identifier the search handed back. Every argument (the words, the page, which '
         "record, which section) is the Episode's choice, and the store picks no match, grades nothing and "
         'selects no work. A call the store refuses comes back as an outcome with a code, never as an '
         'exception that stops the go, so the Episode sees it among what it has tried and can correct the '
         'call.\n'
         '\n'
         'What is the same in every store here.\n'
         '- The description has two halves: what the operation hands back, and what that is not. The '
         'databases: each says what a page keeps (native parameters, units, conditions and publication '
         'links; inactive and inconclusive outcomes and every reported qualifier; text-mined results only '
         'when they are selected); records are "source discovery and deposited measurements", whose '
         'construct, protocol, controls and original experiment are to be assessed before scoring (the '
         'publish step attaches that same qualification to every result), a graph search gives "discovery '
         'metadata, not kinetic measurements or complete database coverage", "an incomplete download is not '
         'an empty assay", a deposited score needs its assay interpretation before grading. The library of '
         'investigation axes: "Discovery selects no work and grants no capabilities"; provenance rows "are '
         'library provenance, not new scientific observations". The launch instructions: a match or a manual '
         'does not establish that a resource is available, reading performs no setup or execution, select '
         '"does not choose or launch a resource", and the library\'s own text adds that no read or selection '
         'is mandatory.\n'
         "- Search is literal. A database search passes the provider's own query form as typed (the kinetics "
         'search description shows UniProtKB_AC:<accession>, Organism:"<name>", ECNumber:<EC>, joined with '
         "AND), except the enzyme provider's graph search, where code composes the query and the Episode's "
         'words go in quoted as literals; a library search keeps an entry only if every whitespace-separated '
         'word is a case-insensitive substring of its metadata. Nothing is expanded by meaning.\n'
         "- Paging is explicit and continuing is the Episode's choice: offset and limit go in, and the "
         'answer says where to go on (next_query for the instruction libraries, next_offset for the axes '
         "library, and for a database the first page of records with the provider's own continuations "
         "offered as ready next requests by the records module; the enzyme provider's category summary comes "
         'back as search_result_queries, each a follow-up search of one result_field).\n'
         '- A refusal is an outcome. The libraries do it themselves: execute(name, arguments) checks the '
         'arguments against the schema and answers {status: completed, result} or {status: failed, result: '
         "None, feedback: {code, operation, exception_type}}; a ValueError's text is the code and a disk or "
         'encoding error becomes <library>_storage_unavailable. The database module raises (a coded '
         'ContractError for arguments that contradict each other, an AcquisitionError from the client), and '
         'the tool registry that runs it turns that into the outcome: status invalid with category '
         "arguments_or_reference and the code for refused arguments; status failed with the provider's code "
         'for a failure that kept no response, or unavailable when the code says the client is not '
         'configured, not installed or missing.\n'
         '\n'
         'The variation: what was adjusted for each kind of store, and when a designer wants it.\n'
         '- A live public database (the three acquisition copies). Each operation is one outside read '
         "request, so: identifiers are checked against the provider's own shape before anything is sent (a "
         'ChEMBL id, a MaveDB urn, an EC number as patterns; a section or collection as an enumeration; the '
         "enzyme provider's result categories named in words and mapped to its table numbers); max_bytes is "
         'an argument, and the read description says it "can be increased after a reported capture limit"; '
         "two routes to one provider are two operations (the enzyme provider's full-text search and its "
         'graph search, the latter described as "an additional search route when classic full-text access is '
         'unavailable"), and the Episode chooses between them, no code switches. What comes back is kept as '
         "a source (the outcome's record_refs hold its id), and a capture that failed or was cut short is "
         'not a refusal: the operation completes and its result says status unavailable with the reason. '
         'Want this when each call reaches a service outside the run whose answer can fail, be cut short or '
         'change, and what it sends is later read and judged as evidence.\n'
         '- A frozen library of guidance (the axes library, process_options: process.search, process.entry, '
         'process.sources). Consulting it makes no record (record_refs and changed_record_refs are always '
         'empty). It checks its own files against the digests taken when it was frozen: the index on every '
         'call, and an entry and its source rows each time they are read (a change gives a '
         '*_snapshot_changed, *_entry_changed or *_sources_changed code). process.entry returns a pinned '
         'reference (library id, slot, option id, entry digest) and process.sources takes that whole '
         'reference back and refuses one that does not match. Its search answer states how it matched '
         '(search_semantics) and, when nothing matched, what to do (empty_result_guidance: fewer literal '
         'words, an option id alone, an empty query to page all), because, as its description says, long '
         "natural-language queries can return nothing. Want this when the store is the run's fixed know-how "
         'and what the Episode is guided by must be exactly what was frozen.\n'
         '- A library of launch instructions (launch_instructions over ToolKnowledge: search, entry, read, '
         'select). Like the frozen library, consulting it makes no record and its execute answers every '
         'refusal as a failed outcome. It differs in this: its search answer carries no search_semantics and '
         "no empty_result_guidance; it does not check its index on every call, only a section's bytes "
         'against their digest each time a section is read; it hands back no pinned reference from entry. '
         'And it has three adjustments of its own: search takes an optional resource_kind (api, local, hpc), '
         "an exact filter on the entry's resource_kinds applied after the words have matched and before the "
         "page is cut, so total and next_query describe the filtered list; entry lists an entry's sections "
         'with their digests without loading any section text, and read gives a window of lines of one '
         "section with its digest after checking the section's bytes; the codes of the underlying library "
         "are renamed from knowledge_ to launch_instruction_. select pins sections by digest for a child's "
         'commission (taught in the lesson on pinning). Want the kind filter when entries are written for '
         'different kinds of resource and the list should be narrowed without the kind choosing the '
         'resource.\n'
         'The three acquisition copies differ only in the modules they import (their snapshot, error, schema '
         'check and records reader): nothing in what they do. The lookups of the two process_options copies '
         'differ only in the prefix of their codes.\n'
         '\n'
         "How the example Episode binds them. Its task.py takes each operation's description and schema from "
         "the catalog (definitions(), LOOKUP_DEFINITIONS), names each tool by the operation's name with dots "
         'made underscores, wraps each in its own function, checks the arguments against the schema again '
         'before running and returns an invalid outcome on a mismatch (run_registry_tool, run_lookup). It '
         'always offers the three library lookups; the database operations are defined and wrapped and a '
         "commission may select them, but this head's own role offers only the reading of records it holds, "
         'so they stand ready for an Episode whose role is to search a provider.\n'
         '\n'
         'Fixed numbers. Databases: query text 1 to 4000 characters, limit 1 to 100 (a page of MaveDB scores '
         'or counts up to 10000), offset from 0, max_bytes 1024 up to 64 MiB. Libraries: limit at least 1 '
         'with no upper bound, offset from 0. These are the form of a page and a guard on what one capture '
         'may hold; the Episode picks every value inside them, so none takes a decision from it. The '
         'defaults used when an argument is left out are in the lesson on the request.',
 'shows': 'import json, pathlib, tempfile\n'
          'from '
          'function_library.acquisition.experimental_activity_evidence_experimental_database_acquisition '
          'import OPERATIONS, catalog\n'
          'from function_library.records.experimental_activity_evidence_domain import validate_schema\n'
          'from function_library.configuration.sequence_homology_evidence_process_options import catalog as '
          'process_catalog\n'
          'from function_library.instructions.launch_instructions import LaunchInstructions, catalog as '
          'launch_catalog\n'
          '\n'
          'operations = catalog()\n'
          'assert set(operations) == set(OPERATIONS)\n'
          'assert all(entry["description"] and entry["input_schema"]["additionalProperties"] is False\n'
          '           for entry in operations.values())\n'
          'assert all(entry["input_schema"]["additionalProperties"] is False for entry in '
          '[*process_catalog(), *launch_catalog()])\n'
          'schema = operations["public.chembl.read"]["input_schema"]\n'
          'validate_schema({"collection": "activities", "record_id": "CHEMBL666737"}, schema)\n'
          'for broken in ({"collection": "activities", "record_id": "not-an-id"},\n'
          '               {"collection": "protocol", "record_id": "CHEMBL1"},\n'
          '               {"collection": "assay", "record_id": "CHEMBL1", "extra": 1}):\n'
          '    try:\n'
          '        validate_schema(broken, schema)\n'
          '    except Exception:\n'
          '        pass\n'
          '    else:\n'
          '        raise AssertionError(broken)\n'
          '\n'
          'root = pathlib.Path(tempfile.mkdtemp())\n'
          '(root / "src").mkdir()\n'
          '(root / "src" / "a.md").write_text("use the queue\\n")\n'
          '(root / "src" / "index.json").write_text(json.dumps({"version": "tool_knowledge", "entries": [\n'
          '    {"entry_id": "launch-cluster", "resource_kinds": ["hpc"], "tool_names": [],\n'
          '     "sections": [{"section_id": "q", "path": "a.md"}]}]}))\n'
          'library = LaunchInstructions.freeze(root / "frozen", source=root / "src")\n'
          'found = library.execute("launch.instructions.search", {"query": "", "offset": 0, "limit": 10})\n'
          'assert found["status"] == "completed" and found["result"]["total"] == 1\n'
          'refused = library.execute("launch.instructions.read", {"entry_id": "nope", "section_id": "q", '
          '"offset": 0, "limit": 1})\n'
          'assert refused["status"] == "failed" and refused["feedback"]["code"] == '
          '"launch_instruction_entry_unknown"\n'
          'assert refused["record_refs"] == [] and refused["result"] is None',
 'runs': 'python',
 'seen_in': (('acquisition/experimental_activity_evidence_experimental_database_acquisition.py',
              "catalog(): one search and one read for each of five providers and the enzyme provider's graph "
              'search, each description saying what it hands back and what it is not, identifiers as '
              'patterns, max_bytes as an argument; OPERATIONS lets a registry tell which of its tools are '
              'these'),
             ('acquisition/sequence_homology_evidence_experimental_database_acquisition.py',
              'the same operations, differing only in the modules imported; its registry adds them to its '
              'catalog and describes its records reader as locating the characterized homolog and its source '
              'evidence'),
             ('acquisition/evolutionary_history_evidence_experimental_database_acquisition.py',
              'the same operations, differing only in the modules imported; in the library only its records '
              "module imports it, for the enzyme provider's categories"),
             ('tools/experimental_activity_evidence_tools.py',
              "catalog() merges the operations into the registry's catalog; _acquisition_request and "
              '_perform route them to request and publish; _execute_operation_async turns a refusal into an '
              'invalid outcome and a provider failure into a failed or unavailable one'),
             ('tools/sequence_homology_evidence_tools.py',
              'the same merge and routing for the sequence homology copy'),
             ('records/experimental_activity_evidence_experimental_database_records.py',
              "the first page a database read hands back, the provider's own continuations as ready next "
              'requests, and the category links of a search as search_result_queries'),
             ('configuration/sequence_homology_evidence_process_options.py',
              'catalog() and execute: process.search, process.entry and process.sources over a frozen '
              "library, the search answer's search_semantics and empty_result_guidance, the index's digests "
              "checked on every call and an entry's and its source rows' each time they are read, the pinned "
              'reference entry returns and sources takes back'),
             ('configuration/experimental_activity_evidence_process_options.py',
              "the same three lookups; only the codes carry this kind's name"),
             ('instructions/launch_instructions.py',
              'catalog() of search, entry, read and select; search with the resource_kind filter applied '
              'after the words match and before paging; execute answers every refusal as a failed outcome '
              'with a launch_instruction_ code'),
             ('tools/tool_knowledge.py',
              'the plain library the launch instructions wrap: search, entry and read, a read checking the '
              "section's digest first, execute's outcome envelope"),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'definitions(), LOOKUP_DEFINITIONS and TOOL_NAMES bind each operation as its own tool; '
              'run_registry_tool and run_lookup check the arguments and return the outcome; offered() always '
              "offers the lookups and of the registry tools only the role's own"),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "COMMON_TOOLS: the lookups' names, which a tool selected for this Episode may not reuse"),
             ('literature/literature_assay_selection_prompt.py',
              'the words that tell an Episode when to reach for the databases: they supplement publication '
              "discovery when a provider's coverage fits the question, and a zero-result page resolves only "
              'its own query')),
 'leads_to': [('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/request/one_request_is_built_from_the_checked_arguments_alone_and_the_native_request_is_kept_beside_them.py',
               'what a database operation does with the arguments once the Episode has chosen them, and the '
               'defaults it fills'),
              ('records/lessons/experimental_activity_evidence_experimental_database_records/read_records/a_database_response_is_shown_as_pages_of_its_own_records_and_each_measurement_by_where_it_sits.py',
               'how the Episode then reads a kept response, page by page, and names a measurement by where '
               'it sits'),
              ('configuration/lessons/sequence_homology_evidence_process_options/SequenceHomologyEvidenceLibrary/what_a_run_reads_is_frozen_whole_or_absent_and_proved_again_on_every_read.py',
               'the frozen library the guidance lookups read, and why it can be checked on every call'),
              ('instructions/lessons/launch_instructions/LaunchInstructions/launch_know_how_reaches_a_launching_episode_as_whole_sections_pinned_by_digest_chosen_by_its_parent_or_named_by_its_resource.py',
               "what select is for: pinning sections of launch know-how for a child's commission"),
              ('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/publish/a_response_is_kept_whole_as_a_source_with_its_outcome_and_unavailable_is_said_with_its_reason.py',
               'the path from the operation the Episode chose to the kept source and its first page, and how '
               'a failed or cut-short capture comes back as unavailable with its reason')]}
