LESSON = {'topic': 'A record is a closed form over closed vocabularies, and whatever does not fit it is refused whole '
          'with one error that names the place and the rule, never repaired',
 'use_when': 'designing the form of what is stored and later read by code (an observation, a hypothesis, an '
             'assessment, a source, a term), the form a model fills or the arguments of a tool it calls, or '
             'the task a parent passes down, where a wrong or invented field must be refused and not '
             'ignored, no field may carry a paragraph of prose, and the refusal must tell the one who wrote '
             'it where and why',
 'files': ('task.py', 'messages/read_from_parent.py', 'messages/internal_summary.py'),
 'says': 'Two functions make the whole of it. obj(properties, required=None) makes the schema of one object '
         'that names every field it takes, refuses any other (additionalProperties is false) and requires '
         'every named field unless a shorter list of required names is passed, so a field is optional only '
         'because the form says so. validate_schema(value, schema) tries a value against such a form (JSON '
         'schema draft 2020-12, with format checks) and then refuses anything that cannot be written as '
         'strict JSON (NaN, Infinity, a set, a mapping that is not a dict). Every failure is one error, '
         "ContractError('representation_error'), a ValueError: a failure of the schema carries detail with "
         'field_path (where it failed; for a missing required field, the object that lacks it) and '
         'schema_keyword (which rule: type, required, additionalProperties, enum, anyOf, maxLength, '
         'pattern); a failure of the strict-JSON test carries an empty detail. Nothing is trimmed, filled in '
         'or guessed: what does not fit is refused as it stands.\n'
         'What the records of the vocabulary hold. Every form of the module is made with obj: the stored '
         'kinds (RECORD_SCHEMAS: source, term, reference, context, feature, product, observation, '
         "hypothesis, assessment, annotation, interpretation_account and the host's own kinds), the commit a "
         'model fills (REASONING_SCHEMA) and the typed value (ATOM). A reference to another record is always '
         'a REF: a persistent identifier (lower-case kind, an underscore, 24 to 64 hex digits, the shape '
         'identity makes) or, inside a reasoning commit only, an @alias. A kind, a relation, a predicate, a '
         'metric name or a state is one word of a closed list (ENUM_VALUES, PREDICATES, RELATION_ROLES, '
         'METRIC_NAMES, OBSERVATION_KINDS, the feature kinds taken from the one list feature calling holds), '
         "so a new measurement is a new name in a list; the code's comments say the measurement names are "
         'named measurements of a tool, not new credit axes or a shared confidence scale. A number is never '
         'bare: it is {type number, value, unit_ref}, the unit a term record or null, with optional parts '
         'that add no claim when left out: bound (less_than, less_or_equal, greater_than, greater_or_equal, '
         "the source's own threshold kept as a threshold and never turned into zero or an exact value), "
         'qualifier approximate, and uncertainty as a plus-or-minus magnitude whose statistic stays '
         'unspecified (the form says not to infer a standard deviation, a standard error or an interval). '
         'The text a model writes is a label or a name, each bounded: LABEL 1 to 512 characters on one line, '
         'IDENTIFIER up to 200 from a fixed set of characters, REF up to 256; a quotation (ANCHOR.quote) is '
         "read by the host and must equal the stored bytes of its interval. Where a source's own name is "
         'longer than a label can hold, the reference record marks its label as a bounded preview '
         '(label_is_preview, label_full_characters, label_full_utf8_bytes) and keeps the exact native name '
         'in member_ref. The public-database projections (reaction_record, chemical_record) hold the '
         "source's own text, written by the host and not by the model. PUBLICATION_ID_PATTERNS is the one "
         "pattern each for pmcid, pmid and doi; each kind's acquisition tries the identifiers it reads from "
         "an article's metadata against them, leaves out one that does not match and reports it as an issue "
         '(invalid_publication_identifier).\n'
         'Why closed. What would have been one paragraph about a measurement, a subject or a condition is '
         'split into fields with controlled answers, because a controlled answer can be checked by code and '
         "a paragraph cannot (the module's own comment on findings: no unrestricted prose crosses this "
         'boundary). A form a model fills is closed in the same way, which closes its fields, not every '
         "value: the objective a parent's model writes into a commission is a non-empty string with no other "
         'bound. The meaning of the reference fields (context_refs, condition_refs, assumption_refs) is also '
         "written in words into each field's description; the comment gives the reason: the descriptions "
         'stay visible when the provider removes regular expressions it does not support. The form the '
         'action transport (and strict output) sends to a model does leave pattern, format and uniqueItems '
         'out, and the arguments that come back are still checked against the original form '
         '(run_registry_tool does it with validate_schema).\n'
         "Who learns of a refusal, and how. That is the caller's choice, and the library makes two. Where "
         "the Episode's own model chose the call (a registry tool, a lookup, a revision, a provider "
         'operation), the refusal is not raised through the Episode: invalid() returns it as an outcome with '
         "status invalid, feedback category arguments_or_reference, the error's code and its detail, so the "
         "model sees which field broke which rule and can choose again. Where a parent's commissioned task "
         'arrives (messages/read_from_parent.py of the sequence-homology head and of the literature '
         'Episodes), the task is validated against its closed form made with obj and a task that does not '
         'fit raises before the Episode starts.\n'
         'One field can be tried alone. Each field of a record has its own definition in '
         "RECORD_SCHEMAS[kind]['properties'], so a caller tries one value against one field where an outside "
         'source is wider than the record that is to hold part of it. The source stays whole and what the '
         "record could not take is left out or reported by code: the release named in a provider's response "
         "header is kept as the source's version only if it fits that field, and is null otherwise (the "
         'comment: the complete original value remains in the request artifact); in the projection of '
         'protein records, a label that does not fit is replaced by a fallback the caller passes and '
         'reported as uniprot_projection_label_unrepresentable, a term record that does not fit the term '
         'form is not written, and an accession that does not fit leaves that record unpublished '
         "(record_unpublishable), each report carrying the record's ordinal and the pointer into the source; "
         'the comment gives the reason: the native text stays complete and valid in the publication, and the '
         "record's field has a narrower contract.\n"
         'Fixed numbers. The length limits (512, 200, 256, 16000 for a quotation) are sizes of stored '
         "fields; a value over one is refused, never cut, and the anchor's description tells a model to "
         'select a smaller read window instead. The 24 to 64 hex digits of a REF are the shape of a '
         "reference. The compiled validators are cached by the schema's canonical text, 64 of them: a cache "
         'size. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.records.sequence_homology_evidence_domain import obj, validate_schema, '
          'ContractError, ATOM\n'
          "form = obj({'value': {'type': 'number'}, 'unit_ref': {'type': ['string', 'null']}, 'note': "
          "{'type': 'string'}}, required=['value', 'unit_ref'])\n"
          "validate_schema({'value': 3.0, 'unit_ref': None}, form)\n"
          'refusals = []\n'
          "for bad in ({'unit_ref': None}, {'value': 'three', 'unit_ref': None}, {'value': 3.0, 'unit_ref': "
          "None, 'colour': 'red'}, {'value': float('nan'), 'unit_ref': None}):\n"
          '    try:\n'
          '        validate_schema(bad, form)\n'
          '    except ContractError as error:\n'
          '        refusals.append((str(error), error.detail))\n'
          'print(refusals)\n'
          "validate_schema({'type': 'number', 'value': 5.0, 'unit_ref': None, 'bound': 'less_than'}, ATOM)\n"
          'try:\n'
          '    validate_schema(5.0, ATOM)\n'
          'except ContractError as error:\n'
          "    print('a bare number is refused:', error.detail)",
 'runs': 'python',
 'with': ('validate_schema',),
 'seen_in': (('records/sequence_homology_evidence_domain.py',
              'obj, validate_schema and _validator; the closed lists, REF, LABEL, IDENTIFIER, ATOM, ANCHOR, '
              'RECORD_SCHEMAS and _describe_reference_fields with the comment on descriptions that stay '
              'visible'),
             ('records/evolutionary_history_evidence_domain.py',
              'the same forms and the same two functions, line for line'),
             ('records/gene_context_evidence_domain.py', 'the same forms and the same two functions'),
             ('records/structural_homology_evidence_domain.py', 'the same forms and the same two functions'),
             ('records/experimental_activity_evidence_domain.py',
              'the same forms and the same two functions; the copy the experimental-activity Episodes and '
              'literature code bind'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'invalid and run_registry_tool (also run_lookup and process_revise): a refused call of the '
              'model becomes an invalid outcome with arguments_or_reference feedback and the detail, and the '
              'Episode chooses again'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              'run_operation: the same refusal returned as an outcome for a provider operation'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/read_from_parent.py',
              '_EVIDENCE_TASK, a closed form made with obj; the evidence task the context carries is '
              'validated against it, and one that does not fit raises before the Episode starts'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/read_from_parent.py',
              'task_schema: the commissioned task and its yield settings as closed forms, validated on '
              'arrival; the read_from_parent.py of the strategy, web-search and page Episodes below it '
              'validate their tasks the same way'),
             ('tools/sequence_homology_evidence_tools.py',
              "the source's version tried alone against its field and null when it does not fit; "
              'projected_label, projected_term and the accession check of the protein projection, each '
              'reported by code; in the publication of search hits, an accession that does not fit the field '
              "is replaced by a reference made from the hit's place in the source (identity of "
              'source_local_hit)'),
             ('tools/experimental_activity_evidence_tools.py',
              "the source's version tried alone against its field, as in the sequence-homology tools"),
             ('forms/sequence_homology_evidence_evidence_axis_contracts.py',
              "METRIC_NAMES and OBSERVATION_KINDS as the enums of a measurement's name and an observation's "
              'kind; the experimental-activity evidence-axis contracts do the same with their own copy'),
             ('acquisition/*_evidence_acquisition.py',
              "PUBLICATION_ID_PATTERNS tried against each identifier read from an article's metadata, each "
              'kind with its own copy'),
             ('jobs/native_timing_information.py',
              'NATIVE_EXECUTION_OPERATIONS as the closed list of operations a timing measurement may name'),
             ('model_exchange/experimental_activity_evidence_action_transport.py',
              'the schema placed before the model leaves out pattern, format and uniqueItems, and says the '
              'host validates the complete original schema'),
             ('model_exchange/strict_output.py',
              'the strict form sent to a model drops the same keywords; the answer is checked against the '
              'original form'),
             ('readers/sequence_homology_evidence_native_blast_standard_database_result_views.py',
              'a selector, a row and a calculation reference each validated against its own form before it '
              'is read')),
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/aliased/a_model_commits_typed_rows_that_name_each_other_by_local_alias_and_each_row_is_kept_or_refused_on_its_own.py',
               'the commit a model fills, made of these records, where each row is refused or kept on its '
               'own'),
              ('records/lessons/sequence_homology_evidence_domain/obj/a_finding_keeps_what_the_source_asserted_apart_from_how_it_bears_on_the_question_and_states_its_limit_and_its_withdrawal_as_words_of_closed_lists.py',
               'the closed form of a finding inside an assessment, where the claim, its limit and its '
               'withdrawal are words of closed lists'),
              ('tools/lessons/experimental_activity_evidence_tools/A105ToolRegistry/what_an_outcome_status_and_its_feedback_say.py',
               'what the Episode is shown of a refused call beside the other outcomes of a tool, so it can '
               'choose again'),
              ('model_exchange/lessons/strict_output/strict_output_schema/the_strict_form_of_an_answer_schema.py',
               'how a closed form is sent to a model that takes strict output, and why the answer is checked '
               'against the original form'))}
