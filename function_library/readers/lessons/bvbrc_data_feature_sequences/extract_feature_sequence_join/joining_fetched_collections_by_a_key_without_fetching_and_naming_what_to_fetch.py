LESSON = {'topic': 'Joining collections that were already fetched, without fetching: every occurrence gets its own '
          'link, each link says in a closed word what happened and points at the source cells, a gap comes '
          'with what to fetch to settle it, and a page that contradicts itself is refused; with the two ways '
          'the join was adjusted, for a key that is a hash of its record and for records that name their '
          'parents by identifier',
 'use_when': 'linking records of one fetched collection to records of others through a key the first record '
             'carries (an item to its detail through a hash, a measurement to its experiment, sample set and '
             'gene through identifiers), when the key may be missing, may match nothing, may match several '
             'records that disagree, or the collection may not have been fetched at all, and a later step '
             'decides what to acquire next from what the join says',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. A join of collections already fetched works only on the kept pages it is handed and '
         'gives back one sheet, checked against its closed form before it is returned. Every selected '
         'occurrence gets its own link; each link has a status from a closed list and a reason, points at '
         'the exact rows and cells it was made from, and every gap adds a requirement: the collection, the '
         'field, the value to look for and the reason, which is what a later step would fetch to settle it. '
         "The join fetches nothing, opens no file, runs nothing: both modules' docstrings say so, and the "
         "feature join's says the requirements are 'never automatic queries'. A page that is not what it "
         'claims to be raises ValueError; a fault of the source itself (an invalid cell, a missing record, '
         'records that disagree) is never raised and stays in the sheet as a status and an issue.\n'
         '\n'
         'Two joins are built this way. extract_feature_sequence_join links feature rows to sequence rows '
         "through the MD5 hash the feature row names, for amino-acid or nucleotide sequences or both ('both' "
         'makes an edge of each kind for the same row). extract_molecular_experiment_rows links measurement '
         'rows to their experiment, sample set and gene through the identifiers the measurement row carries. '
         'Use the shape where the next step acts differently on a missing key, an unmatched key, a '
         'collection never handed in and a disagreement, and chooses for itself what to acquire. Where the '
         'key is certain, unique and always present, a plain lookup is enough.\n'
         '\n'
         'What both do alike.\n'
         '- Before any join each page is checked as a DataSheet and then against the relations a closed form '
         "cannot state: the collection and mode, that every selected field is one of the collection's, that "
         "the row counts add up, that each row's key and path follow from its position and the hash of the "
         'response, that each row holds exactly the selected cells in order with keys and paths built from '
         "the row's, that atoms agree with their kind and a number's original text equals the value stored, "
         "that a valid cell has the shape and type its field calls for, that the identity is the row's key "
         'cell, and that the numeric cells are the numeric fields and point at the same cells. The first one '
         'broken raises (bvbrc_feature_sequence_input_invalid:... or '
         'bvbrc_molecular_incompatible_input:...). Each check is an equality; no tolerance is involved.\n'
         '- Only a row with an identity is a candidate. Every occurrence keeps its own link: a feature id in '
         'two retained rows gives two edges, two features that share one hash give two edges pointing at the '
         'same sequence rows, and a measurement id that appears twice gives two rows. Nothing is merged '
         'because it happens to be equal.\n'
         '- Between rows of the same record, disagreement is only between two present cells that differ. A '
         'field one projection left unselected, absent or null contradicts nothing (both modules say so in a '
         'comment). One exception, in the feature join: among the sequence rows found for one hash, a text '
         'or a type that one row has and another lacks counts as a difference, and the edge is a conflict '
         'with reason ambiguous_join.\n'
         '- No first record speaks for the rest. All candidate rows are listed on the link; when they '
         'disagree the link is a conflict and none is chosen.\n'
         '- A link holds locations (the hash of the native bytes, the collection, the row key, and for a '
         'cell its key and field), not copies of the strings: the values stay in the supplied pages.\n'
         '- Requirements have one form (AcquisitionRequirement) in both, so whatever reads them reads both.\n'
         '\n'
         "Adjustment 1: how the key is checked against the record it names. The feature join's key is a hash "
         'of the record, so it is checked: the MD5 of each candidate text, over its exact ASCII bytes with '
         'case and whitespace counting, is compared with the hash; a hash that is not 32 hexadecimal '
         'characters makes the edge a conflict with reason native_value_invalid. The edge carries '
         'raw_md5_match, sequence_length (the character count of the supplied text), feature_length (the '
         "row's aa_length or na_length, kept only as a non-negative integer) and length_match, and each is "
         'decided over all candidates by one rule (_consensus): null if there is no candidate or any '
         'candidate gives no answer, the common answer if all give the same, null otherwise. With one '
         "candidate the rule gives that candidate's answer, so it costs nothing where only one record can "
         'answer. So a true raw_md5_match means every candidate hashes to the value; a text that is not '
         'ASCII is not hashed, which leaves the flag null and makes the edge a conflict. length_match is set '
         'only when there is one unambiguous sequence length and a reported feature length; no length is '
         'estimated from a genomic span or a translation. A feature that reports no length leaves '
         'length_match null and can still be joined, with a requirement for the feature added. A true hash '
         'match is a condition of joined and repeated_identical, so a join never succeeds on a hash that was '
         "not checked. The module docstring's reason: unavailable or disagreeing lengths cannot be "
         "represented by a chosen first row. The molecular join's keys are plain identifiers, which cannot "
         'be recomputed from the record; it corroborates them through what the records say of each other '
         "instead: a sample set whose own experiment identifier differs from the measurement row's is a "
         'conflict on the sample-set link, a sample set or a measurement row with no experiment identifier '
         'turns a matched sample-set link into missing_key, and a gene whose patric_id or protein_id differs '
         "from the measurement row's is a conflict on the gene link. An entity_id is kept on the row and "
         'never used as a gene identifier: its comment says it has no declared namespace. Check by '
         'recomputing where the key is a digest of the content; check by back-references where parents name '
         'each other.\n'
         '\n'
         'Adjustment 2: the same bytes handed over twice. The feature join groups pages by the hash of their '
         'native bytes (_pages). A repeated page with another row count raises (conflicting_repeated_page); '
         'otherwise it is merged into the first: the union of the selected fields, for each row (same key, '
         'index, path and identity) the union of its cells and numeric cells in the merged order, a field '
         "present in both with different content raising (conflicting_repeated_cell), the row's status "
         'invalid if either was invalid and partial if either was not valid, issues joined without repeats. '
         "Its docstring: identical delivery and a compatible re-reading with other fields 'count once'. The "
         'sheet reports one page count for each hash and collection, and calculate_feature_sequence_counts '
         'refuses two counts for one. Distinct rows that hold identical sequences are not merged: they keep '
         'separate locations, and a page whose bytes differ is a new page even if it answers the same '
         'request. The molecular join does not group: a page handed in twice gives each of its measurement '
         'rows twice and lists each parent row twice (still matched), and the step that reads its sheet back '
         'in readers/bvbrc_data_views.py expects one row for each occurrence in each page handed in. Take '
         "the feature join's grouping where the same response may be delivered again, or read again with "
         'other fields, and must count once.\n'
         '\n'
         'Adjustment 3: what counts as a disagreement. The feature join compares every present cell of the '
         'same feature, valid or not, together with the original text of each number, and leaves out the '
         "other kind's length and hash cells (an AA edge is not spoiled by the NA cells: 'AA and NA remain "
         "independent modes'); the same id carrying different values sets every edge of that feature and "
         'kind to conflict with reason conflicting_metadata. The molecular join compares only present cells '
         'that are valid, by shape and atoms with the original number text left out, and never coerces a '
         'scalar to an array. So the same number written 1.5 in one row and 1.50 in another is a conflict in '
         'the feature join and not in the molecular one.\n'
         '\n'
         'Adjustment 4: the reason for a gap, and what a conflict asks for. Where several candidates are '
         'unavailable for different reasons, the feature join gives the common reason or else '
         "'ambiguous_join' and keeps every reason in its own requirement, with no first-row precedence (its "
         'comment). It also asks for a fetch on a conflict: an ambiguous candidate, a type mismatch or an '
         'unchecked hash adds a requirement for the sequence by its hash, and conflicting feature values or '
         'a length that differs add one for the feature by its id. Its requirements carry the sequence kind '
         'and are kept one per value, without repeats of the same content. The molecular join adds no '
         'requirement for a conflict (the rows found are all listed and neither is chosen); it merges '
         'requirements of the same collection, field and reason, collecting their values; a missing key asks '
         'for the record that should have held it (the sample-set record when the measurement row has its '
         'experiment and the sample set lacks the key, otherwise the measurement row itself); and a metadata '
         "field missing from every candidate takes the first reason met. Take the feature join's way where "
         'the next step chooses what to fetch from the reason or must also be told to re-fetch what '
         'disagrees.\n'
         '\n'
         'Adjustment 5: the words for what is missing. Feature join: missing_feature (no retained row has '
         'the id; reason missing_input_page when no feature page was handed in at all), missing_key (no '
         'usable hash cell; the reason says not selected, absent or null), missing_record (no sequence row '
         'carries the hash; reason missing_input_page or missing_sequence_record), missing_sequence (records '
         'found, none with a text), type_mismatch, conflict, and joined or repeated_identical (the same text '
         'found in more than one row). The order in which these are tried is fixed in _edge and the first '
         'that applies sets the status; conflicting values of the feature, checked last, override it. '
         'Molecular join: each of the three links is missing_key, missing_input (no page of that '
         "collection), missing_record, conflict or matched, tried in that order; a row's relationship_status "
         'is conflict when any link, the duplicate occurrences or the supplied facts conflict, matched when '
         'all three links match, partial otherwise; a selected measurement id that no page holds is listed '
         'in missing_result_ids, not given a row, with a requirement for it (reason missing_input_page when '
         'no result page came in at all, requested_row_absent otherwise).\n'
         '\n'
         'Adjustment 6: what the link carries besides locations. A feature edge carries only locations, the '
         'hash, the two lengths and the two flags; every selected feature cell that is present or null is '
         'listed as a location, so that a later, smaller projection the caller owns can choose among them '
         'without putting their values into a prompt (its comment). A molecular row also carries the '
         'identifiers and the seven measurements (counts, fpkm, tpm, log2_fc, p_value, z_score, '
         'other_value), always all seven: one the page did not select is an unavailable number with value '
         "null, not zero, and unit 'unknown'. Valid numbers are kept even when the parents are missing or in "
         'conflict, as the docstring says. Its metadata is gathered field by field from the measurement row, '
         'the sample sets and the experiments: reported, conflict (values differ or the link of that level '
         'is a conflict) or missing; parent-level counts such as the number of samples are kept and, its '
         'comment says, never reinterpreted as replication.\n'
         '\n'
         'Adjustment 7: the extra rechecks. The molecular join also refuses a page whose qualification says '
         'the service or the request did not match, a numeric cell of the wrong quantity kind, an '
         'unavailable number where a valid native number was there, a missing number whose status and reason '
         'do not follow from the raw cell, a number parsed from text where the field declares no such '
         'grammar, and a measurement that claims a unit, denominator or uncertainty the source does not '
         'give. Its docstring also says what no recheck can do: it cannot establish that the pages were '
         'received, whose custody they were in, or that a digest is true; the caller qualifies that before '
         'the call. The feature join also refuses a selected field that is not stored, and a row marked '
         'valid that has no identity or an invalid cell; it keeps a native empty-string key as a cell '
         'without conferring an identity and trims nothing to make a key match. The molecular join refuses a '
         'page with an empty-string key (native_identity), because its check compares the empty string with '
         "the row's null identity.\n"
         '\n'
         'The path. records/bvbrc_data_publication.py publish_bvbrc_data hands each join the retained pages '
         'of the collections its projection names and keeps the sheet in the grading; for the feature '
         'family, calculate_feature_sequence_counts then counts relations and distinct sequences (relations, '
         'never independent evidence); requested_projection_failures holds either sheet only to the fields '
         'the request selected, so an invalid field nobody asked for does not spoil a narrower result.\n'
         '\n'
         'Fixed numbers: the only one is the form of an MD5 (32 hexadecimal characters), which is the form '
         'of the hash and takes no decision from an Episode. The statuses and reasons are a closed '
         "vocabulary and the order they are tried in is the join's own logic.",
 'shows': 'from function_library.readers.bvbrc_data_feature_sequences import extract_feature_sequence_join\n'
          'from function_library.readers.bvbrc_data_molecular import extract_molecular_experiment_rows\n'
          '\n'
          "sheet = extract_feature_sequence_join([], [], feature_ids=['fig|83332.1.peg.1'], "
          "sequence_kind='both')\n"
          "assert [e['sequence_kind'] for e in sheet['edges']] == ['AA', 'NA']\n"
          "assert all(e['join_status'] == 'missing_feature' and e['reason'] == 'missing_input_page' for e in "
          "sheet['edges'])\n"
          "assert sheet['requirements'][0]['field'] == 'feature_id'\n"
          '\n'
          'sheet = extract_molecular_experiment_rows([], bioset_pages=[], experiment_pages=[], '
          'feature_pages=[],\n'
          "                                         result_ids=['r1'], supplied_metadata=[])\n"
          "assert sheet['rows'] == [] and sheet['missing_result_ids'] == ['r1']\n"
          "assert sheet['requirements'][0]['reason'] == 'missing_input_page'\n",
 'runs': 'python',
 'seen_in': (('readers/bvbrc_data_feature_sequences.py',
              'the join through a hash: _check_page, _check_cell and _check_atom refuse; _pages groups and '
              'merges the same bytes; _consensus decides the flags; _edge sets the status in its fixed order '
              'and adds the requirements; _feature_conflicts compares every present cell with number text '
              "and leaves out the other kind's cells"),
             ('readers/bvbrc_data_molecular.py',
              'the join through identifiers: _pages refuses (with the qualification, numeric and unit '
              "checks) and does not group repeated bytes; _link sets each parent's status; the loop in "
              'extract_molecular_experiment_rows corroborates sample sets and genes by back-references, '
              'keeps every occurrence, fills the seven measurement slots, and adds merged requirements; '
              '_disagree compares valid cells without number text; _metadata takes the first missing reason'),
             ('forms/bvbrc_data_schema.py',
              'FeatureSequenceEdge, FeatureSequenceSheet, MolecularLink, MolecularRow, MolecularSheet and '
              'AcquisitionRequirement: the closed forms the sheets are checked against, with the status and '
              'reason words fixed'),
             ('records/bvbrc_data_publication.py',
              "publish_bvbrc_data calls one join or the other by the projection's family; "
              'requested_projection_failures holds each sheet to the fields the request selected'),
             ('calculations/bvbrc_data_calculators.py',
              'calculate_feature_sequence_counts rechecks the feature sheet against its pages, refuses two '
              'page counts for one hash and collection, and counts as length agreement only joined or '
              'repeated_identical edges whose length_match is true, so a null is never counted as agreement'),
             ('readers/bvbrc_data_views.py',
              'molecular_facts reads the molecular sheet back and expects one row for each occurrence in '
              'each page handed in')),
 'leads_to': (('readers/lessons/bvbrc_data_molecular/extract_molecular_experiment_rows/facts_the_source_does_not_carry_are_supplied_as_records_with_their_origin_and_never_inferred.py',
               'The part of the molecular sheet the source does not carry: replicates, units, normalization '
               'and contrast, attached from supplied records each with its origin.'),
              ('records/lessons/bvbrc_data_publication/publish_bvbrc_data/from_captured_or_fetched_bytes_to_kept_records_custody_one_whole_grading_the_selection_published_and_a_repeat_changes_nothing.py',
               'The whole path these joins are one step of: custody of the fetched pages, the grading kept '
               'beside them, only what the request selected published, and a result that fell short kept as '
               'partial.'),
              ('calculations/lessons/phylogeny_calculation_contracts/composition_population/a_number_is_over_a_named_population_whose_completeness_is_stated_where_each_member_counts_once_and_joined_counts_are_relations.py',
               'What is counted from the feature edges, and why the count of links and the count of distinct '
               'things are two numbers and never independent evidence.'),
              ('forms/lessons/bvbrc_data_schema/schema/a_fetched_value_carries_its_absence_its_exactness_and_its_unit_beside_it.py',
               'The cells and numeric cells both joins are built from, each carrying how it is present, its '
               'status, its unit and why it is absent.'))}
