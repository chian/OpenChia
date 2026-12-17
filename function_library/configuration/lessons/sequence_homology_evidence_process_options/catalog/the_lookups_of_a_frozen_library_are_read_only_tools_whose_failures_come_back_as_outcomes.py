LESSON = {'topic': 'A frozen library offered to a model as three read-only lookups (search, entry, sources), where a '
          'refusal is returned as a failed outcome with a code instead of being raised',
 'use_when': 'giving an Episode a library to consult while it decides (how to investigate, ways of thinking, '
             'where an instruction came from), so that the model reads what it wants of it by calling a '
             'tool, and a wrong call must come back as something the Episode can see and correct',
 'files': ('task.py',),
 'says': 'The point: the library is consulted through tools, and consulting selects nothing. catalog() lists '
         'the three tools with an input schema each (the descriptions say that discovery selects no work and '
         'grants no capability), and execute(name, arguments) runs one of them against the frozen library.\n'
         '\n'
         'process.search pages the options, optionally of one slot. Its query is cut into '
         'whitespace-separated words and an option matches only if every word is a case-insensitive '
         'substring of the compact JSON text of its id, slot, name and description (so the field names in '
         'that text, such as slot or name, match too): nothing is expanded by meaning, so a long sentence '
         "usually matches nothing. For that case the answer says how it matched ('search_semantics') and, "
         "when nothing matched, what to do ('empty_result_guidance': fewer literal words, an id alone, or an "
         'empty query to page everything). process.entry gives one option by its id: its reference, its '
         'entry and the number of its source rows. The entry is the investigation guidance view when the '
         'record carries the version of a reviewed prompt record or of an axis record, and a copy of the '
         'record otherwise. process.sources pages the provenance rows of an option named by its full '
         'reference. Paging is offset and limit with next_offset empty at the end; the limit has no upper '
         'bound.\n'
         '\n'
         'Every call answers in one envelope: status completed with the result, or status failed with '
         "feedback holding the code, the operation and the exception type. The code is the library's own "
         '(arguments invalid, tool unknown, option unknown, a reference that does not match, a file changed '
         'since the freeze), and a failure to read the disk is reported as storage unavailable. Nothing of a '
         'refused call is raised to the Episode, because a refusal is information for its next go; no record '
         'is created or changed (the two lists of record references are always empty).\n'
         '\n'
         'Use this form where a model consults a library of controlled entries.\n'
         '\n'
         'Fixed numbers: none. The tool names and the three codes are names.\n'
         '\n'
         'This copy and the other: the experimental-activity copy has the same three tools with the same '
         "descriptions and schemas; only the codes begin with that kind's name.",
 'shows': 'from function_library.configuration.sequence_homology_evidence_process_options import catalog\n'
          '\n'
          "tools = {entry['name']: entry for entry in catalog()}\n"
          "assert list(tools) == ['process.search', 'process.entry', 'process.sources']\n"
          "assert tools['process.entry']['input_schema']['required'] == ['option_id']\n"
          "assert tools['process.search']['input_schema']['additionalProperties'] is False",
 'runs': 'python',
 'seen_in': (('configuration/experimental_activity_evidence_process_options.py',
              "catalog and execute are the same; only the codes carry that kind's name"),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'LIBRARY_LOOKUPS and run_lookup: the Episode offers the three lookups as its tools and returns '
              "the library's own outcome"),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "COMMON_TOOLS lists the three lookups beside the Episode's other tools")),
 'leads_to': (('configuration/lessons/sequence_homology_evidence_process_options/SequenceHomologyEvidenceLibrary/what_a_run_reads_is_frozen_whole_or_absent_and_proved_again_on_every_read.py',
               'the library these lookups read: how it is frozen whole, and what every call proves again '
               'before it answers'),
              ('records/lessons/construction_records/validate_selection/what_a_parent_chooses_for_a_child_is_one_closed_record_pinned_to_a_frozen_library.py',
               'how the pinned reference that process.entry hands back is checked twice, as a record and '
               'against the library, before an entry is read'),
              ('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/catalog/a_store_is_offered_to_an_episode_as_plain_search_and_read_operations_that_say_what_they_hand_back_and_what_they_leave_to_it.py',
               'the same form of lookups adjusted for a live public database and for a library of launch '
               'instructions, and how an Episode binds each operation as one of its tools'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_claim_tester_that_sends_rounds.py',
               'an Episode that offers a lookup of this guidance among its choices each go, as a step that '
               'earns nothing, beside the child that brings the evidence'),
              ('instructions/lessons/experimental_activity_evidence_evidence_axis_instructions/instruction_view/from_a_frozen_library_to_the_heads_commission_and_the_task_text_of_its_axis.py',
               'what the entry that process.entry hands back shows of a stored record: the guidance view '
               'made by code for each version of record, with the source rows and everything that scores '
               'left behind'))}
