LESSON = {'topic': 'The shapes of a fetched result, layered from the request to what a receiver is handed, each a '
          'closed named form in one table and each handed out as a self-contained schema',
 'use_when': 'designing the records of a pipeline that asks an outside service a question, keeps the answer '
             'as it came, reads it into rows, calculates from the rows and finally hands chosen values to an '
             'Episode, and wanting each step to take and give one fixed shape that the next step can rely on',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': "Every shape of the pipeline is one entry in one table of closed forms (the file's _DEFINITIONS), "
         'and schema(name) returns one entry as a standalone JSON-schema document: the entry, plus every '
         'definition it refers to directly or through others, and no others, copied so that the caller '
         'cannot change the table. A form that a model fills or that is embedded in another form (the '
         'selector the service offers) is taken with schema; a part that checks takes validate with the same '
         'name. An unknown name raises bvbrc_unknown_schema. The shared vocabularies (the fields of the '
         'collections, the collections, the reasons something is unavailable, the issue codes, the statuses '
         'of a numeric value, the kinds of join) are written out once as enums and referred to by every '
         'shape, and they are written into the file, not read from a document or a registry at run time, so '
         'the set of allowed words is the same wherever the shape is checked.\n'
         '\n'
         "The path through the shapes, each built by the part named in 'seen_in':\n"
         '1. The request a model asks: a DataQuery (collection, mode of page, count or facet, filters as a '
         'closed list of four predicate kinds, fields, sort, offset, limit, a facet request). It is turned '
         'into a PreparedQuery that keeps the original request, the effective request (with the defaults and '
         'the tie-breaker that were added, each named in the field and sort selections), the population the '
         'request describes and the exact native request to send. A request is therefore sent only after it '
         'has been written down as one record.\n'
         '2. The response kept as it came and read: a DataSheet holds the custody of the retained bytes '
         '(their digest, the time, the addresses, the digest of the prepared query), the transport (HTTP '
         'status, whether the body is complete, no automatic redirects), a qualification (which of the '
         'checks that the response belongs to the request and is complete and well formed held, and '
         'complete, partial or failed), the population with its count and how exact the count is, and the '
         'rows, counts or facets. A ParseResult carries a sheet (or null) and a list of failures, always '
         'with the digest of the retained bytes, so a response that could not be read still names what was '
         'kept; the shape does not itself forbid a sheet and failures together.\n'
         '3. Rows joined or read for a purpose: a FeatureSequenceSheet joins features to their sequences by '
         'edges; a MolecularSheet joins measurements to results, experiments, biosets and features, with the '
         'metadata that was supplied beside them.\n'
         '4. Numbers worked out from saved sheets: PageComponents, FacetComponents, '
         'FeatureSequenceComponents, which are counts and fractions of documents and records, each a closed '
         'record.\n'
         '5. What is selected and published: a ResultSelector (which page, which projection of four '
         'families, which input results, which supplied metadata), a PublishedGrading that keeps the sheet '
         'and every component together with the bindings to the sheets it was made from, a QualifiedResult '
         "that adds the host's statement of what it verified, and last a ReceiverMaterialization of the "
         'values a receiving Episode asked for (see the lesson of fact_schemas).\n'
         '\n'
         'How the layers hold: each step takes a closed record and gives a closed record, validated at both '
         "ends, and a later record names the earlier one it came from by digest or by reference (the sheet's "
         'custody holds the digest of the prepared query; the published grading holds the bindings to the '
         'sheets it was made from). The view of a qualified result refuses it unless each link holds '
         '(raw_binding, prepared_binding, metadata_bindings), so a value handed on is traced back to the '
         'bytes that were kept and the request that was sent. The generic layer never inspects meaning; the '
         'reader, join or projection that owns a relationship checks it. The version tags written into the '
         'shapes (for example the name of the frozen field list and of the query compiler) are constants: a '
         'record made under another version is refused rather than read as if it were the same.\n'
         '\n'
         'Fixed numbers. 64 lowercase hexadecimal characters is the pattern of every digest, because a '
         'digest is a SHA-256; the limit of a request is bounded at 25000, a bound on the size of one '
         'request. Neither takes a choice from an Episode.',
 'shows': 'from function_library.forms.bvbrc_data_schema import schema\n'
          "document = schema('Sort')\n"
          "print(document['$ref'], sorted(document['$defs']))\n"
          "document['$defs']['Sort']['required'].clear()\n"
          "print(schema('Sort')['$defs']['Sort']['required'])\n",
 'runs': 'python',
 'seen_in': (('readers/bvbrc_data_readers.py',
              'steps 1 and 2: the prepared query is verified and the retained response is read into a '
              'DataSheet and a ParseResult; the collection rows are read into a CollectionRowsExtraction'),
             ('readers/bvbrc_data_feature_sequences.py',
              'step 3: the FeatureSequenceSheet, one edge for each feature occurrence, with the reasons a '
              'join is missing or in conflict'),
             ('readers/bvbrc_data_molecular.py',
              'step 3: the MolecularSheet and the SuppliedMetadata records it joins'),
             ('calculations/bvbrc_data_calculators.py',
              'step 4: components calculated from a saved sheet, validated as they leave'),
             ('records/bvbrc_data_publication.py',
              'step 5: the inputs and the PublishedGrading that keeps the whole result'),
             ('readers/bvbrc_data_views.py',
              'step 5: the selector, the QualifiedResult and the materialization for the receiver'),
             ('acquisition/api_bvbrc.py',
              'step 1: the PreparedQuery is the thing sent, and the ResultSelector schema is embedded in the '
              "service's selector form")),
 'leads_to': (('forms/lessons/bvbrc_data_schema/schema/a_fetched_value_carries_its_absence_its_exactness_and_its_unit_beside_it.py',
               'how the cells and counts inside these shapes say what is missing and how sure they are'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the check that is run at each step'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'the last step, the facts handed to an Episode'))}
