LESSON = {'topic': 'A receiver chooses what it is shown of a recorded result in one closed selector (which family of '
          'rows, which rows, which measures), every family and measure comes from one table, and a selector '
          'naming anything the program or operation behind the result could not have produced is refused '
          'before any work',
 'use_when': 'a later step needs only some rows and some numbers of a large recorded result, a page at a '
             'time or by named rows, the outside programs behind the results give rows of different kinds, '
             'and the request must be a form code can check before anything is read rather than free text',
 'files': ('task.py', 'messages/msg_to_child.py'),
 'says': 'The receiver says exactly what its next decision turns on, and code checks it first: what is not '
         'asked for is not passed on, and what cannot be asked for is refused by name rather than answered '
         'with an empty list. A request that is allowed and then cannot be filled is a different case, '
         'answered later by a typed entry (see the lesson on copying the numbers).\n'
         '\n'
         'How the selectors of the row views work. A selector is closed: every field required, nothing else '
         'allowed. It carries a fixed version name, the one acquisition it supports (the complete bound '
         'bundle), a family, the rows and the measures. The rows are either a window (an offset from 0 and a '
         "limit from 1) over the family's rows in their native, stored order, or a list of distinct record "
         'keys, never both. The measures are a non-empty list of distinct names, each one the chosen family '
         'defines, so a measure of one family is refused when asked of another. The check first takes a '
         'plain finite JSON copy (a NaN, a tuple or a key that is not text is refused there), then requires '
         'offset and limit to be of the exact type int, because JSON Schema considers 1.0 an integer and '
         'these are ordinals, and it returns the copy it checked, so the caller works from exactly what was '
         "validated. There is no ranking and no threshold in it: native order is the grader's retained row "
         'order, and the receiver names rows by position or by key; choosing rows by what they measure is '
         "the receiver's next step, or another form. The window is read over the complete collection, so a "
         "row's offset is the same whichever request reaches it, and the complete rows are kept whatever the "
         'page asked for. The row form of each family is built from the same table of measures, so a '
         'reported row carrying a measure of another family is refused too.\n'
         '\n'
         'The adjustment HMMER makes, and when to make it. Its programs give three kinds of row: '
         'protein_domain (phmmer, hmmscan, hmmsearch, jackhmmer), nucleotide_locus (nhmmer, nhmmscan) and '
         "alignment_sequence (hmmalign). family_for_program is the one place where a program's name becomes "
         'its kind of row; any other program raises native_hmmer_result_program_unsupported. The selector '
         "offers one form for each family with that family's own measures (native_evalue may be asked of "
         'loci, not of domains, whose E-values are native_conditional_evalue and native_independent_evalue). '
         'The program is not in the selector: it comes from the bundle the request is for, and a family that '
         "is not the program's is refused (native_hmmer_result_selector_family_mismatch), so a receiver "
         'cannot ask for the loci of a protein search. The same family names key the table of measures, the '
         'table of source names, the collections the grading process reads (COLLECTIONS) and the row forms; '
         'the family also decides, where the grading process binds a row to its operand, which input is the '
         "row's subject and which interval of it. Make this adjustment when one request must serve results "
         'whose rows are not alike: put the family in the request, give each family its own measures, and '
         'let one check refuse a measure that means nothing for the family chosen. The row forms share their '
         'identity, binding and status fields and differ only in the measure names, and '
         "NATIVE_HMMER_ROW_SCHEMA is their union for places that do not yet know a row's family. A strand is "
         "'plus', 'minus' or null (null: not applicable or unreadable; the native symbols stay in the "
         "retained sheets), and 'unbound' is a real status: the numbers of a row for which no subject of the "
         'store was bound, carried without an invented subject or observation. A row whose native row was '
         "invalid, or whose supplied association failed its check, is 'invalid' instead, because an absent "
         "association differs from one that failed validation; a row is 'published' once its subject binding "
         "has been checked and its records are stored. Every status still carries the row's measurements and "
         'its unavailable list. The pairwise rows use the same three statuses.\n'
         '\n'
         'The other selectors of the family.\n'
         '- Pairwise BLAST: two families, pairwise_hsp (one row for each HSP) and pairwise_union (one row '
         'for each search, summarising the correspondences of its HSPs); the program need only be one of the '
         'five BLAST programs, since both families apply to all. In the row form a union carries null hit '
         'and HSP ordinals and no observation, because it summarises HSPs that have rows of their own and is '
         'not another observation.\n'
         '- The two database views (six additional programs; five standard ones): several projections in one '
         'request, each family at most once, each with measures and yes-or-no cells of its family, at least '
         'one of the two. Only the families the program can hold are offered (iteration families for '
         'psiblast and deltablast, VDB families for the two VDB programs; the matrix families of the '
         'standard view only for tblastn). The metadata inputs and retained sources the answer rests on are '
         'each named by a reference, a sha256 and a size, so the selector says which exact saved bytes it '
         'relies on; the standard view also requires each metadata input to be a registered pair of consumer '
         "and schema. Every refusal after the program check is one code, with the cause in the exception's "
         'chain. The additional-database view has a second selector version for the four VDB function '
         "families, which requires a function model (checked by the function calculators' own validator) and "
         'a calculation input: captured_inputs, or saved_function_sheet, which names the earlier result by '
         'its receipt and the sha256 of its manifest, sheets and collection with the original calculation '
         'identity, and may then bring no metadata input and no retained source: what is read again is what '
         'was admitted then. saved_function_descriptor turns such an input into the descriptor of a saved '
         'input.\n'
         '- Every number defined once. Both database views keep a definitions table: for each family, each '
         'number with its inputs, formula, unit, population, denominator, origin, coordinates, uncertainty '
         "and what a missing value means. The selector's allowed names, the row's required cells and each "
         "cell's allowed unit are made from it, so a number cannot be asked for, stored or given a unit "
         'unless it is defined there. The population says what a number is not (alternative HSPs of one hit '
         'are not independent references; a count of returned function groups is not database prevalence; a '
         'matrix cell is not an annotation probability; effective observations are not biological '
         'replicates; a query coverage is never a reference coverage); a fraction names its denominator; a '
         'coverage keeps its numerator, denominator and completeness, and a partial union keeps the observed '
         'numerator but gives no complete fraction; the function weights are conditional on the model, not '
         'calibrated probabilities, and a positive weight too small for linear form is stored as null with a '
         'finite base-2 logarithm while a true zero stays zero; coordinates are zero-based half-open, and '
         'model and matrix axes are positions, never residues. Build such a table where numbers are many, '
         'close in name and different in what they count; where a few numbers have obvious meanings, a list '
         'of names and units is enough. native_blast_database_metric_definitions(include_vdb_function=False) '
         'leaves the function families out.\n'
         '- The utility and masking views: what may be asked is derived from the operation (program and '
         'mode) the result belongs to: files by a slot of direction, role and ordinal that the operation '
         'reads or writes (always stdout and stderr; for masking a counting run offers the reference '
         'sequences and the statistics, any other run the sequences and the mask, and a WindowMasker masking '
         'run also the statistics it read; the preparation programs have a table of roles for each program '
         'and mode, and a mode missing from it raises rather than taking a default), saved kinds that this '
         'operation keeps, statistics only of a WindowMasker run, no per-record numbers of a counting run, '
         "sequence ordinals only from the original request. The selector's shape decides its kind (a utility "
         'selector carrying vdb_context is of the VDB kind, and blast_utility_projection_fields says which '
         "groups of facts each kind is answered with); a masking selector's mode is native_result with no "
         'saved sheet reference, or saved_recalculation with one.\n'
         '- BV-BRC: the selection is fixed before the fetch, against the request and the registry of the '
         "source's fields (four families; a count or facet request may only be selected as query_metadata; "
         'numeric and metadata fields must be registered for the collection; a measurement is selected as a '
         'measurement and keeps its unit, never as metadata). It is kept with the result, its digest is '
         'bound to it, and the facts are later made from exactly it: the selection is the contract of what '
         'the receiver will be told.\n'
         '- Protein structure: one projection names a family, a kind of member (the comparison, the '
         'transform, chosen sites or all, correspondence rows by id, unmapped positions of one side, one '
         'coordinate set, chosen atoms, QA or metadata rows, inventory rows, the extracted sequence), the '
         'fields, an optional window and whether values come back inline or as a table file. One registry of '
         'family, member kind and typed fields generates, by loops at load, every closed form: the '
         'selection, the row, the rows record and the result; loading raises if a generated form would '
         'replace a shared record form. Its validator counts only an exact int as an integer and only a '
         'finite number as a number, refuses any text holding NUL, and turns anything unreadable into '
         "'invalid_schema'.\n"
         '\n'
         'Fixed numbers: the minimum offset of 0, limit of 1 and one measure, the 512-character bound on a '
         "token, the 64-character digests and the masking selector's slot and operand ordinal fixed at 0 "
         '(only the first file of a role can be named) keep a request well formed; the window and the lists '
         "are the receiver's own. The program lists and family tables are what these programs produce. No "
         'decision of an Episode turns on any of them.',
 'shows': 'from function_library.readers.hmmer_native_result_views import (\n'
          '    family_for_program, validate_native_hmmer_result_selector)\n'
          'from function_library.records.sequence_homology_evidence_domain import ContractError\n'
          '\n'
          "assert family_for_program('jackhmmer') == 'protein_domain'\n"
          "assert family_for_program('nhmmscan') == 'nucleotide_locus'\n"
          "selector = {'version': 'native_hmmer_result_selector', 'acquisition': 'complete_bound_bundle',\n"
          "            'projection': {'family': 'protein_domain', 'rows': {'offset': 0, 'limit': 2},\n"
          "                           'metrics': ['native_domain_score_bits', 'native_accuracy']}}\n"
          "assert validate_native_hmmer_result_selector(selector, program='hmmsearch') == selector\n"
          'def refused(value, program):\n'
          '    try:\n'
          '        validate_native_hmmer_result_selector(value, program=program)\n'
          '    except ContractError as error:\n'
          '        return str(error)\n'
          "assert refused(selector, 'nhmmer') == 'native_hmmer_result_selector_family_mismatch'\n"
          "locus_measure = {**selector, 'projection': {**selector['projection'], 'metrics': "
          "['native_evalue']}}\n"
          "assert refused(locus_measure, 'hmmsearch') == 'native_hmmer_result_selector_invalid'\n"
          "float_offset = {**selector, 'projection': {**selector['projection'], 'rows': {'offset': 0.0, "
          "'limit': 2}}}\n"
          "assert refused(float_offset, 'hmmsearch') == 'native_hmmer_result_selector_integer_required'",
 'runs': 'python',
 'seen_in': (('readers/hmmer_native_result_views.py',
              'family_for_program, NATIVE_HMMER_METRICS and the selector with one form for each family; '
              'row_schema and the union NATIVE_HMMER_ROW_SCHEMA'),
             ('readers/blast_pairwise_result_views.py',
              'validate_native_blast_result_selector with two families and five programs; row_schema, where '
              'a union row must carry null ordinals and no observation'),
             ('readers/*_evidence_native_blast_database_result_views.py',
              'validate_native_blast_database_result_selector (several projections, families eligible by '
              'program, the function version and its calculation input), saved_function_descriptor (absent '
              'from the gene-context copy), native_blast_database_metric_definitions and '
              'native_blast_database_row_schema'),
             ('readers/*_evidence_native_blast_standard_database_result_views.py',
              'validate_standard_blast_database_selector with registered metadata pairs; the definitions '
              'table; the row form that pins the units of query, reference and alignment to the program'),
             ('readers/*_evidence_blast_utility_result_views.py',
              'validate_blast_utility_result_selector and blast_utility_projection_fields: what may be asked '
              "of which operation, and the VDB kind told by the selector's shape"),
             ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
              'validate_masking_result_selector: slots and saved kinds derived from the program and mode'),
             ('readers/evolutionary_history_evidence_sequence_masking_result_views.py',
              'the same selector check'),
             ('readers/gene_context_evidence_sequence_masking_result_views.py', 'holds no selector check'),
             ('readers/bvbrc_data_views.py',
              'validate_data_result_selector: a selection fixed before the fetch against the request and the '
              'field registry'),
             ('readers/protein_structure_result_views.py',
              'PROTEIN_STRUCTURE_FIELD_REGISTRY and validate_protein_structure_projection_selection; the '
              'strict validator and the forms generated from the registry'),
             ('readers/fluorescence_return_views.py',
              'chooses by kinds of fact only; its selector is in the fluorescence contracts'),
             ('readers/*_evidence_bvbrc_minhash_views.py',
              'chooses by families of fact only (requested_sources)'),
             ('jobs/native_hmmer_result_*.py',
              "the grading process validates the selector again against the bundle's program and picks rows "
              "by window or key from the family's collection (COLLECTIONS)"),
             ('records/native_hmmer_*_values.py',
              "_operands: family_for_program decides which input is a row's subject and which interval of "
              'it'),
             ('jobs/native_blast_result_*.py',
              'the same for the pairwise families; all rows are written whole before the page is cut'),
             ('records/native_hmmer_result_publication.py',
              'the selector validated again at publication; rows read back must carry exactly the requested '
              'measures'),
             ('records/native_blast_result_publication.py',
              'the selector validated again on preparation and publication')),
 'leads_to': [('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'What is done with the rows and measures a selector names: the stored numbers copied, each '
               'missing one given a closed reason, and each request that could not be filled made a typed '
               'entry.'),
              ('readers/lessons/fluorescence_return_views/fluorescence_fact_sources/a_kind_of_recorded_fact_is_registered_once_beside_the_code_that_makes_it_and_a_parent_binds_a_field_to_it_with_exactly_that_schema.py',
               "How the chosen rows reach a parent's form: each kind of fact registered once beside the code "
               'that makes it and bound to a field with exactly its schema.'),
              ('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'The path a selected result takes from a captured run or fetched pages to kept records: only '
               'the rows the selector names are published, and another selection of the same run is another '
               'request graded in its own folder.'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'How a parent works out what to ask for, starting from the decision it makes next.')]}
