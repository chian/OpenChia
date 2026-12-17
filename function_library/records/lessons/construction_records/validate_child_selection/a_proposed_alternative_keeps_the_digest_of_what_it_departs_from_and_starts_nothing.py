LESSON = {'topic': 'A different way of working for a child is prepared as a record that starts nothing: the proposed '
          'selection with the digest of the selection it departs from, and a record of which invocation and '
          'which preparation it came from, which the alternative child carries',
 'use_when': 'an Episode keeps its own way of working for its whole run but may want another approach tried '
             '(another way of thinking, other tools) by a new child; the proposal must say what it is a '
             'change from, the child and any later reader must be able to tell an alternative commission '
             'from an ordinary one, and preparing the proposal must not itself start, change or earn '
             'anything',
 'files': ('task.py', 'messages/msg_to_child.py', 'messages/read_from_parent.py'),
 'says': 'The point: an alternative is prepared and commissioned in two separate acts. Preparing gives back '
         'two records and nothing else: a child selection (a version tag, parent_selection_sha256, and a '
         'whole selection that passes validate_selection), whose digest is that of the selection the parent '
         'itself holds, so a reader can say what the proposal departs from; and a revision origin (a version '
         'tag, parent_invocation_ref, preparation_operation_ref), which names the invocation that prepared '
         'it and the preparation step itself. Preparing changes no current process, starts no child and is '
         'no observation, so it earns nothing. Commissioning is a later, separate choice of the parent, '
         'which copies the proposed selection and the revision origin into the assignment of a new child; '
         'the revision origin is what marks that child as an alternative approach, and an ordinary '
         'commission has none.\n'
         '\n'
         'How the path runs where it is built (the experimental-activity head, process_revise in its '
         'task.py). The Episode is told to keep its own axis, thought pattern and tools for its run; '
         'process_revise prepares another for a new child. It checks its arguments, resolves the proposed '
         'thought pattern in the frozen library (a reference that does not resolve is returned as an invalid '
         'action, not raised), refuses tool names its registry does not hold, and builds the proposal from '
         "the parent's own selection with only the thought pattern and the tools replaced: the version and "
         "the evidence axis are the parent's, so the alternative works on the same axis. The operation "
         'reference is an identity of the operation key, the name and the arguments. The digest of the '
         "parent's selection stays in this outcome, in the parent's record; what reaches the child is the "
         'selection and the revision origin. The commission form holds a revision_origin field only when the '
         'commissioning Episode was itself given one (head_assignment_schema reads its own revision origin); '
         'otherwise the form takes the selection alone. The child reads the revision origin as an optional '
         'field of its assignment and shows it to its decision beside the rest of its context.\n'
         '\n'
         'What the checks do not do. Each check of this file parses and refuses (detached copy, exact '
         'fields, its own tag, digests of 64 hex characters, a whole selection inside); none recomputes a '
         'digest, and none can say that the digests or the invocation are those of a real earlier selection. '
         "validate_revision_origin's docstring says so: authenticating the relationship requires the record "
         'of whoever prepared it. So a child that reads a revision origin knows what it was told, not that '
         "the parent's record bears it out.\n"
         '\n'
         'Two more records of this file keep a selection beside digests of what it came from, and no Episode '
         'in this library makes or reads them, so what they are for is what their fields and docstrings say. '
         'A revision (validate_revision: initial_selection_sha256, previous_selection_sha256, selection) '
         'parses a saved revision without selecting any active process: the first selection and the one just '
         'before, so a chain of revisions can be followed back. A filled process (validate_filled_process: '
         'selection, assignment_sha256, invocation_sha256 and mechanics_binding, a non-empty dictionary '
         'whose inside is not checked) keeps the selection a run was filled with beside the digests of the '
         'assignment and the invocation it was filled for.\n'
         '\n'
         'The variation, between the two kinds of evidence. In the sequence-homology kind the records are '
         'checked by the functions of construction_records, and the invocation reference has a fixed form: '
         'scientific_invocation_ref makes it from the run id and the structural path of the Episode (a '
         'non-empty sequence of grain and key pairs), as the kind name and 24 hex characters of the digest '
         'of those two values, so the same run and path always give the same reference whatever the '
         "Episode's placement, and validate_invocation_ref accepts only that form. That head reads a "
         'revision origin but prepares none. In the experimental-activity kind the records are made in the '
         "Episode's own task.py under that kind's version tags and checked by the closed forms of its "
         "read_from_parent; parent_invocation_ref is plain text, the preparing Episode's id, and nothing "
         'checks its form. The fixed form is for what its docstring says: to identify the original logical '
         'invocation independent of where it is placed; a designer whose reader must tell invocations apart '
         'across runs and placements makes the reference that way.\n'
         '\n'
         'Fixed forms: 24 hex characters in an invocation or operation reference and 64 in a digest are the '
         'widths of identifiers; no decision of an Episode turns on them.',
 'with': ('validate_revision_origin',
          'scientific_invocation_ref',
          'validate_invocation_ref',
          'validate_revision',
          'validate_filled_process'),
 'shows': 'from function_library.records.construction_records import (CHILD_SELECTION_VERSION, '
          'OPTION_REF_VERSION, REVISION_ORIGIN_VERSION,\n'
          '    REVISION_VERSION, SELECTION_VERSION, scientific_digest, scientific_invocation_ref, '
          'validate_child_selection,\n'
          '    validate_revision, validate_revision_origin)\n'
          '\n'
          'ref = lambda slot, option: {"version": OPTION_REF_VERSION, "library_id": "a" * 64, "slot": slot, '
          '"option_id": option, "entry_sha256": "b" * 64}\n'
          'tool = {"name": "state.query", "resources": "local", "description": "d", "instructions": "i"}\n'
          'held = {"version": SELECTION_VERSION, "evidence_axis": ref("evidence_axis", "A101"), '
          '"thought_pattern": ref("thought_pattern", "P1"), "child_tool_info": [tool]}\n'
          'proposal = {**held, "thought_pattern": ref("thought_pattern", "P2")}\n'
          'record = validate_child_selection({"version": CHILD_SELECTION_VERSION, "parent_selection_sha256": '
          'scientific_digest(held), "selection": proposal})\n'
          'assert record["parent_selection_sha256"] == scientific_digest(held) != '
          'scientific_digest(proposal)\n'
          '\n'
          'parent = scientific_invocation_ref("run-1", [("episode", "root"), ("child", "a")])\n'
          'assert parent == scientific_invocation_ref("run-1", [["episode", "root"], ["child", "a"]]) != '
          'scientific_invocation_ref("run-2", [("episode", "root"), ("child", "a")])\n'
          'origin = {"version": REVISION_ORIGIN_VERSION, "parent_invocation_ref": parent, '
          '"preparation_operation_ref": "operation_" + "0" * 24}\n'
          'assert validate_revision_origin(origin) == origin\n'
          'try:\n'
          '    validate_revision_origin({**origin, "parent_invocation_ref": "the-parent"})\n'
          'except ValueError as error:\n'
          '    assert str(error) == "scientific_invocation_reference_invalid"\n'
          'else:\n'
          '    raise AssertionError\n'
          '\n'
          'revision = {"version": REVISION_VERSION, "initial_selection_sha256": scientific_digest(held), '
          '"previous_selection_sha256": scientific_digest(held), "selection": proposal}\n'
          'assert validate_revision(revision)["selection"]["thought_pattern"]["option_id"] == "P2"',
 'runs': 'python',
 'seen_in': (('records/construction_records.py',
              'validate_child_selection, validate_revision_origin, scientific_invocation_ref, '
              'validate_invocation_ref, validate_revision and validate_filled_process: the records that keep '
              'a selection beside what it came from, each with its own tag'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'process_revise: resolves the thought pattern, refuses tools not offered, replaces only the '
              "thought pattern and tools, returns the child selection with the digest of the parent's "
              "selection and the revision origin with the Episode's id; the goal texts tell the Episode to "
              "keep its own selection and copy both results into a new child's assignment; the decision "
              'context shows the revision_origin it was given'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/msg_to_child.py',
              "the commission form: the parent's model fills the selection and, where the form offers it, "
              'the revision origin, and is told to copy both from a process_revise result; '
              "head_assignment_schema adds the revision_origin field only when this Episode's own summary "
              'holds a revision origin'),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/read_from_parent.py',
              'REVISION_ORIGIN_FORM: the optional revision origin, its tag declared and '
              'parent_invocation_ref a text field'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              'the head checks an optional revision origin with validate_revision_origin'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "the revision origin is put into the decision's context"),
             ('records/option_records.py',
              'scientific_digest, with which the experimental-activity head digests the selection its '
              'proposal departs from')),
 'leads_to': (('records/lessons/construction_records/validate_selection/what_a_parent_chooses_for_a_child_is_one_closed_record_pinned_to_a_frozen_library.py',
               'the selection a proposal holds: its two references pinned to the frozen library by digest, '
               'and how they are checked twice'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/a_claim_tester_that_sends_rounds.py',
               'the Episode in which preparing an alternative is one of the steps that earn nothing, beside '
               'the literature round and the narrower copy of itself it chooses among each go'))}
