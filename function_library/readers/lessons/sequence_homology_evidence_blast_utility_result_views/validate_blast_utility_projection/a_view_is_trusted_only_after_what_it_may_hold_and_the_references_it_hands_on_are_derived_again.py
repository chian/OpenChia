LESSON = {'topic': 'A view is trusted only after a check derives again, from the request and the kept records, what '
          'it may hold and which references it may hand on; no number is recomputed for it, and a reference '
          'is accepted only if it is made of what it names',
 'use_when': 'a view built by one piece of code is to be trusted by another (a parent, a stored form, a '
             'later reader), or facts a child recorded come back through a report, and a row that was not '
             'asked for, a reference that was never granted, a silent omission or a record that disagrees '
             'with itself must be refused',
 'files': ('task.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'The kept records own the values; the check of a view asks only whether the view says what the '
         'request and those records require, and refuses with a named code at the first thing that does not '
         'hold. It never asks whether a number is right, and it never replaces a saved value or rebuilds a '
         'grade: it finds a view or a record that disagrees with what it came from. Being handed the records '
         "is not taken as proof of where they came from (custody is the host's to establish; no flag in the "
         'JSON can show it), so what code checks is how the supplied parts relate to one another.\n'
         '\n'
         'The two-sided check (utility views). validate_blast_utility_projection lists the requests again '
         "from the selector and requires each to end as a fact or as a 'missing' entry, never both and never "
         'neither: a missing entry must be one of the requests and appear once, and for each request the '
         "check finds from the facts whether it was fulfilled and requires that to differ from 'listed as "
         "missing'. Silence is not allowed to look like a delivery. The one exception is checks: a saved "
         'result may hold none, so asking for checks is fulfilled by an empty list. The files of the run are '
         'first checked among themselves: no two share a slot or an id, and one artifact reference or one '
         "native path never stands for two byte identities. It also re-derives everything else: each group's "
         "shape against its registered schema and each row's source reference; the status against the native "
         "outcome; the artifacts equal, row for row, to the occurrences the selector's slots select; the "
         'saved files among those selected, in order, once each; each sequence row one the selector chose, '
         "with only the fields chosen, the operation's database key and range, and from an output that holds "
         'extracted sequences; checks and failures pointing only at occurrences that exist; and the state '
         'equal to the state computed again from the facts. The VDB kind has its own branch with the same '
         "rule over its own kinds of request, and recomputes the reasons beside empty fields from the rows' "
         'own values.\n'
         '\n'
         'The one-sided check (masking views), and when to choose which. validate_masking_projection checks '
         'selected identities and fields only: the eight parts and their registered shapes, files equal to '
         'what the slots select, saved files of the kinds asked, each quantity of a requested kind, once for '
         'its record, of a record the selector covers and of an input file of the run, in the unit the run '
         'fixes (intervals for interval counts, amino acids for a protein run, nucleotides otherwise, from '
         "the operation's molecule), checks only if asked, statistics holding exactly the fields and codes "
         'asked. It does not recompute the state and does not require every request to end as a fact or a '
         'failure; there, silence is prevented where the view is built, by turning each unfilled selection '
         "into a typed failure. Where a receiver must tell 'asked and absent' from 'never asked' in every "
         'case, build the two-sided check.\n'
         '\n'
         'The other members.\n'
         "- Rows checked whole before any is cut (both database views): every row must fit its family's "
         'closed form, carry the given calculation identity, hold each defined name of its family exactly '
         'once, and have whole-number ordinals of the exact type int and sorted hit ordinals without '
         'repeats; a repeated record key is refused. The additional-database view also requires a selected '
         "interval to start before it ends; the standard view also requires the row's units of query, "
         "reference and alignment to be the ones its program fixes, each cell's unit to be the one its "
         "measure defines, and a census row's count unit to agree between identity and context. So what is "
         'projected comes only from rows that were whole, and a cut-down view cannot hide a damaged row. '
         'With no rows the program is unknown: the additional-database view tries the selector against each '
         'of its six programs, the standard view against tblastn, for which every family is eligible; the '
         'preparation that knows the program makes the stricter check.\n'
         '- An envelope that must agree with its rows (protein structure): the counts asked, matched, '
         'returned and left out must agree with the selection, the window and the rows; a row filed under a '
         'member not asked for is refused; every number carries its population (numerator, denominator, '
         "members) and the unit its field fixes, and a row's copies of its own identity must equal the "
         'identity it is filed under. A delivery is the kind asked for: values, whose rows are checked in '
         'full, or a table file, which must state its row count, may be used only to read that exact table, '
         'and carries the qualification artifact_descriptor_not_numerical_delivery, so a description of a '
         'file always arrives marked as not being its numbers.\n'
         '- Facts rebuilt from the kept records (BV-BRC data, MinHash): the facts are not read from where '
         'they were stored but built again from the saved sheets and the selection fixed before the fetch, '
         'after every relation between parts made at different times is rechecked (the selection kept equals '
         'the one passed and its digest its binding; the request is the original; the remote call recorded '
         'is prepared again from the request and must be the same; every sheet row equals what its native '
         'row gives; the shared-hash fraction is recomputed by the one definition the calculator uses, while '
         'the recalculated distance and p-value are only checked to be present when their inputs are and to '
         'lie in range). Equality is by exact type, so True, 1 and 1.0 are three values. Use this where the '
         'receiver is a different Episode from the one that fetched. The BV-BRC return check goes one step '
         "further: a field the parent's form binds to a BV-BRC source must equal, whole, the facts "
         'recomputed from the kept records (bvbrc_recorded_facts_mismatch otherwise). Only after that does '
         'materialize_bvbrc_received_values hand over the source values behind the references: every cell a '
         'fact refers to must be among the cells selected, each keeps its presence (present, null or '
         'absent), the shape the source gave it, its atoms (a number keeps its original text) and its '
         'status, and each field asked for and not given is listed with the reason its fact carried; the '
         'delivery is keyed by a digest of the run, the receiving Episode, the form, the field, the source '
         'and the facts. Rendering those values into words for a model is a separate step the module leaves '
         'unbuilt.\n'
         "- Rows rechecked by their kind's own checker (fluorescence): one table sends each kind to the "
         'checker that checks the same shape where it is made, every row is checked alone, and checked '
         'copies are returned.\n'
         '\n'
         'Identities made of what they name. The value checks that admit recorded facts (utility, masking) '
         "recompute every identity: an artifact reference must be 'artifact_' and its sha256; a sequence's "
         "record key the occurrence, '#/records/' and its ordinal; a path's and a path section's reference "
         "the same with '#/path_records/' and '#/path_sections/'; a statistics row's reference its "
         "occurrence and '#/statistics'. A hexadecimal unit code must read as the number beside it and a "
         'written percentile as its number. Flags that depend on one another must agree (an inventory said '
         'complete needs a closed writer; a path section with no header must say it was not reported). A '
         'whole number is exactly an int, never a bool or 1.0 (the masking check tests the type; the utility '
         'facts get it from their schema checker, which is itself type-exact). So a fact cannot point at a '
         'file or record other than the one it describes.\n'
         '\n'
         'The references a view hands on. record_refs is exactly the source reference followed by the '
         'references of the files and saved files actually given, each once, and the checks derive it again: '
         'an artifact is granted only by an explicit selection of its slot, and a path, a role, a provenance '
         "string or a returned quantity never grants the bytes it mentions ('paths confer no byte access'). "
         'projection_identifiers lists the logical references a utility view holds, by four declared '
         'namespaces (record, occurrence, path record, path section), each once in the order met, and only '
         'those present in selected facts. resolve_bvbrc_data_identifier answers whether a quoted reference '
         'was selected by exact membership in the recomputed facts (or, for a source identifier, in a '
         'selected, valid, not supplied cell whose field is an identifier field), never by a prefix, the '
         'provider or a search of everything, and a set of results that does not hold together answers '
         'False. Fluorescence passes a saved sheet as a reference of the artifact namespace.\n'
         '\n'
         "Fixed numbers: none take a decision from an Episode. A path section's ordinal must be below three, "
         'the number of path kinds; the MinHash source identifier (source_ and 24 to 64 hexadecimal '
         'characters), genome identifier (digits, a point, digits), count token and four-cell native row are '
         'the formats of the service; the protein-structure vectors of 3 and 6 cells are their lengths; the '
         'identifier field names of the BV-BRC check are how that source names its identifiers.',
 'shows': 'from function_library.readers.sequence_homology_evidence_sequence_masking_result_views import '
          'validate_masking_projection\n'
          'from function_library.readers.sequence_homology_evidence_blast_utility_result_views import (\n'
          '    projection_identifiers, validate_blast_utility_fact_values)\n'
          '\n'
          "operation = {'version': 'sequence_masking_operation', 'program': 'dustmasker', 'mode': 'mask', "
          "'engine_version': None,\n"
          "             'input_format': 'fasta', 'output_format': 'interval', 'masking_style': 'interval', "
          "'parse_seqids': False,\n"
          "             'requested_parameters': {'window': None, 'level': None, 'linker': None}}\n"
          "selector = {'version': 'native_blast_masking_result_selector', 'mode': 'native_result', "
          "'records': {'mode': 'all'},\n"
          "            'quantities': [], 'statistics_fields': [], 'statistics_unit_codes': [],\n"
          "            'include_checks': False, 'artifacts': [], 'saved_data': [], 'saved_sheet_ref': None}\n"
          "view = {'status': {'source_ref': 'run-1', 'state': 'complete', 'native_state': 'succeeded', "
          "'output_complete': True},\n"
          "        'artifacts': [], 'quantities': [], 'checks': [], 'statistics': [], 'failures': [], "
          "'saved_data': [],\n"
          "        'record_refs': ['run-1']}\n"
          "assert validate_masking_projection(view, source_ref='run-1', operation=operation, "
          'selector=selector, occurrences=[]) == view\n'
          "granted = {**view, 'record_refs': ['run-1', 'artifact_' + 'a' * 64]}\n"
          'try:\n'
          "    validate_masking_projection(granted, source_ref='run-1', operation=operation, "
          'selector=selector, occurrences=[])\n'
          'except Exception as error:\n'
          "    assert str(error) == 'native_blast_masking_projection_artifact_grant_conflict', error\n"
          'else:\n'
          "    raise AssertionError('a reference that was never granted must be refused')\n"
          "status = {'source_ref': 'run-1', 'state': 'partial', 'native_state': 'succeeded', "
          "'writer_closed': True,\n"
          "          'inventory_complete': True, 'result_completeness': None}\n"
          "assert validate_blast_utility_fact_values('execution.blast_utility_status', [status]) == "
          '[status]\n'
          'try:\n'
          "    validate_blast_utility_fact_values('execution.blast_utility_status', [{**status, "
          "'writer_closed': False}])\n"
          'except Exception as error:\n'
          "    assert str(error) == 'native_blast_utility_status_inventory_conflict', error\n"
          'else:\n'
          "    raise AssertionError('an inventory called complete by an unclosed writer must be refused')\n"
          "occurrences = {'sequences': [], 'artifacts': [{'occurrence_id': 'o1'}, {'occurrence_id': 'o1'}]}\n"
          "assert projection_identifiers(occurrences) == ['o1']",
 'runs': 'python',
 'seen_in': (('readers/*_evidence_blast_utility_result_views.py',
              'validate_blast_utility_projection with _requested (the two-sided rule) and '
              '_validate_vdb_projection; validate_blast_utility_fact_values (identities recomputed); '
              'projection_identifiers; _selected_artifacts (grants only by slot)'),
             ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
              'validate_masking_projection (selected identities and units only) and '
              'validate_masking_fact_values'),
             ('readers/evolutionary_history_evidence_sequence_masking_result_views.py', 'the same checks'),
             ('readers/gene_context_evidence_sequence_masking_result_views.py',
              "validate_masking_fact_values only, which this kind's form calls on admission"),
             ('readers/*_evidence_native_blast_database_result_views.py',
              '_validate_row and the start of project_native_blast_database_rows: every row checked whole '
              'first'),
             ('readers/*_evidence_native_blast_standard_database_result_views.py',
              '_validate_row: the same, with units checked against the program'),
             ('readers/protein_structure_result_views.py',
              'validate_protein_structure_projection_rows and _result: the envelope, the populations and '
              'units, the two kinds of delivery'),
             ('readers/bvbrc_data_views.py',
              'project_bvbrc_data_facts (relations rechecked), validate_bvbrc_data_return (equality with the '
              'recomputed facts), materialize_bvbrc_received_values and resolve_bvbrc_data_identifier'),
             ('readers/*_evidence_bvbrc_minhash_views.py',
              'project_minhash_facts: the saved grading rechecked against the request, the native rows and '
              "the calculator's own definition before anything is copied"),
             ('readers/fluorescence_return_views.py',
              'validate_fluorescence_fact_values: one table from kind to checker'),
             ('readers/blast_pairwise_result_views.py',
              'a view module with no check of its own; the pairwise publication validates each row against '
              'row_schema after its publication was tried, with the subject filled in or a failure status '
              'set, and first builds the selected rows again from the complete rows and refuses them unless '
              'they are the same'),
             ('readers/hmmer_native_result_views.py',
              'a view module with no check of its own; the HMMER publication validates each row against '
              'row_schema as soon as it is built, before its subject, observation and references are filled '
              'in, and refuses a row of another family, a repeated key or measures other than those asked')),
 'leads_to': (('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'The views this check receives: how each copies the numbers asked from stored rows, keeps a '
               'closed reason beside each missing one, and turns an unfilled request into a typed entry.'),
              ('readers/lessons/fluorescence_return_views/fluorescence_fact_sources/a_kind_of_recorded_fact_is_registered_once_beside_the_code_that_makes_it_and_a_parent_binds_a_field_to_it_with_exactly_that_schema.py',
               'Where these value checks are called: a parent binds a field of its form to a registered kind '
               "of fact with exactly its schema, and each row that comes back is checked by that kind's own "
               'check when the report is admitted.'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'The strongest form of the same stance, for a whole returned publication: built again by the '
               'same code in a mode that writes nothing and compared whole.'),
              ('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'How the saved sheets, the fixed selection and the request that the BV-BRC facts are rebuilt '
               'from were kept in the first place: custody by digest, one whole grading, and a repeat that '
               'changes nothing.'))}
