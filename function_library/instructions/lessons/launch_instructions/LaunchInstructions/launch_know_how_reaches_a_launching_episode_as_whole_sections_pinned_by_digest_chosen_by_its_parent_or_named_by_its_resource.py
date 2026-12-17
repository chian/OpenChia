LESSON = {'topic': 'Know-how for launching work is kept as a frozen library of sectioned entries; the Episode that '
          'commissions a launch pins the sections its child needs by digest, the child is shown exactly '
          'those sections whole, a child that commissions again may add pins and never drop one, and a '
          'resource whose configuration names its entry brings those sections itself',
 'use_when': 'Episodes start jobs on different resources (a cluster, this machine, an outside service) and '
             'need resource-specific know-how (how to log in, where files go, how the scheduler or the '
             'service is used); deciding which instructions a commissioned Episode is given, how the parent '
             'hands them down in the assignment, how the child is shown them unchanged, how they pass down a '
             'chain of commissions, and when a resource should bring its own instructions instead of a '
             'parent choosing them',
 'files': ('task.py', 'messages/msg_to_child.py', 'messages/read_from_parent.py'),
 'says': 'The point. Know-how for launching is not written into any Episode. It is a library of entries, '
         'each split into sections, frozen once for the run. The Episode that commissions a launch chooses '
         'which sections its child needs and pins them: each pin names the entry, the section and the '
         "section's sha256, and the selection names the library. The pins ride in the child's assignment, "
         'and the child is shown exactly those sections, each one whole, or is refused if the text is no '
         'longer what was pinned. What reaches the child is made small by which sections the parent chose, '
         "never by cutting a section's text.\n"
         '\n'
         'The path, step by step.\n'
         '1. The library. LaunchInstructions.freeze(directory, source=) freezes one folder of know-how with '
         "ToolKnowledge's snapshot (each section copied, with its digest and line count, under an index "
         'whose identity is the hash of its content) and names it launch_instructions_<that hash>. The '
         'library ships under LIBRARY_ROOT (instructions/launch/): a shared library at the top and one '
         'folder per kind of evidence with its own index, so each Episode family freezes its own; entries '
         'carry resource_kinds (api, local, hpc), and a kind with outside services adds api entries the '
         'others do not have. A directory already frozen is opened as it is, so a resumed run keeps the '
         'snapshot it began with and an edit of the source reaches only a new run.\n'
         "2. The parent chooses. An Episode that may commission a launch is given context() (the library's "
         'identity and entry count, the tool that searches it, and the role '
         'launch_instructions_not_inventory_or_scientific_evidence) with the INSTRUCTIONS text beside it. It '
         'searches and reads the library (the lesson on a store offered as plain operations) and pins with '
         'select([{entry_id, section_id}, ...]), from one entry or several. The caller names only sections: '
         'the pair form is closed, and the digest is always taken from the frozen index, never supplied. '
         "select reads one line of each pinned section, which makes the library check the whole file's bytes "
         'against its digest without returning a second copy of the text.\n'
         "3. The pins ride down. The parent puts the selection under launch_instructions in the child's "
         'assignment. SELECTION_SCHEMA is copied into each assignment form as an optional property, left out '
         'of required, and validate_selection is called where the assignment is checked, so an assignment '
         'with no instructions is as valid as one with many.\n'
         '4. The child is shown them. materialize(selection) returns the selection and, for each pin, the '
         'whole section as read (its text, section_sha256, total_lines), reading every line; None gives '
         'None. It refuses a selection made against another library '
         '(launch_instruction_selection_library_mismatch), a pin whose digest differs from the frozen index '
         '(launch_instruction_selection_digest_mismatch) and a section whose stored bytes no longer match '
         "(launch_instruction_section_bytes_changed). INSTRUCTIONS names what the child's decision is shown "
         'selected_launch_instructions: the exact sections already selected for this assignment.\n'
         '5. A chain of commissions. A child that commissions a further launch passes its pins on through '
         'retain_inherited_selection(inherited, selected): it returns selected only when every inherited pin '
         "(entry, section and digest) is among selected's, so the next Episode may be given more sections "
         'and never fewer; it refuses (launch_instruction_inheritance_conflict) a selected of null while '
         'something was inherited, a different library, or a missing or changed pin; with nothing inherited '
         'it returns selected as it is, null included.\n'
         '\n'
         'The form of a selection (validate_selection). Null, meaning nothing pinned, or a closed object: '
         'version launch_instruction_selection, library_id launch_instructions_ followed by 64 lowercase hex '
         'characters (so the id of a plain tool library, tool_knowledge_..., is refused), and sections, a '
         'list of at least one pin of exactly entry_id, section_id (non-empty text) and sha256 (64 lowercase '
         'hex). An empty list is not a selection: pinning nothing is written null. The same entry and '
         'section pinned twice is refused (launch_instruction_selection_duplicate). It accepts mappings and '
         'tuples, gives back a copy, and reads no disk and no resource: that the pins are true of the '
         'library is settled where the text is read.\n'
         '\n'
         'What the instructions decide: nothing. INSTRUCTIONS says they describe ways to work and do not '
         "select resources, enable tools, override the caller's constraints, establish current availability "
         'or supply scientific evidence; inventory and fresh observations stay separate; no read or '
         "selection is mandatory. Pinning is the parent's choice: an Episode that pins nothing is as valid "
         'as one that pins many, and added sections are more reading, not more obligations.\n'
         '\n'
         'The variation: a resource that brings its own instructions (for_resource). The path above is for '
         'know-how that depends on the job the parent is commissioning. Where the know-how belongs to the '
         "resource itself, the resource's configuration names it: launch_prompt_entry names an entry, "
         "launch_prompt_sections optionally lists its section ids (all the entry's sections when left out). "
         'for_resource(configuration) pins them through the same select and returns them through the same '
         'materialize, so they come in the same shape and under the same digest checks; a configuration with '
         'neither key gives None. INSTRUCTIONS names this resource_launch_instructions, supplied '
         'automatically from the same frozen library, and tells the model not to search for or select that '
         'prompt again. The adjustment is only who chooses the sections and when: the person configuring the '
         'resource, once, instead of the parent, for each commission. A designer wants it when every launch '
         'on a resource needs the same know-how whatever the job: as its docstring says, the configuration '
         'names a library entry, not an execution procedure, and a new resource supplies another entry while '
         'the same launching Episode and its general execution tools are kept. A configuration that names '
         'sections without an entry, an entry that is not non-empty text, or a section list that is empty, '
         'repeats an id or names a section the entry does not have is refused as a wrong configuration '
         '(launch_instruction_resource_entry_missing, ..._entry_invalid, ..._sections_invalid).\n'
         '\n'
         'Fixed numbers. 64 is the length of a sha256 in hex and one pin is the least a selection holds: the '
         'form of a pin and of a selection. The one-line read in select only forces the digest check. '
         "materialize asks for max(1, lines) lines because a read's limit is at least 1, so an empty section "
         'is still asked whole. None of these takes a decision from an Episode: which sections to pin, and '
         "whether to pin any, stays the parent's.",
 'shows': 'import json, pathlib, tempfile\n'
          'from function_library.instructions.launch_instructions import (\n'
          '    LaunchInstructions, retain_inherited_selection, validate_selection)\n'
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    root = pathlib.Path(folder)\n'
          "    (root / 'src').mkdir()\n"
          "    (root / 'src' / 'a.md').write_text('log in first\\n')\n"
          "    (root / 'src' / 'b.md').write_text('then submit\\nand wait\\n')\n"
          "    (root / 'src' / 'index.json').write_text(json.dumps({'version': 'tool_knowledge', 'entries': "
          '[\n'
          "        {'entry_id': 'launch-x', 'resource_kinds': ['hpc'], 'tool_names': [],\n"
          "         'sections': [{'section_id': 'access', 'path': 'a.md'}, {'section_id': 'queue', 'path': "
          "'b.md'}]}]}))\n"
          "    library = LaunchInstructions.freeze(root / 'frozen', source=root / 'src')\n"
          '\n'
          '    # the parent pins one section; the digest comes from the frozen index\n'
          "    pinned = library.select([{'entry_id': 'launch-x', 'section_id': 'access'}])\n"
          "    assert validate_selection(pinned) == pinned and len(pinned['sections'][0]['sha256']) == 64\n"
          '    shown = library.materialize(pinned)\n'
          "    assert [section['text'] for section in shown['sections']] == ['log in first\\n']\n"
          '    assert library.materialize(None) is None\n'
          '\n'
          '    # a child that commissions again may add pins, never drop one\n'
          "    more = library.select([{'entry_id': 'launch-x', 'section_id': 'access'},\n"
          "                           {'entry_id': 'launch-x', 'section_id': 'queue'}])\n"
          '    assert retain_inherited_selection(pinned, more) == more\n'
          "    for refused, call in (('launch_instruction_inheritance_conflict', lambda: "
          'retain_inherited_selection(more, pinned)),\n'
          "                          ('launch_instruction_selection_digest_mismatch', lambda: "
          'library.materialize(\n'
          "                              {**pinned, 'sections': [{**pinned['sections'][0], 'sha256': '0' * "
          '64}]}))):\n'
          '        try:\n'
          '            call()\n'
          '        except ValueError as error:\n'
          '            assert str(error) == refused\n'
          '        else:\n'
          '            raise AssertionError(refused)\n'
          '\n'
          "    # the variation: the resource's configuration names its own sections\n"
          "    own = library.for_resource({'launch_prompt_entry': 'launch-x', 'launch_prompt_sections': "
          "['queue']})\n"
          "    assert own['sections'][0]['text'] == 'then submit\\nand wait\\n'\n"
          "    assert [pin['section_id'] for pin in own['selection']['sections']] == ['queue']\n"
          "    assert len(library.for_resource({'launch_prompt_entry': 'launch-x'})['sections']) == 2\n"
          '    assert library.for_resource({}) is None',
 'runs': 'python',
 'with': ('validate_selection', 'retain_inherited_selection'),
 'seen_in': (('instructions/launch_instructions.py',
              'LaunchInstructions: freeze and context (the library and its identity), select (pins by '
              'digest, the one-line read that forces the digest check), materialize (each pinned section '
              "whole, refused on another library or a changed digest), for_resource (the resource's own "
              'sections through the same select and materialize); validate_selection and SELECTION_SCHEMA '
              '(the closed form, null for nothing pinned); retain_inherited_selection (add, never drop); '
              'INSTRUCTIONS (selected_launch_instructions, resource_launch_instructions, and what '
              'instructions do not decide); LIBRARY_ROOT, the folder instructions/launch/ whose index.json '
              'holds the shared entries (one for a cluster, one for this machine) and whose folders hold one '
              'library per kind of evidence, some adding api entries'),
             ('tools/tool_knowledge.py',
              'the snapshot underneath: freeze opens an already frozen directory as it is, read checks a '
              "section's bytes against its digest before returning any line"),
             ('records/practical_execution_records.py',
              'ASSIGNMENT_SCHEMA takes SELECTION_SCHEMA as the optional launch_instructions of a local or '
              'cluster assignment; validate_assignment checks it with validate_selection and keeps the copy '
              'it returns'),
             ('forms/sequence_homology_evidence_execution_contracts.py',
              'API_ASSIGNMENT_SCHEMA and API_SERVICE_ASSIGNMENT_SCHEMA take the same optional selection; '
              'validate_api_assignment and validate_api_service_assignment check it'),
             ('forms/evolutionary_history_evidence_execution_contracts.py',
              'the same two API assignment forms; differs only in an import'),
             ('forms/gene_context_evidence_execution_contracts.py',
              'the same two API assignment forms; differs only in an import'),
             ('forms/structural_homology_evidence_execution_contracts.py',
              'the same two API assignment forms; differs only in an import')),
 'leads_to': (('acquisition/lessons/experimental_activity_evidence_experimental_database_acquisition/catalog/a_store_is_offered_to_an_episode_as_plain_search_and_read_operations_that_say_what_they_hand_back_and_what_they_leave_to_it.py',
               'how the parent searches and reads the library before it pins: the four operations, the '
               'resource_kind filter, and refusals that come back as outcomes'),
              ('tools/lessons/tool_knowledge/ToolKnowledge/freezing_the_instruction_library_for_a_run.py',
               'what a freeze refuses (a section path outside the source, an id twice, another version), the '
               'staging and one rename that leave no half library, and the refusal of a library whose index '
               'no longer hashes to its identity'),
              ('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'the closed local and cluster assignment that carries the pins as its optional '
               'launch_instructions, and the facts a commissioned job is judged by'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/validate_target/commissioned_work_is_a_closed_assignment_and_comes_back_as_a_handoff_that_names_its_run_its_episode_and_its_request.py',
               'the assignment forms for work at an outside service, which carry the same optional '
               'selection, and the handoff a commissioned launch comes back as'),
              ('instructions/lessons/sequence_homology_evidence_execution_guidance/recipe/how_work_is_run_is_shown_to_the_episode_as_one_recipe_of_shared_sections_by_the_resource_it_runs_on.py',
               'the other way know-how reaches an Episode, for advice that depends only on the kind of '
               "resource: one recipe attached by code to every operation's instructions, with no parent "
               'choosing sections'))}
