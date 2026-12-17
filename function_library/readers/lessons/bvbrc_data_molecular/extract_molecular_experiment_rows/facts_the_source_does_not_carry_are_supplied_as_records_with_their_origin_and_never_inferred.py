LESSON = {'topic': 'Facts the outside source does not carry (which samples are replicates, the unit of a measurement, '
          'the normalization, the contrast) come in as separate supplied records, each with its origin; one '
          'not supplied stays unknown and is never inferred',
 'use_when': 'attaching to numbers read from an outside source the facts that decide how they may be read '
             '(replicate design, units, normalization, correction of p-values, the contrast measured), where '
             'the source does not state them and someone else supplies them, possibly in several records '
             'that may agree, complement each other or contradict',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. A measurement read from the source is a bare value, and the join keeps it so: the '
         'measurement rows must carry no unit, no denominator and no uncertainty (a page that claims one is '
         'refused), and the extractor does not infer a replicate design or normalize anything (its docstring '
         'says so). The facts that give the number its meaning come in as a separate list of supplied '
         "records, and each fact on a row says where it came from: the record's source reference and a JSON "
         'pointer to the place in that source. A fact nobody supplied stays missing with a reason, and a '
         "unit nobody supplied stays 'unknown'.\n"
         '\n'
         'A supplied record is tied to one measurement id, or, with result_id null, to a whole sample set by '
         'its bioset_id. Every record holds all seven facts (sample_ids, biological_replicate_ids, '
         'technical_replicate_ids, measurement_units, normalization_method, pvalue_correction_method, '
         'contrast); a supplier who does not know one writes null, and for measurement_units, a list of '
         "{field, unit}, an empty list. So 'not known' is written down by the supplier, not left out.\n"
         '\n'
         'For each measurement row and each of the seven, the sheet gets a metadata entry with source_level '
         "'supplied', the locations of every supplied cell it rests on, and a status: 'supplied' when a "
         "value is there; 'missing' with reason missing_input_page when no record is tied to this "
         'measurement or its sample set, unknown_units when no unit was given for any measured field, '
         "native_null when records exist and the field is null in all; 'conflict' when the records disagree. "
         "A unit supplied for a measured field, from a record of the measurement's own sample set, turns the "
         "'unknown' basis of that measurement into 'supplied' and names the supplied cells; the unit itself "
         'stays in the supplied record, and the extractor writes no unit of its own.\n'
         '\n'
         'What counts as a conflict is narrow. Units are pairs (field, unit): records that give units for '
         'different fields complement each other, and only different units for the same field contradict '
         '(the comment in the code says this). A record tied to the measurement but naming a different '
         "sample set than the measurement's own makes every supplied fact of that row a conflict. Any "
         "conflict makes the row's relationship_status 'conflict' and adds an issue, and a contradictory "
         'unit also puts bvbrc_join_conflict on the measurement. Nothing is settled by choosing one record.\n'
         '\n'
         'The supplied records themselves are refused when malformed, as the pages are: the path must be '
         "empty or start with '/', a '~' in it must be escaped as '~0' or '~1', the source reference must "
         'not be empty, and two records at the same source and path must not assert different content. That '
         'last check walks containers as well as leaves, so that, as its comment says, a repeated source and '
         'path cannot assert a different array length or a different state of null against empty. It checks '
         "only that the supplier is consistent with itself: the module's docstring says the extractor cannot "
         'establish receipt, custody or the truth of an asserted digest, which the host qualifies '
         'separately.\n'
         '\n'
         'Use this design where the facts that make a number readable are not in the source and are provided '
         'as records of their own; the row then says, fact by fact, which were supplied, from where, and '
         'which are still unknown, and a later step can ask for exactly those. No number here takes a '
         "decision from an Episode; the seven facts and the seven measurement fields are the form's "
         'vocabulary.',
 'shows': 'from function_library.readers.bvbrc_data_molecular import extract_molecular_experiment_rows\n'
          '\n'
          "record = {'result_id': 'r1', 'bioset_id': 'b1',\n"
          "          'provenance': {'source_ref': 'supplier-table', 'record_path': '/rows/0'},\n"
          "          'sample_ids': None, 'biological_replicate_ids': ['s1', 's2'], "
          "'technical_replicate_ids': None,\n"
          "          'measurement_units': [{'field': 'log2_fc', 'unit': 'log2 ratio'}],\n"
          "          'normalization_method': None, 'pvalue_correction_method': None, 'contrast': None}\n"
          'sheet = extract_molecular_experiment_rows([], bioset_pages=[], experiment_pages=[], '
          'feature_pages=[],\n'
          "                                         result_ids=['r1'], supplied_metadata=[record])\n"
          "assert sheet['supplied_metadata'] == [record]\n"
          "other = {**record, 'biological_replicate_ids': ['s1']}\n"
          'try:\n'
          '    extract_molecular_experiment_rows([], bioset_pages=[], experiment_pages=[], '
          'feature_pages=[],\n'
          "                                      result_ids=['r1'], supplied_metadata=[record, other])\n"
          "    raise AssertionError('two records at one source and path that differ are refused')\n"
          'except ValueError as error:\n'
          "    assert 'conflicting_source_path' in str(error)\n",
 'runs': 'python',
 'seen_in': (('readers/bvbrc_data_molecular.py',
              '_supplied refuses malformed or self-contradicting records; _supplied_rows gives each row its '
              'seven supplied entries and the unit cells; the loop in extract_molecular_experiment_rows sets '
              "a measurement's unit basis to 'supplied' and marks a contradictory unit"),
             ('forms/bvbrc_data_schema.py',
              'SuppliedMetadata is the closed shape of a supplied record (every fact required, null for '
              'unknown, measurement_units a list of {field, unit}); MolecularMetadata and NumericCell carry '
              'what comes out'),
             ('readers/gene_context_evidence_bvbrc_data_fields.py',
              'SUPPLIED_METADATA_FIELDS and MOLECULAR_MEASUREMENT_FIELDS fix which facts can be supplied and '
              'which measurements can receive a unit'),
             ('records/bvbrc_data_publication.py',
              "the supplied records come in with the publication's inputs; a selected supplied fact in "
              'conflict is reported as a failure without a native field, its place staying in the molecular '
              'sheet')),
 'leads_to': (('readers/lessons/bvbrc_data_feature_sequences/extract_feature_sequence_join/joining_fetched_collections_by_a_key_without_fetching_and_naming_what_to_fetch.py',
               'The join these supplied facts are attached to, and how a join through identifiers differs '
               'from a join through a hash of the record.'),
              ('forms/lessons/bvbrc_data_schema/schema/a_fetched_value_carries_its_absence_its_exactness_and_its_unit_beside_it.py',
               "How a number keeps beside it its unit, whether that unit comes from the field's definition, "
               'was supplied or is unknown, and its origin.'))}
