LESSON = {'topic': "From a frozen library of ways to investigate to an Episode's starting commission and the task "
          'text of its axis: references made when the library is frozen, a closed record of guidance kept '
          'apart from its scoring and its sources, and a view made by code that shows the model the guidance '
          'only',
 'use_when': 'a parent commissions an Episode to investigate in a way chosen from a stored library (what '
             'kind of evidence to pursue, a way of thinking, which tools); deciding what the commission '
             'carries (the guidance itself or a reference to it), what of a stored guidance record the model '
             'is shown and what stays behind, how guidance is kept apart from how the answer is scored, and '
             'how to make guidance text from a stored record that was written to be graded rather than read',
 'files': ('task.py', 'goal.py', 'messages/read_from_parent.py'),
 'says': 'The point: the guidance an Episode investigates by travels as references and becomes text only '
         'where the model is asked. The commission names the chosen axis and thought pattern by pinned '
         "references into the run's frozen library; the Episode resolves them on every decision; and what "
         'the model reads is a view made by code from the record: the task text alone, never the source rows '
         'it came from and never anything that scores, with a goal text that says the guidance is how to '
         'investigate and not evidence about the target.\n'
         '\n'
         'The path, step by step.\n'
         '(1) Freezing and the starting commission are one step (freeze_selection), run by the caller of the '
         'run before any Episode starts, so the selection can only point at what was frozen. It freezes the '
         'library (see the lesson on whole or absent) and returns the directory and a selection: a version '
         'tag, the reference of the axis asked for, the reference of the first thought pattern of the '
         'library in the order of option ids as text, and the tools named. An axis the library does not hold '
         'or a tool the registry does not hold raises. The root carries that selection as its setting '
         "axis_selections[slot], and its message to the child puts it into the head's commission unchanged: "
         "the root's task.py says the references name entries of the run's frozen libraries by their "
         "digests, which only the run's caller has. The first thought pattern is a starting value made by "
         'code, not a choice taken from an Episode.\n'
         '(2) What the library may hold, each checked by the validator of its version when the library is '
         'frozen and again on every read (_validate_entry). A published instruction record (this module): '
         'exactly seven fields (entry_version, id, slot, name, description, investigation_instructions, '
         "evidence), slot 'evidence_axis', id the letter A and digits, a non-empty list of source rows of "
         'exactly six non-blank fields (case_group, case_id, source_url, source_locator, observation, '
         'limit); no place for criteria, grading levels or reader bindings. An axis record of the form '
         'module (an axis that also says what is measured and how it could be scored). An entry with no '
         'version: a thought pattern (use_when, boundary, live_alternatives, decision_guidance, and outcome '
         'contingencies of if_observed and then_consider) or an unversioned axis (claim_scope, boundary, '
         'distinctions, not_established). Any other version raises.\n'
         '(3) On every decision the head opens the frozen library and resolves the axis its commission names '
         '(axis_entry). The view is chosen by the version of the record: a published instruction record goes '
         'through instruction_view, an axis record through evidence_axis_instruction_view, and any other '
         "record (an unversioned axis included) is refused with an error. The library's own lookup of an "
         'option (instruction_entry, behind process.entry) uses the same two views and gives any other '
         'record as a copy.\n'
         '(4) The views. instruction_view checks the record and returns four fields: id, name, '
         "instruction_status 'published_investigation_instructions' and the investigation instructions; the "
         'description and the source rows stay behind (its docstring: the published task text without '
         'provenance or host metadata). evidence_axis_instruction_view makes guidance text from a record '
         "that has no separately reviewed prompt and labels it 'limited_existing_measurement_guidance': an "
         'opening paragraph that sends the Episode to investigate the supplied target by the named kind of '
         'evidence, starting from the supplied sequence, file contents or snippets with their boundaries, '
         "and needing no starting annotation; the record's description with a leading 'Score ' turned into "
         "'Investigate '; a paragraph asking for actual measurements with their subject, source, conditions, "
         'controls, units, bounds and uncertainty, keeping a finding on its own subject apart from the '
         'relationship that makes it informative about the target, leaving the missing unknown and counting '
         'repeated representations of one experiment once; then one paragraph per native measurement, '
         "'Examine <name>.' followed by its method requirements and comparison limits word for word. A line "
         'is left out when it was already kept, or when it names the extractor, a JSON pointer, a Store '
         'metric, this workflow, an unavailable extraction, a negative log10 or the summing of scores: the '
         "code's comment says those fields mix useful scientific limits with notes on how the reader was "
         'built and on the scoring policy, and neither belongs in the investigation. Its docstring: it never '
         'presents the draft scoring sheet and does not promote criteria, grading levels or reader metadata '
         'to task instructions, while resolve() still returns the exact record. The words left out are the '
         'notes known to be in these stored records; a library of other records has its own. The thought '
         'pattern is shown the same way: of its record the head shows only THOUGHT_FIELDS (id, name, '
         'description, use_when, live_alternatives, decision_guidance, outcome_contingencies, boundary), so '
         'its source rows stay behind too.\n'
         '(5) A goal text chosen by the same version is put beside the view. For a published instruction '
         'record it says selected instructions describe how to investigate and are not evidence about the '
         'target; for an axis record it says library sources are instruction provenance, not scientific '
         'evidence about the target, and that the selection is no prescribed sequence. Choosing text by the '
         'version is what lets one Episode be filled from either kind of record.\n'
         '\n'
         'Why the guidance is its own closed record: the module says it owns only the recurring '
         'investigation task text, its evidence rows are instruction provenance, and scoring sheets and the '
         'readers that fill them have separate contracts. Choose the published instruction record when what '
         'a chosen axis contributes is how to investigate and the scoring lives in its own sheets, graders '
         'and credit; choose the axis record (and its limited view) when the axis must also say what is '
         'measured and how it could be scored. The check of the instruction record is built as every '
         'closed-record check of the library is; what is particular is that every failure, those of the '
         "shared small checks included, is raised again as the one code 'evidence_axis_instruction_invalid' "
         'with the first error kept as its cause.\n'
         '\n'
         'The variation between the two kinds of head, and when a designer wants each.\n'
         '- Tools frozen as a library (sequence homology): its freeze_selection also freezes the named tools '
         'with their catalog entries from the registry into a tool library '
         "(settings['tool_library_directory']), all of resource 'local', and returns their full rows; the "
         'head resolves its selected tools from that frozen library (selected_tools). Its selection version '
         'comes from the construction records, and the head refuses a selection of any other version '
         '(selection_fields). Want this when what the model reads of a tool must stay as it was when the run '
         'started, as the guidance text does.\n'
         '- Tools by name (experimental activity): its freeze_selection gives each tool by name and resource '
         "only ('local' when its registry entry carries a configuration, 'api' otherwise), freezes no tool "
         "library, and defines its own selection version, which the head's selection form takes as any text; "
         'the head takes only the names and runs each through its registry, refusing a name the registry '
         "lacks (offered). It returns its library's directory under the key process_library_directory, while "
         "the head opens it from settings['library_directory']. Want this when the tools are the registry's "
         'own and their descriptions need not be pinned to the run.\n'
         '- The goal text added or put in place of the generic instructions. The experimental activity head '
         'always adds the goal text after its generic instructions. The sequence homology head lets the goal '
         'text replace its generic instructions when every evidence axis of the library is a published '
         'instruction record (replaces_default_instructions), and adds it after them otherwise.\n'
         '- Another thought pattern for a new child (experimental activity): process.revise resolves a '
         'different thought pattern against the frozen library, takes the tools named if the registry holds '
         'them, and prepares a selection a new child is commissioned with; it changes nothing of the Episode '
         'that prepared it. The sequence homology head has no such action and keeps its starting selection.\n'
         'The two copies of this module differ in one line, the import of the four small checks (from '
         'records/option_records.py here, from records/construction_records.py for sequence homology); the '
         'checks and the code raised are the same, so a record valid for one is valid for the other.\n'
         '\n'
         'Fixed numbers: none takes a decision from an Episode. "First" thought pattern is a starting value '
         "of the commission; the field lists, the A-and-digits id, the status words, the 'Score ' prefix, "
         'the opening paragraphs and the words left out are the form of a record and of one presentation of '
         'stored text, made automatically.',
 'shows': 'from function_library.instructions import '
          'experimental_activity_evidence_evidence_axis_instructions as m\n'
          'from function_library.configuration.experimental_activity_evidence_process_options import (\n'
          '    evidence_axis_instruction_view, instruction_entry)\n'
          '\n'
          'row = {"case_group": "g", "case_id": "c", "source_url": "u", "source_locator": "l", '
          '"observation": "o", "limit": "x"}\n'
          'entry = {"entry_version": m.VERSION, "id": "A105", "slot": "evidence_axis", "name": "Assay '
          'activity",\n'
          '         "description": "What the assay shows", "investigation_instructions": "Look for measured '
          'activity.",\n'
          '         "evidence": [row]}\n'
          'view = m.instruction_view(entry)\n'
          'assert set(view) == {"id", "name", "instruction_status", "investigation_instructions"}\n'
          'assert view["instruction_status"] == "published_investigation_instructions"\n'
          'assert instruction_entry(entry) == view\n'
          'for bad in ({**entry, "scoring": 1}, {**entry, "id": "P1"}, {**entry, "evidence": []}):\n'
          '    try:\n'
          '        m.validate_instruction_entry(bad)\n'
          '    except ValueError as error:\n'
          '        assert str(error) == "evidence_axis_instruction_invalid"\n'
          '    else:\n'
          '        raise AssertionError(bad)\n'
          '\n'
          'axis = {"id": "A1", "name": "Binding assays", "description": "Score binding measurements",\n'
          '        "native_measurements": [{"name": "affinity",\n'
          '            "method_requirements": ["State the units.", "The extractor reads the JSON '
          'pointer."],\n'
          '            "comparison_limits": ["State the units.", "Different buffers are not '
          'comparable."]}]}\n'
          'limited = evidence_axis_instruction_view(axis)\n'
          'text = limited["investigation_instructions"]\n'
          'assert limited["instruction_status"] == "limited_existing_measurement_guidance"\n'
          'assert "Investigate binding measurements" in text and "Examine affinity." in text\n'
          'assert "extractor" not in text and text.count("State the units.") == 1\n'
          'assert instruction_entry({"name": "another record"}) == {"name": "another record"}',
 'runs': 'python',
 'seen_in': (('instructions/experimental_activity_evidence_evidence_axis_instructions.py',
              'validate_instruction_entry: the closed record of guidance and its one code; instruction_view: '
              'the four fields the model is shown'),
             ('instructions/sequence_homology_evidence_evidence_axis_instructions.py',
              'the same record, check and view; only the import of the small checks differs'),
             ('configuration/experimental_activity_evidence_process_options.py',
              'freeze_selection: the library frozen and the tools given by name and resource, its own '
              'SELECTION_VERSION; _validate_entry: the check of each entry by its version; instruction_entry '
              'and evidence_axis_instruction_view: the view chosen by version, and guidance made from '
              'measurement descriptions'),
             ('configuration/sequence_homology_evidence_process_options.py',
              'freeze_selection: the process library and a tool library frozen, full tool rows of resource '
              'local, the selection version of the construction records; the same _validate_entry, '
              'instruction_entry and evidence_axis_instruction_view'),
             ('episodes/gene_annotation/task.py',
              "the root reads each head's selection from settings['axis_selections'] and puts it into the "
              'commission'),
             ('episodes/gene_annotation/messages/msg_to_child.py',
              "the selection goes into each head's assignment unchanged"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              'the selection form: two pinned references and the tools by name and resource'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'axis_entry returns the view and the goal text by version (INSTRUCTION_ENTRY_GOAL, '
              'EVIDENCE_AXIS_ENTRY_GOAL); decide shows the view and THOUGHT_FIELDS of the thought pattern; '
              'instructions() adds the goal text after the generic text; offered() takes the tool names; '
              'process_revise prepares another thought pattern for a new child'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'axis_entry returns the record and the view; instructions() picks INSTRUCTION_ENTRY_BODY or '
              'EVIDENCE_AXIS_BODY by version and replaces the generic text when '
              'replaces_default_instructions; selected_tools resolves the tools from the frozen tool '
              'library'),
             ('tools/tool_catalog.py',
              'ScientificToolLibrary.freeze and resolve_tool_info: the frozen tool library of the sequence '
              'homology head and the rows (name, description, resources, instructions) its selection '
              'carries'),
             ('records/construction_records.py',
              'SELECTION_VERSION and selection_fields: the sequence homology head refuses a selection of '
              'another version'),
             ('forms/experimental_activity_evidence_evidence_axis_contracts.py',
              'the axis record, the other version an axis can be kept as'),
             ('forms/sequence_homology_evidence_evidence_axis_contracts.py',
              'the same axis record for the other kind')),
 'leads_to': (('configuration/lessons/sequence_homology_evidence_process_options/SequenceHomologyEvidenceLibrary/what_a_run_reads_is_frozen_whole_or_absent_and_proved_again_on_every_read.py',
               'how the library the commission points into is frozen once, whole or absent, and proved again '
               'on every read'),
              ('records/lessons/construction_records/validate_selection/what_a_parent_chooses_for_a_child_is_one_closed_record_pinned_to_a_frozen_library.py',
               'the form of the selection this path makes: two references pinned by digest and the tools, '
               "checked as a record and again when resolved, and the child's own check that the axis named "
               'is its own'),
              ('forms/lessons/experimental_activity_evidence_evidence_axis_contracts/validate_evidence_axis_entry/an_axis_of_evidence_declares_what_is_measured_asked_and_proposed_for_scoring_in_one_record_checked_whole.py',
               'the other record an axis can be kept as, when it must also say what is measured and how it '
               'could be scored, and the measurements the limited guidance is made from'),
              ('literature/lessons/sequence_homology_evidence_literature_investigation_prompt/sequence_homology_evidence_literature_investigation_prompt/one_investigation_instruction_shared_by_two_heads_kept_whole_swapped_at_one_span_or_used_only_as_a_fallback.py',
               'the generic instruction the goal text is added to or put in place of: the shared text, the '
               'span each head swaps, and when the sequence-homology head leaves the shared text out for a '
               'published instruction'),
              ('episodes/lessons/gene_annotation/what_each_child_is_told.py',
               "the rest of the head's commission beside the selection: the fixed objective, the scope with "
               'no proposed answer, the credit unit and the records passed in custody'))}
