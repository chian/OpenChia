LESSON = {'topic': 'Where a returned report is admitted: the form must be closed with every string saying what kind '
          'of thing it is, the report is checked for exact shape and then for meaning, and a refusal names a '
          "code and the place, rewritten into the sender's own path when the check that refused was written "
          'elsewhere',
 'use_when': 'checking a report that another Episode, a model or a job registry hands back against the '
             'closed form that was asked for; deciding whether a form may carry free text; making a '
             'reference count only if it names something that exists where it is received; deciding what a '
             'refusal tells the sender so that it can repair the report; reusing one check from forms of '
             'different shapes',
 'files': ('messages/msg_to_child.py', 'messages/final_to_parent.py', 'messages/read_from_parent.py'),
 'with': ('ReportBoundaryError', 'validate_closed_schema'),
 'says': 'The point: what crosses a boundary is admitted in two steps and refused with three things the '
         'sender can act on. First the form itself must be closed (validate_closed_schema); then the report '
         'is checked against it, exact shape first and then meaning (validate_form, which returns the report '
         'as plain data). A refusal is a ReportBoundaryError, a ValueError whose diagnostic is the category '
         'report_format, a code and the field; only the first failure is raised. The module says it never '
         'assesses science: it admits that the report has the asked shape and that what it names exists.\n'
         '\n'
         '1. The form is closed. validate_closed_schema accepts only a valid JSON schema whose top is an '
         'object and whose every node uses the small keyword set (type, properties, required, '
         'additionalProperties, items, the count and bound keywords, uniqueItems, enum, const, format, '
         'description, x-reference-namespace, x-source), has one explicit type (null may stand beside it, so '
         'a value may be present and say none), closes every object (additionalProperties false, every '
         'property required) and gives every array its items. Every string says what kind of thing it is: it '
         'is one of a listed set of codes (an enum or const whose members match CODE) or it carries a format '
         'from a fixed set (reference, identifier, accession, unit, mathematical_expression, dna_sequence, '
         'protein_sequence, alignment_symbol, alignment_strand). Refusals: unrestricted_string, open_object, '
         'open_array, invalid_schema (also for an enum holding an object or a list), and nonfinite_number '
         'for a non-finite number in the form. So every field of what comes back is there with a known kind '
         'of value and nothing unlisted crosses; a field that needs free prose cannot be made in this '
         'grammar, and what is wanted back has to be named as fields. It returns a plain copy of the form. A '
         'top-level field may instead name a registered source of recorded facts (x-source) and is then '
         "taken whole as that source's own schema, which is a lesson of its own.\n"
         '\n'
         '2. The report: shape, then meaning. In order: the form is compiled; the report is made plain; '
         'selected UniProt values are checked against the selection the form carries; every number must be '
         'finite (nonfinite_number); each recorded field that carries its own document is checked by its '
         "source's validator and its own schema, and left empty in the copy of the form used next, because "
         'its local definitions belong to its own document; the rest is checked as JSON schema and the first '
         'error is raised with the failed keyword as code (type, enum, required, additionalProperties, '
         'minimum ...); last, every string is read for its meaning. A reference-kind string must be accepted '
         "by the resolver for the field's x-reference-namespace (or any namespace when none is named), and "
         'with no resolver every reference is refused (unknown_reference); a unit must be in the fixed list '
         '(unknown_unit); an expression must parse as arithmetic of numbers and names with + - * / ** and '
         'sqrt, sin, cos, exp, log, abs, and is never evaluated (invalid_expression); a DNA sequence is the '
         'four letters and the ambiguity letters in either case, a protein sequence the amino-acid letters '
         'with B, X, Z, J, U, O and *, in capitals only (invalid_sequence); an alignment symbol is one '
         'printable character, a strand +, - or unknown. The meaning walk follows every branch of anyOf and '
         "oneOf that applies, allOf, and the branch an if selects, so that, as the code's comment says, a "
         'nullable or tagged branch cannot carry a reference past its resolver; an array declared unique by '
         "some keys (x-unique-by, which only a recorded field's own document can carry) refuses a repeated "
         'identity (duplicate_identity). The shape check is the default Draft 2020-12 checker: it refuses '
         'True for an integer but admits 2.0; the UniProt checker below is stricter.\n'
         '\n'
         '3. The refusal. It carries no schema and no payload in its diagnostic (the message of a shape '
         "refusal is the schema library's sentence, which may quote the value). The field is written two "
         "ways: a shape refusal names a plain dotted path with list positions as numbers ('rows.0.id'), a "
         "meaning or non-finite refusal names report.<path> with brackets ('report.rows[0].id'); most "
         'refusals of the form itself name no field and say the path in the message. In the library '
         'validate_form is called by the homology job registries, whose receive admits a handoff and a '
         "status sample with a resolver over the registry's own tables and lets a refusal rise; the BV-BRC "
         'reader raises the same error with codes of its own (bvbrc_invalid_form, unknown_fact, '
         'bvbrc_recorded_facts_mismatch).\n'
         '\n'
         '4. The variation: how a refusal of a check written elsewhere reaches the sender. Three ways are '
         'used.\n'
         '(a) Code kept, path rewritten: the UniProt contract. UniProtReturnValidationError is a ValueError '
         'whose message is its code and which keeps the code and an exact local path apart '
         "('selection.pages[0].page_fields[1]', with a name after a dot and an index in brackets; where a "
         "schema check fails the path is built from the failing position and the schema's error kept as the "
         'cause). The check does not know where its field sits, so the boundary rewrites the path: when the '
         "form is compiled 'selection' becomes report.<field>.x-uniprot-selection and 'properties.' becomes "
         "'report.'; when a report is admitted a value path loses 'value' and gains the field's name; the "
         'code goes up unchanged. The codes name the kind of conflict (for a selection: invalid, '
         'interval_invalid, duplicate, mode_conflict, pointer_conflict; for the field: '
         'original_schema_conflict; for a value: selected_owner_conflict when a pointer, ordinal, index or '
         'witness says the thing belongs elsewhere, selected_value_conflict when values that must agree do '
         'not), so two conflicts of the same cell are told apart. Want this where a check is written once '
         'and reached from forms of different shapes.\n'
         '(b) The inner message becomes the code: in the evolutionary history copy, the conservation and '
         'phylogeny validators raise a ValueError whose message is a code (protein_conservation_<code>), and '
         "the boundary raises it as the code with the form's field.\n"
         '(c) Collapsed to invalid_form: a recorded BLAST utility or masking fact (all three copies), and a '
         'fluorescence or protein structure fact (evolutionary history copy), refused by its own validator, '
         "goes up as invalid_form with the field's name (a protein structure row as name[index]); the inner "
         'error, though each of these validators raises one whose message is a code, is kept only as the '
         'cause. The sender then learns which field and not which fault. Keep the inner code, as in (a) or '
         '(b), where the sender must tell kinds of fault apart to repair the report.\n'
         '\n'
         'The three copies of the module (gene context, sequence homology, evolutionary history) hold the '
         'same grammar, error, order of checks and resolver; each defines its own ReportBoundaryError class, '
         'so an except clause catches only the class of the copy that raised (the BV-BRC reader raises the '
         "gene context copy's). The gene context copy does not read structure identifiers, residue numbers "
         'or insertion codes; the sequence homology copy reads them in the meaning check, but its list of '
         "formats does not let a form's own string use them; the evolutionary history copy allows them in a "
         "form's own strings. What else differs between the copies is which recorded facts each can bind.\n"
         '\n'
         'Fixed numbers. The compiled verdicts of 128 forms are cached, only for exact finite JSON content '
         'and only for forms that passed, so a failing form is compiled afresh and its error is its own; an '
         'evicted form is only compiled again. A field name or code is at most 128 characters (CODE), a '
         'limit on a name and not on which fields a parent asks for. The units (dimensionless, fraction, '
         'percent, count, nt, aa, bits, seconds, bytes), formats, alphabets and functions are the closed '
         'vocabulary of the check, and a form that needs another has it added there. None takes a decision '
         'from an Episode.',
 'shows': 'from function_library.forms.sequence_homology_evidence_communication import (\n'
          '    ReportBoundaryError, reference_resolver, validate_closed_schema, validate_form)\n'
          "for bad in ({'type': 'object', 'additionalProperties': False, 'required': ['note'], 'properties': "
          "{'note': {'type': 'string'}}},\n"
          "            {'type': 'object', 'properties': {'n': {'type': 'integer'}}}):\n"
          '    try:\n'
          '        validate_closed_schema(bad)\n'
          '    except ReportBoundaryError as error:\n'
          "        print(error.diagnostic['code'], '-', error)\n"
          "form = {'type': 'object', 'additionalProperties': False, 'required': ['job', 'call', 'count', "
          "'unit', 'query'], 'properties': {\n"
          "    'job': {'type': 'string', 'format': 'reference', 'x-reference-namespace': 'homology_job'},\n"
          "    'call': {'type': 'string', 'enum': ['hit', 'no_hit']}, 'count': {'type': ['integer', 'null'], "
          "'minimum': 0},\n"
          "    'unit': {'type': 'string', 'format': 'unit'}, 'query': {'type': 'string', 'format': "
          "'dna_sequence'}}}\n"
          "ok = {'job': 'j1', 'call': 'hit', 'count': 2, 'unit': 'nt', 'query': 'ACGTN'}\n"
          "resolver = reference_resolver({'homology_job': {'j1'}})\n"
          'print(validate_form(ok, form, resolver))\n'
          "for change in ({'job': 'j9'}, {'call': 'maybe'}, {'count': True}, {'unit': 'furlongs'}, {'query': "
          "'ACGU!'}, {'extra': 1}):\n"
          '    try:\n'
          '        validate_form({**ok, **change}, form, resolver)\n'
          '    except ReportBoundaryError as error:\n'
          '        print(error.diagnostic)\n'
          "selection = {'version': 'uniprot_return_selection', 'pages': [{'publication': {'mode': "
          "'assigned_page'},\n"
          "    'page_fields': [{'kind': 'page_integer', 'field': 'total_results'}] * 2, 'records': [], "
          "'grant_source': False}]}\n"
          "asks = {'type': 'object', 'additionalProperties': False, 'required': ['facts'], 'properties': {\n"
          "    'facts': {'type': 'object', 'x-source': 'uniprot_selected_returns', 'x-uniprot-selection': "
          'selection}}}\n'
          'try:\n'
          '    validate_closed_schema(asks)\n'
          'except ReportBoundaryError as error:\n'
          "    print(error.diagnostic, '<-', error.__cause__.code, error.__cause__.field)\n",
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_communication.py',
              'ReportBoundaryError, validate_closed_schema (the grammar and its cache), validate_form and '
              'its meaning walk; the UniProt rewrite in both; BLAST utility and masking refusals collapsed '
              'to invalid_form'),
             ('forms/gene_context_evidence_communication.py',
              "the same boundary, with the code's comments on why a recorded document is checked on its own "
              'and why every applicable branch is walked; no structure formats'),
             ('forms/evolutionary_history_evidence_communication.py',
              "the same boundary; structure formats allowed in a form's own strings; conservation and "
              'phylogeny refusals keep their inner code, fluorescence and protein structure ones collapse to '
              'invalid_form'),
             ('forms/uniprot_return_contracts.py',
              'UniProtReturnValidationError: a declared code and an exact local path, raised by '
              'requested_uniprot_selection and validate_uniprot_selected_values; its strict checker takes an '
              'integer only as int and matches a pattern only whole'),
             ('forms/protein_conservation_result_contracts.py',
              'validate_conservation_return raises ValueError with a code as its message, which the '
              'evolutionary history boundary passes up as the code'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              'the BLAST utility validator raises its own coded error, which the boundary keeps only as the '
              'cause of invalid_form'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'receive admits a handoff and a status sample with validate_form and a resolver over the '
              "registry's tables; a refusal rises out of receive"),
             ('jobs/evolutionary_history_evidence_homology_jobs.py',
              'the same receive, on the evolutionary history copy'),
             ('readers/bvbrc_data_views.py',
              'compiles the form with validate_closed_schema of the gene context copy and raises '
              'ReportBoundaryError with bvbrc_invalid_form, unknown_fact and bvbrc_recorded_facts_mismatch')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'the path this boundary is the last step of: the recorded fields the grammar takes whole, how '
               'a form is split into what a model fills and what code fills, and the resolver the meaning '
               'check is given'),
              ('forms/lessons/gene_context_evidence_communication/validate_form/the_same_boundary_for_another_kind_of_evidence.py',
               'which recorded facts each copy of this boundary can bind, and which copy to take'),
              ('forms/lessons/uniprot_return_contracts/validate_uniprot_selected_values/every_thing_asked_for_comes_back_where_it_lies_or_is_accounted_for_at_every_level.py',
               'the checks that raise the UniProt value codes'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               "the closed form across the library's other contracts and what each adjusts"),
              ('jobs/lessons/sequence_homology_evidence_homology_jobs/HomologyJobs/a_registry_of_slow_searches_that_episodes_share_by_reference.py',
               "where this boundary admits a job's handoff"),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               "the other side of the boundary: a model's text read into data only when it means one value, "
               'otherwise refused with its kind of fault, which the model is shown as a row to repair'))}
