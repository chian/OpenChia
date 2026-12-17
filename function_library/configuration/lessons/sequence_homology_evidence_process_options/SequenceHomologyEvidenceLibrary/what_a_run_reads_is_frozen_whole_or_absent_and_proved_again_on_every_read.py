LESSON = {'topic': 'What a run reads is frozen once into a place it owns, so that it is whole or absent: built beside '
          'its place, checked by opening it, published by one rename, and proved again on every read; with '
          'the two adjustments made for a frozen tool list and for a saved user setting',
 'use_when': 'a run must read a library of instructions, options or tool descriptions that other people keep '
             'editing, and what the run reads must stay exactly what it started with, even when it is '
             'resumed, started twice at once, or its source is changed or removed; saving a file that other '
             'runs read later so that a crash or a second writer never leaves half of it; deciding whether '
             'an existing copy is taken as it is, refused when it differs, or replaced',
 'files': ('task.py', 'episode.py'),
 'says': 'The point: a library a run reads is a directory the run owns, made once from the published source '
         'and never changed afterwards, and every read of it proves it is still what was made. Nobody ever '
         'sees it half-written, two starts of one run cannot make two of it, and a later edit of the '
         'published source cannot change the run. The freeze is an operational rule of the run, not a gate '
         'on what an Episode may choose: the Episode that reads the library chooses among its options '
         'freely.\n'
         '\n'
         'How it is made (SequenceHomologyEvidenceLibrary.freeze; ExperimentalActivityEvidenceLibrary.freeze '
         'is the same code). (1) If the place already holds an index.json, the snapshot there is opened and '
         'returned, whether or not the source has changed or gone: the code says a previous run snapshot '
         'remains authoritative even if its source has since changed or disappeared, so a resumed run reads '
         'what it started with. A place that exists and is not an empty directory raises. (2) The whole '
         'source is checked before anything is published, the index and the table before the staging is made '
         'and each body as it is copied into the staging: its index (format, the evidence-axis and '
         'thought-pattern slots and, if present, a tools slot, counts that agree with the entries, ids of '
         'the form A, P or T and digits, no id or path twice, each source row id of the form E-<option '
         'id>-<number> used once), its table of source rows (each row an evidence id, an option id and the '
         "six source fields, no evidence id twice, each naming an option of the index), and each entry's "
         'body against its index row and against its source rows (the rows a body carries must equal its '
         'rows of the table, in order). Entries of the tools slot are checked in the index and left out of '
         'this library. (3) The files are written into a temporary directory made beside the place (in the '
         'same parent, so the rename stays on one filesystem): one body file and one source-rows file per '
         'option, a copy of the source index, and last the manifest index.json, whose library_id is the '
         'digest of the manifest without that id. (4) The staged directory is opened as a library, which '
         'checks everything again from the bytes on disk. (5) Only then is it moved into place by one '
         'rename. If another start published the same place meanwhile, the rename fails for that reason '
         "alone and the loser returns the winner's library (the code: a concurrent publication owns the "
         "destination, and its source cannot be replaced by the losing freeze); the loser's staging is "
         'removed with its temporary directory. Any other failure of the rename is raised.\n'
         '\n'
         'How it is read (the constructor and every read after). Opening checks the manifest (its fields, '
         'that library_id is the digest of the rest, that the file is exactly the canonical text it would be '
         'written as), the copy of the source index against both of its digests, and every entry against the '
         "index; then it reads each option's body and rows once to prove them and drops them: only the index "
         'stays in memory (the module: bodies and source rows are selected disk reads). Every public read '
         're-hashes the two index files before it answers; reading an option re-hashes its body and its rows '
         'both as canonical data and as file bytes and checks the body again. A change raises with a code '
         'that names what changed (snapshot, entry, sources). headers() lists options in the order of their '
         'ids as text, so A10 comes before A2; reference(option_id) is the pinned reference the library '
         'itself makes (library id, slot, option id, entry digest); resolve(option_ref) refuses a reference '
         'of the wrong form or one that differs from the reference the library would make, and otherwise '
         'gives the body. The cost of this design is a re-hash of files on every read.\n'
         '\n'
         'The variation, and when a designer wants each adjustment.\n'
         '- An existing copy that differs from what is asked for is refused (the frozen tool library, '
         'ScientificToolLibrary.freeze in tools/tool_catalog.py). It is staged beside its place and '
         'published by one rename in the same way, without opening the staged copy first (it is one '
         'index.json made from the catalog in hand), but the caller hands the whole content (the catalog of '
         'tools) in the call, and an index.json already at the place is compared with it: a different '
         'catalog (or, when resource catalogs are given, a resource contract that does not match) raises '
         "'scientific_tool_catalog_changed'. A start that loses the race calls freeze again and so goes "
         'through the same comparison. Want this when the caller states the content in full at every start, '
         'so a second start with different content is a mistake to be said aloud rather than one copy '
         'silently winning. Take the existing copy as it is (the library above) when the content comes from '
         'a published source outside the run that may have moved or gone by the time the run resumes.\n'
         '- A file that is meant to be replaced (a saved user setting, save_ncbi_contact in '
         'configuration/configuration_public_configuration.py and its copies). It is one small file: the '
         'text is written to a temporary file made in the same folder, flushed and fsynced, moved over the '
         'target with os.replace, and the folder is fsynced (the library freezes above do not fsync: they '
         'rely on the staging and the one rename); the temporary file is removed if anything fails. A reader '
         'sees the old file or the new one, never part of one. Here the last save wins, because the file '
         "holds the user's current default and saving is for a value the user explicitly supplied; the file "
         'is a closed form ([public] with ncbi_email only) and a file holding anything else is refused '
         'before anything is written, so replacing it never drops what else it held. A run does not read '
         "this file as it is later: configured_tools freezes the contact it resolved into the run's own "
         'settings, so reopening the run gives the same value. Want replacement for a setting a person '
         'changes between runs; want a frozen, never-replaced copy for what one run reads from start to '
         'end.\n'
         '\n'
         'Fixed forms, not decisions: the id patterns, the source-row id pattern and the 64-character '
         'digests are the forms of identifiers; the prefixes of the temporary names are names. No decision '
         'of an Episode turns on any of them.\n'
         '\n'
         'The two library copies are the same class made for two kinds of evidence: they differ only in '
         "their error codes (each begins with its kind's name) and in the records module whose reference "
         "form and small checks they take, whose reference tags differ, so a reference made by one kind's "
         "library is refused by the other's.",
 'shows': 'import json, tempfile, pathlib\n'
          'from function_library.configuration.sequence_homology_evidence_process_options import '
          'SequenceHomologyEvidenceLibrary\n'
          '\n'
          'with tempfile.TemporaryDirectory() as folder:\n'
          '    folder = pathlib.Path(folder)\n'
          '    source = folder / "published"\n'
          '    (source / "entries").mkdir(parents=True)\n'
          '    ev = {"case_group": "g", "case_id": "c1", "source_url": "u", "source_locator": "l", '
          '"observation": "o", "limit": "x"}\n'
          '    bodies = {\n'
          '        "A1": {"id": "A1", "slot": "evidence_axis", "name": "Binding assays", "description": '
          '"Score binding measurements",\n'
          '               "evidence": [ev], "claim_scope": "s", "boundary": "b", "distinctions": ["d"], '
          '"not_established": ["n"]},\n'
          '        "P1": {"id": "P1", "slot": "thought_pattern", "name": "Compare alternatives", '
          '"description": "Weigh live alternatives",\n'
          '               "evidence": [], "use_when": "u", "boundary": "b", "live_alternatives": ["a"], '
          '"decision_guidance": ["g"],\n'
          '               "outcome_contingencies": [{"if_observed": "i", "then_consider": "t"}]},\n'
          '    }\n'
          '    entries = []\n'
          '    for key, body in bodies.items():\n'
          '        (source / "entries" / (key + ".json")).write_text(json.dumps(body))\n'
          '        entries.append({"id": key, "slot": body["slot"], "name": body["name"], "description": '
          'body["description"],\n'
          '                        "detail_path": "entries/" + key + ".json",\n'
          '                        "source_evidence_ids": ["E-A1-1"] if key == "A1" else []})\n'
          '    (source / "index.json").write_text(json.dumps({"format": "research_three_slot_options", '
          '"status": "draft",\n'
          '        "slots": [{"slot": "evidence_axis", "catalog": "entries", "count": 1},\n'
          '                  {"slot": "thought_pattern", "catalog": "entries", "count": 1}], "entries": '
          'entries}))\n'
          '    (source / "option_sources.json").write_text(json.dumps({"meaning": "where each instruction '
          'came from",\n'
          '        "rows": [{"evidence_id": "E-A1-1", "option_id": "A1", **ev}]}))\n'
          '    library = SequenceHomologyEvidenceLibrary.freeze(folder / "run" / "process_library", '
          'source=source)\n'
          '    assert [h["option_ref"]["option_id"] for h in library.headers()] == ["A1", "P1"]\n'
          '    ref = library.reference("A1")\n'
          '    assert library.resolve(ref)["name"] == "Binding assays"\n'
          '    (source / "index.json").unlink()\n'
          '    again = SequenceHomologyEvidenceLibrary.freeze(folder / "run" / "process_library", '
          'source=source)\n'
          '    assert again.reference("A1") == ref\n'
          '    (folder / "run" / "process_library" / "entries" / "A1.json").write_text("{}")\n'
          '    try:\n'
          '        library.resolve(ref)\n'
          '    except ValueError as error:\n'
          '        assert str(error).endswith("entry_changed")\n'
          '    else:\n'
          '        raise AssertionError("a changed file is read")\n',
 'runs': 'python',
 'seen_in': (('configuration/sequence_homology_evidence_process_options.py',
              'SequenceHomologyEvidenceLibrary.freeze: the existing snapshot taken as it is, the source '
              'checked whole, the staging beside the place, the open of the staged copy, the one rename and '
              'the loser of a race returning the winner; __init__, _check_index and _read_selected: what is '
              'proved on opening and on every read'),
             ('configuration/experimental_activity_evidence_process_options.py',
              'ExperimentalActivityEvidenceLibrary: the same class; its codes begin with its own kind and it '
              'takes its reference form and small checks from records/option_records.py, whose reference tag '
              'differs'),
             ('records/construction_records.py',
              'the reference form, the slots, the digest and the small checks the sequence homology copy '
              'stands on'),
             ('records/option_records.py',
              'the same checks with their own reference tag, for the experimental activity copy'),
             ('tools/tool_catalog.py',
              'ScientificToolLibrary.freeze: the same staging and rename, adjusted to compare an existing '
              "copy with the catalog asked for and raise 'scientific_tool_catalog_changed', and to call "
              'freeze again after losing a race'),
             ('configuration/configuration_public_configuration.py',
              'save_ncbi_contact: one setting file replaced whole through a temporary file in its own '
              'folder, fsync of the file and the folder, os.replace, and a closed form refused when it holds '
              'anything else; configured_tools: the resolved setting frozen into the run'),
             ('configuration/evolutionary_history_evidence_public_configuration.py',
              'the same save_ncbi_contact'),
             ('configuration/gene_context_evidence_public_configuration.py', 'the same save_ncbi_contact'),
             ('configuration/experimental_activity_evidence_public_configuration.py',
              'this copy reads the contact setting and has no save'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "decide opens the frozen library from settings['process_library_directory'] on every decision, "
              "and selected_tools opens the frozen tool library from settings['tool_library_directory']"),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              "open_library opens the frozen library from settings['library_directory'] wherever it is "
              'read')),
 'leads_to': (('configuration/lessons/sequence_homology_evidence_process_options/catalog/the_lookups_of_a_frozen_library_are_read_only_tools_whose_failures_come_back_as_outcomes.py',
               'how this library is offered to a model as three read-only lookups whose refusals come back '
               'as outcomes'),
              ('records/lessons/construction_records/validate_selection/what_a_parent_chooses_for_a_child_is_one_closed_record_pinned_to_a_frozen_library.py',
               'how a reference into this library is made, carried to a child in its commission and checked '
               'as a record, before resolve gives the last check against the library itself'),
              ('instructions/lessons/experimental_activity_evidence_evidence_axis_instructions/instruction_view/from_a_frozen_library_to_the_heads_commission_and_the_task_text_of_its_axis.py',
               'what is made from the frozen library: the starting commission of a head and the task text of '
               'its axis, with the source rows left behind'),
              ('tools/lessons/tool_catalog/ScientificToolLibrary/a_frozen_copy_of_the_tools_an_episode_may_use.py',
               'the frozen tool library itself: what a parent is shown of each tool and the contracts an '
               'Episode binds from it'),
              ('configuration/lessons/configuration_public_configuration/ncbi_contact/a_contact_setting_for_a_public_service.py',
               'the whole saved setting that the replaced file holds: where its value is taken from, how a '
               'run keeps the value it started with, and the one call refused without it'))}
