LESSON = {'topic': 'What a parent chooses for a child is one closed record: two references that pin entries of a '
          "frozen library by the library's id and the entry's content digest, checked twice, and the chosen "
          'tools; one record kind for each kind of evidence, and the same choice kept in a full form, a '
          'short form and a view for the parent',
 'use_when': 'a parent chooses how a child is to work (which line of investigation, which way of thinking, '
             'which tools) from published entries that are edited over time, and the choice must reach the '
             'child as controlled data that still means exactly the entry that was chosen; a model picks an '
             'option from a library and later code must read what was picked, not what the text has since '
             'become; two kinds of evidence share a record shape and a record of one must not pass for the '
             'other',
 'files': ('task.py', 'messages/msg_to_child.py', 'messages/read_from_parent.py'),
 'says': 'The point: the choice of how a child works is not text the parent writes but a record of four '
         'fields (a version tag, the evidence-axis option, the thought-pattern option, child_tool_info), and '
         'the two options are references, never the entries themselves. A reference is five fields: a '
         'version tag, library_id, the slot, the option id inside the slot and entry_sha256. It names one '
         "entry of one frozen copy of the library by the digest of that entry's content, so it stays true or "
         'becomes refusable; it can never quietly come to mean another text.\n'
         '\n'
         'How it works. scientific_digest is the SHA-256 of the canonical finite-JSON form of a value, so '
         'the same content has the same digest whatever order its keys were written in. The library makes '
         'the references: when it is frozen it digests each entry and each list of sources, its own id is '
         'the digest of its index taken without the id, and it hands every option out with its reference '
         'already made (headers, reference). A model that chooses never builds a reference; it copies one it '
         'was shown. A reference is then checked twice, for two different faults. validate_option_ref '
         'refuses one of the wrong form: not exactly the five fields, another version tag, a digest that is '
         'not 64 lowercase hex characters, an option id whose letter does not fit its slot (A for the '
         "evidence axis, P for the thought pattern). It cannot know the library. The library's resolve runs "
         'that check again, refuses an option id it does not hold, refuses a reference that differs in any '
         'field from the one it would itself make (an older digest, another library), and only then reads '
         "the entry, recomputing the entry's and its file's digests against the frozen index; every call "
         'also re-checks the index files. So a selection that passes its own check can still be refused when '
         'it is resolved: the first check is of the record, the second of whether the run holds what it '
         'names.\n'
         '\n'
         'validate_selection is the record check of the whole choice: it copies the value through canonical '
         'JSON and hands back that detached copy, demands exactly the four fields and the selection tag, '
         "checks each reference (a bad reference raises the reference's own code), requires the first to be "
         'in the evidence-axis slot and the second in the thought-pattern slot, and requires both to name '
         'one library: one selection draws on one frozen library. It does not look into the library. The '
         'child that reads the commission adds the one thing a record cannot know: the evidence-axis option '
         'must be its own axis, and a selection naming another is refused (read_from_parent). '
         'selection_fields gives the three field names after checking only the tag, without copying; the '
         "head's decision reads both options through it and resolves them.\n"
         '\n'
         'One choice, three forms. The full selection, which the child reads, carries each tool as name, '
         'resources (api, local or hpc), description and instructions. selector_selection keeps only name '
         "and resources and keeps the selection's tag; the selection check refuses it afterwards, so the "
         'short form is a value to hold or compare, not a commission. parent_selection_view keeps name, '
         'description and resources, leaves the instructions out and takes its own tag, checked by '
         "validate_parent_selection_view; because the tags differ, neither check accepts the other's record. "
         "A designer who needs a parent to see its choice without each tool's long instructions builds the "
         'view this way: derive it from the checked whole, give it its own tag and check, keep the '
         'references as they are. No Episode in this library calls the short form or the view; they are what '
         'this record kind can give.\n'
         '\n'
         'Where the starting selection comes from: the step that freezes the library builds it '
         '(freeze_selection: the axis asked for, the first thought pattern in the order of option ids, the '
         'named tools), and the parent commissions the head with it from its settings. That is a starting '
         'commission made by code. The head keeps the selection it was given for its whole run. The '
         "experimental-activity head's model can search the frozen library and choose another thought "
         'pattern and tools, but only for a new child (see the lesson this leads to); the sequence-homology '
         "head is offered no lookups of the library. The module's docstring says what these records are not: "
         "they identify information a parent selected, carry no evidence and decide neither a child's action "
         'nor its credit. Freezing keeps a run from reading a library that moved under it; it is not a gate '
         "on what may be chosen. Where the choices are few, fixed and part of the Episode's own folder (the "
         'child slots of the same task.py), the model names them directly and no reference or digest is '
         'needed.\n'
         '\n'
         'The variation, between the two kinds of evidence that use this. (1) The reference check is written '
         'once for each kind (option_records holds the experimental-activity one): the same five fields and '
         'checks, with only the version tag and the error codes changed. Because the tag is part of the '
         'exact comparison, a reference made for one kind has every right field and is still refused by the '
         'other, and a failure names the kind it came from. Make this adjustment wherever two kinds of '
         "evidence share a record shape and a record must not cross between them. That kind's library and "
         'its instruction record import the small checks of its own records module, so the checks of a kind '
         'are written once. (2) The tools are pinned differently. In the sequence-homology kind the '
         'selection carries full tool rows, the selection check refuses the short form, and a second frozen '
         'library holds the tools: when the head resolves its tools, a full row that differs from the frozen '
         "row is refused, so each tool's instructions are pinned as the options are. In the "
         'experimental-activity kind there is no tool library: the selection carries only name and '
         'resources, the head reads only the names (offered() refuses a name its registry lacks and offers '
         'the head those of the selected tools its own role runs), and the selection is checked by the '
         "closed forms of the head's read_from_parent rather than by a records function (its version tag is "
         "taken as any text; only the references' tags are declared). Those forms check neither that each "
         'reference is in its own slot, nor that both name one library, nor the form of the digests; '
         'resolving a reference against the frozen library refuses one of the wrong form or of another '
         'library. A designer pins full rows where the instructions handed with each tool must be exactly '
         'what was frozen, and passes names where the child runs its tools from its own registry and is '
         'handed no instructions.\n'
         '\n'
         'Fixed forms: the option ids are A or P and a number, the digests 64 hexadecimal characters, the '
         'resource kinds three. They are forms of identifiers; no decision of an Episode turns on them.',
 'with': ('validate_option_ref',
          'scientific_digest',
          'selection_fields',
          'selector_selection',
          'parent_selection_view',
          'validate_parent_selection_view'),
 'shows': 'from function_library.records import option_records\n'
          'from function_library.records.construction_records import (OPTION_REF_VERSION, SELECTION_VERSION, '
          'parent_selection_view,\n'
          '    scientific_digest, selector_selection, validate_option_ref, validate_parent_selection_view, '
          'validate_selection)\n'
          '\n'
          'ref = lambda slot, option, library="a" * 64: {"version": OPTION_REF_VERSION, "library_id": '
          'library, "slot": slot, "option_id": option, "entry_sha256": "b" * 64}\n'
          'tool = {"name": "state.query", "resources": "local", "description": "reads the store", '
          '"instructions": "ask by scope"}\n'
          'selection = {"version": SELECTION_VERSION, "evidence_axis": ref("evidence_axis", "A101"), '
          '"thought_pattern": ref("thought_pattern", "P1"), "child_tool_info": [tool]}\n'
          'checked = validate_selection(selection)\n'
          'assert checked == selection and checked is not selection\n'
          'assert scientific_digest({"a": 1, "b": 2}) == scientific_digest({"b": 2, "a": 1})\n'
          '\n'
          'def refused(check, value):\n'
          '    try:\n'
          '        check(value)\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          '    raise AssertionError\n'
          '\n'
          'assert refused(validate_selection, {**selection, "thought_pattern": ref("thought_pattern", "P1", '
          '"c" * 64)}) == "sequence_homology_evidence_selection_invalid"\n'
          'assert refused(validate_option_ref, ref("thought_pattern", "A2")) == '
          '"sequence_homology_evidence_option_ref_invalid"\n'
          'short = selector_selection(selection)\n'
          'assert short["child_tool_info"] == [{"name": "state.query", "resources": "local"}]\n'
          'assert refused(validate_selection, short) == "scientific_canonical_tool_info_required"\n'
          'view = parent_selection_view(selection)\n'
          'assert validate_parent_selection_view(view)["child_tool_info"] == [{"name": "state.query", '
          '"description": "reads the store", "resources": "local"}]\n'
          'assert refused(validate_selection, view) == "sequence_homology_evidence_selection_invalid"\n'
          'assert refused(option_records.validate_option_ref, selection["evidence_axis"]) == '
          '"experimental_activity_evidence_option_ref_invalid"\n'
          'assert option_records.validate_option_ref({**selection["evidence_axis"], "version": '
          'option_records.OPTION_REF_VERSION})["option_id"] == "A101"',
 'runs': 'python',
 'seen_in': (('records/construction_records.py',
              'validate_option_ref and validate_selection: the two record checks of the sequence-homology '
              'kind; selector_selection, parent_selection_view and validate_parent_selection_view: the short '
              'form and the view, each with its tag; selection_fields; the module docstring on what the '
              'records are not'),
             ('records/option_records.py',
              'the same reference check for the experimental-activity kind: only the version tag and the '
              'error codes (the reference code and the JSON code) differ; the module holds only the shared '
              'small checks, the two slots, the tag and scientific_digest, and no selection or revision '
              'record'),
             ('configuration/sequence_homology_evidence_process_options.py',
              'the library that makes and resolves the references: _reference, headers and reference hand '
              'them out, resolve checks the form then compares with its own reference, _read_selected '
              'recomputes the digests; freeze_selection builds the starting selection with full tool rows '
              'from a frozen tool library'),
             ('configuration/experimental_activity_evidence_process_options.py',
              'the same library for the other kind, built on option_records; its freeze_selection gives tool '
              'rows of name and resources only, and its SELECTION_VERSION is defined here'),
             ('tools/tool_information.py',
              'the tool rows: tool_info_selection accepts the short or the full rows, selectors and '
              'parent_view make the derived forms, and the docstring says information cannot enable an '
              'operation in a receiver with no binding for it'),
             ('tools/tool_catalog.py',
              'ScientificToolLibrary.resolve_tool_info: a full row that differs from the frozen row is '
              'refused, so the sequence-homology tools are pinned as the options are'),
             ('instructions/sequence_homology_evidence_evidence_axis_instructions.py',
              'the record an evidence-axis entry is, checked with the small checks of construction_records'),
             ('instructions/experimental_activity_evidence_evidence_axis_instructions.py',
              'the same, checked with the small checks of option_records'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              "the parent puts the selection its settings give for each axis into the head's assignment"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              'validate_selection is the first check of a commission; the head then requires its own axis'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'axis_entry and the decision read the two options through selection_fields and resolve them; '
              'selected_tools resolves the tools in the frozen tool library'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              "the other kind's selection checked by closed forms: OPTION_REF_FORM with its declared tag, "
              "tool rows of name and resources, the selection's own tag any text; the head requires its own "
              'axis'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'OPTION_REF and TOOL_SELECTOR: the reference and the tool row as a model writes them; '
              'axis_entry and the decision resolve the options; offered() takes the tool names and refuses '
              'one the registry lacks')),
 'leads_to': (('records/lessons/construction_records/validate_child_selection/a_proposed_alternative_keeps_the_digest_of_what_it_departs_from_and_starts_nothing.py',
               'how a parent prepares a different selection for a new child as a record that starts nothing, '
               'and how the child tells an alternative commission from an ordinary one'),
              ('instructions/lessons/experimental_activity_evidence_evidence_axis_instructions/instruction_view/from_a_frozen_library_to_the_heads_commission_and_the_task_text_of_its_axis.py',
               'the step that freezes the library and makes the starting selection, and how the head turns '
               'the references it was commissioned with into the text its model reads'),
              ('configuration/lessons/sequence_homology_evidence_process_options/SequenceHomologyEvidenceLibrary/what_a_run_reads_is_frozen_whole_or_absent_and_proved_again_on_every_read.py',
               'how the library these references pin is frozen whole or not at all and proved again on every '
               'read, which is what lets a reference be refused when it is resolved'),
              ('tools/lessons/tool_information/parent_view/what_a_deciding_Episode_is_shown_of_a_tool.py',
               "why a chooser is shown each tool's name, description and resource and not its instructions, "
               "the row the parent's view of a selection is made of"))}
