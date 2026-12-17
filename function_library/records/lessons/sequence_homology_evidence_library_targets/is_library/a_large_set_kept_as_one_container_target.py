LESSON = {'topic': 'A large set of original items kept as one container target, told by its kind, never read as a '
          'sequence, and each item named from two ids that already exist so that no record is kept for each '
          'item',
 'use_when': 'an Episode works on a very large set of original items (reads, records, files of items) that '
             'is one target measured as a whole, whose items each have their own coordinates and are looked '
             'at only a few at a time, and a record or file for each item would be too much to keep',
 'files': ('task.py',),
 'with': ('read_ref',),
 'says': 'Keep the whole set as ONE input record of a container kind, and give each item a name made by '
         "joining the container's id and the member's id. Two functions are the whole of it. is_library(row) "
         "tells the container by its own fields: true only for a record_type 'input' whose target_kind is "
         "'read_library', false for every other row (a read subject, a feature, a single-sequence input); it "
         'reads nothing but the row, so any code handed any record can ask it, and it never raises. '
         "read_ref(library_ref, member_ref) names one read: 'read_subject_' followed by the library's id "
         "without 'input_' and the member's id without 'member_'. Nothing is hashed and nothing is stored: "
         'the name exists for every member by construction, and a read becomes a record only when it is '
         'looked at.\n'
         '\n'
         "Why the container is never a sequence, from the module's docstring: the library is a data target, "
         'never a biological sequence or organism, and its measure of position is the disjoint original '
         'member-local symbols of its members, not joined bases, unique genes, independent molecules or '
         'recovered genome completeness. The record the Store binds says so in its own fields: it freezes '
         "which members belong (member_count, position_mass as the sum of the members' lengths, a sha256 "
         "over each member's id, length and unit), its coordinate system is member-local, and its "
         'sequence_ref is None. So every step that needs a sequence asks is_library first and refuses with '
         "'library_is_not_a_sequence_operand' (the sequence step of both copies' tools; the Store's unit and "
         "length of a subject), where a record_type 'read_subject' is read by its own member's window. The "
         'whole is measured by position_mass where is_library is true and by length elsewhere, and a '
         "library's coverage is empty because it has no physical local interval. VERSION, "
         "'fixed_original_read_position_measure', is the name of that measure: the Store writes it on the "
         "library and on each selection, and the read_selection schema of each copy's domain module holds it "
         'as a constant.\n'
         '\n'
         "Why the name needs no row, from read_ref's comment: existing content identities are 24 hex digits, "
         'and their pair fits the closed persistent-ref syntax without a second row or file for each '
         "original read. The name can be taken apart again: the Store's resolve accepts only 'read_subject_' "
         "plus 48 hex digits, splits them back into the library and the member, checks that the member's "
         "collection belongs to the library, and builds the read's description (its ordinal in the library, "
         'length, unit, molecule, quality encoding). read_ref checks only the two prefixes and raises '
         "ContractError('invalid_original_read_identity') otherwise; whether the member belongs is the "
         "resolver's check, which the Store's read_subject_ref joins to it ('member_not_in_fixed_library'). "
         "Where a read subject's id is checked, it is recomputed with read_ref from its own library_ref and "
         'member_ref, while every other kind of record is checked by hashing its payload with its origin. '
         'Rows are kept for items only where a part is chosen: a selection freezes the chosen members as one '
         'read_selection record (member_count, position_mass, sha256) and keeps one (selection, read name) '
         'pair for each chosen read, while binding the library adds no row for any read (its members stay in '
         'the index they were parsed into); whether a member is in a selection is looked up by its read '
         "name; that selection is the scope a child is commissioned on ({'subject_refs': [library], "
         "'read_selection_refs': [selection]}).\n"
         '\n'
         'Circumstance: use this shape where the original material is too large to hold a record for each '
         'item and the Episode will examine only a few items closely, so the whole is one target with a '
         'fixed membership and the items are met one at a time. Name an item from its place (this container, '
         'this member) where nothing about the item can change its identity; where an identity must follow '
         'content, hash the content instead, as the other records are. Where the target is one sequence with '
         'a length, an input record with a sequence reference and no container kind is the right design, and '
         'is_library is never true for it.\n'
         '\n'
         "The variation is in how much of it an Episode's tools use; the two copies hold the same code and "
         'differ only in which domain module their ContractError comes from. The experimental-activity tools '
         'use only the refusal, in their one sequence step, and never call read_ref: bind it so where an '
         'Episode only has to keep a container out of its sequence operations. The sequence-homology tools '
         'also offer library.members (pages of lazy read subjects in original member order), library.select '
         "(freezes a chosen part and gives back the scope) and library.read (one read's sequence and quality "
         'window): take that way where the Episode must page through, choose from and read the members. '
         "Paging and selecting are member_page and select of the Store's module, which this module does not "
         "define; and the one caller of either copy's read_ref is the identity check of a read subject, "
         "which imports the sequence-homology copy (the Store's module has its own read_ref, which it and "
         'the Store call).\n'
         '\n'
         "Fixed numbers: the 6 and 7 cut off 'input_' and 'member_' (their lengths), and the 24 digits, "
         'which make a name 61 characters long, are the length existing identities already have. They come '
         'from the naming syntax; the page size of member_page (50 unless asked) is a page size. None takes '
         'a decision from an Episode.',
 'shows': 'from function_library.records.sequence_homology_evidence_library_targets import is_library, '
          'read_ref\n'
          'from function_library.records import experimental_activity_evidence_library_targets as other\n'
          "assert is_library({'record_type': 'input', 'target_kind': 'read_library'})\n"
          "assert not is_library({'record_type': 'read_subject'}) and not is_library({'record_type': "
          "'input'})\n"
          "name = read_ref('input_' + 'a' * 24, 'member_' + 'b' * 24)\n"
          "assert name == 'read_subject_' + 'a' * 24 + 'b' * 24 and len(name) == 61\n"
          "assert other.read_ref('input_' + 'a' * 24, 'member_' + 'b' * 24) == name\n",
 'runs': 'python',
 'seen_in': (('records/sequence_homology_evidence_library_targets.py',
              'the two functions and VERSION; this copy is the one the sequence-homology tools and the '
              'identity check of a read subject import'),
             ('records/experimental_activity_evidence_library_targets.py',
              "the same code, its ContractError from its own domain module; its Episode's tools call only "
              'is_library and never read_ref'),
             ('tools/sequence_homology_evidence_tools.py',
              "_sequence reads a read subject by its member's window and refuses a library; library.members, "
              'library.select and library.read are where the container is met one read at a time, and '
              'library.select hands back the scope a child is commissioned on; member_page and select are '
              'called through the name bound to this module, which does not define them'),
             ('tools/experimental_activity_evidence_tools.py',
              'the same refusal in _sequence, the only use its tools make of the module: no paging, '
              'selecting or reading of members'),
             ('tools/alignment_site_native.py',
              "immutable_record: a read subject's id is recomputed with read_ref from its library_ref and "
              'member_ref, where other records are checked by hashing payload and origin'),
             ('gene_annotation_episode/library_targets.py',
              "the Store's side of the same target: bind freezes membership and position_mass with "
              'sequence_ref None; resolve takes a name apart and checks membership; member_page and select '
              'page and freeze members, a selection keeping one (selection, read name) row for each chosen '
              'read; _query builds the same read name in SQL from the native member index, so paging and '
              'selecting make no record for a read; contains and iter_eligible look a member up in a '
              'selection by that name; the same is_library and read_ref'),
             ('gene_annotation_episode/state.py',
              'the Store: read_subject_ref joins read_ref to resolve; coverage of a library is empty; the '
              'unit and length of a library are refused as of a sequence operand'),
             ('gene_annotation_episode/context_masks.py',
              'the measure of the whole is position_mass where is_library is true and length elsewhere'),
             ('records/sequence_homology_evidence_domain.py',
              'the read_selection schema holds binding_version as a constant equal to VERSION, with '
              'member_count, position_mass and the sha256 of the membership')),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/identity/a_reference_is_made_from_the_content_so_the_same_content_is_the_same_reference_and_keeping_it_again_changes_nothing.py',
               "the other design of an identity, the one the Store's other records take: a reference made by "
               'hashing the content with its origin, the kind in front and 24 digits, which are the ids '
               "read_ref joins into a read's name"),
              ('tools/lessons/sequence_homology_evidence_tools/ToolRegistry/scope_and_received_sources_bound_what_a_tool_may_touch.py',
               "how a frozen selection then bounds an Episode's tools: a read asked for outside the "
               'selection it was commissioned on is refused, while outside evidence stays open'),
              ('tools/lessons/sequence_homology_evidence_tools/ToolRegistry/which_tool_does_what_in_the_catalog.py',
               'the tools that work on exactly the chosen reads once a selection is frozen (reads.inspect, '
               'reads.align, and reads.map onto chosen reference sequences), beside library.members, '
               'library.select and library.read'))}
