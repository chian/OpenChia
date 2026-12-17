LESSON = {'topic': 'What one Episode hands another is one closed form the receiver chose: the model fills only the '
          'judgements, code adds the recorded facts unchanged, and the receiver admits the whole report or '
          'refuses it with a code and the place',
 'use_when': 'designing what a child hands its parent, or what any step hands the next, as a fixed form '
             'rather than free text or a transcript; deciding which fields the receiver names, which a model '
             'fills and which code copies from what was recorded; checking a report where it is received so '
             'that every reference in it names something that exists there; deciding what a refusal tells '
             'the sender; building this boundary for a new kind of work from one that exists',
 'files': ('messages/msg_to_child.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py',
           'messages/read_from_parent.py'),
 'says': 'The point: what crosses between Episodes is one closed form that the receiver chose, and this one '
         'module is the whole boundary for it, in four steps. None of them judges whether a claim is right: '
         'the module says it never assesses science. It admits that a report has the asked shape and that '
         'what it names exists here.\n'
         '\n'
         "1. The receiver's form is accepted only in a closed grammar (validate_closed_schema, which returns "
         'a detached plain copy). Every object is closed and lists every field as required, every array says '
         'its items, every string is either one of a listed set of codes or of a declared kind (a reference, '
         'an identifier, an accession, a unit, an expression, a sequence, an alignment symbol or strand). So '
         'nothing unlisted and no free text can cross, and the receiver can use every field without reading '
         "the child's work. A value that may be missing is an explicit null, and the field is still there. "
         'What is wanted back has to be named as fields: a field that needs free prose cannot be made in '
         'this grammar.\n'
         "2. The model is asked only for the judgement fields. A top-level field marked 'x-source': <key> is "
         'a recorded field; interpretation_schema(form) is the form without those fields, since recorded '
         'fields are not requested from a model.\n'
         '3. Code adds the recorded fields. form_with_facts(judgements, form, facts) takes exactly the '
         'judgement fields (any other set is refused, interpretation_fields) and puts under each recorded '
         'field the value held under its key, as plain data and unchanged; a key missing from the facts is '
         "refused (unknown_fact, naming the field). The module's reason: recorded fields bind to facts "
         'instead of asking a second model to compose them, so the receiver gets the facts exactly as they '
         'were recorded, beside what the child concluded about them. form_with_facts checks no value: a '
         'judgement outside its listed codes passes it and is refused only at step 4, so what it returns '
         'must still be admitted by validate_form.\n'
         '4. The receiver admits the whole report (validate_form(report, form, resolver)): exact shape '
         'first, then the meaning of every string. A reference counts only when the resolver given at this '
         "boundary accepts it for its field's namespace, and with no resolver every reference is refused "
         '(unknown_reference). reference_resolver(registry) builds one from what is held at the moment of '
         'the check, so a reference that existed earlier and is gone is refused; a store that is the '
         'authority answers with the same call shape instead.\n'
         '\n'
         'A refusal at any step is a ReportBoundaryError: a ValueError whose diagnostic is the category '
         'report_format, a code and the field, and only the first failure is raised. Nothing is repaired and '
         'no partial report is returned. The code and the place are what the sender is told, so it can '
         'repair the report.\n'
         '\n'
         'How a designer uses it. The parent names in its form (msg_to_child) only the fields its next '
         "decision turns on; where that decision turns on something already recorded (a job's reference, a "
         "count, a saved table), it asks for it as a recorded field rather than asking the child's model to "
         "write it out. The child's model fills the judgement fields; when the child ends, code joins its "
         'last judgements with the facts (final_to_parent); the receiver admits the report with a resolver '
         "over what it holds (read_from_child, or a registry's receive). Where nothing in the report is "
         'recorded, every field is a judgement and code fills nothing. Where a boundary only receives '
         'reports and never fills them, it needs steps 1 and 4 alone.\n'
         '\n'
         'Which recorded fields this copy accepts, decided when the form is accepted. A key under a '
         "registered source's prefix (execution.blast_utility_, execution.masking_, "
         'execution_blast_database_, execution_blast_standard_database_) or the key '
         'bvbrc_minhash_calculation_diagnostics must be a whole top-level field whose schema equals the '
         "source's own, compared as JSON with sorted keys; a key under one of those prefixes that its source "
         "does not register is refused (invalid_schema), and the source's registry is loaded only when a "
         'form holds such a field. uniprot_selected_returns is checked instead against the selection the '
         'field carries. Any other key that is a valid code is an ordinary closed field, read by the grammar '
         'like any other, and must still be a whole top-level field. When a report is admitted, the BLAST '
         "utility and masking fields are first checked by their source's own value validator (a refusal goes "
         "up as invalid_form with the field's name, the inner error kept only as its cause) and against "
         'their own schema alone; the native BLAST database fields are checked inside the main check of the '
         'form, and the identity each of their rows declares (x-unique-by) is checked by the meaning walk '
         '(duplicate_identity).\n'
         '\n'
         'Fixed numbers: none takes a decision from an Episode. The verdicts of 128 accepted forms are '
         'cached by their exact JSON content, and only forms that passed, so a failing form is compiled '
         'afresh and its error is its own; an evicted form is only compiled again. A field name or code is '
         'at most 128 characters (CODE), a limit on a name, not on which fields a receiver asks for. The '
         'units (dimensionless, fraction, percent, count, nt, aa, bits, seconds, bytes), the string kinds, '
         'the sequence alphabets and the functions an expression may use are the closed vocabulary of the '
         'check; a form that needs another has it added there.',
 'shows': 'from function_library.forms.sequence_homology_evidence_communication import (\n'
          '    ReportBoundaryError, form_with_facts, interpretation_schema, reference_resolver, '
          'validate_closed_schema, validate_form)\n'
          "form = {'type': 'object', 'additionalProperties': False, 'required': ['call', 'jobs_seen'], "
          "'properties': {\n"
          "    'call': {'type': 'string', 'enum': ['hit', 'no_hit']},\n"
          "    'jobs_seen': {'type': 'array', 'items': {'type': 'string', 'format': 'reference', "
          "'x-reference-namespace': 'homology_job'},\n"
          "                  'x-source': 'jobs'}}}\n"
          'print(validate_closed_schema(form) == form)\n'
          "print(sorted(interpretation_schema(form)['properties']))\n"
          "report = form_with_facts({'call': 'hit'}, form, {'jobs': ('j1', 'j2')})\n"
          'print(report)\n'
          "print(validate_form(report, form, reference_resolver({'homology_job': {'j1', 'j2'}})) == report)\n"
          'attempts = (\n'
          "    lambda: validate_closed_schema({**form, 'properties': {**form['properties'], 'note': {'type': "
          "'string'}}, 'required': ['call', 'jobs_seen', 'note']}),\n"
          "    lambda: validate_closed_schema({**form, 'properties': {**form['properties'], 'jobs_seen': "
          "{**form['properties']['jobs_seen'], 'x-source': 'execution.masking_unheard_of'}}}),\n"
          "    lambda: form_with_facts({'call': 'hit'}, form, {}),\n"
          "    lambda: validate_form(form_with_facts({'call': 'maybe'}, form, {'jobs': ['j1']}), form, "
          "reference_resolver({'homology_job': {'j1'}})),\n"
          "    lambda: validate_form(report, form, reference_resolver({'homology_job': {'j1'}})),\n"
          ')\n'
          'for attempt in attempts:\n'
          '    try:\n'
          '        attempt()\n'
          '    except ReportBoundaryError as error:\n'
          '        print(error.diagnostic)\n',
 'runs': 'python',
 'with': ('ReportBoundaryError',
          'interpretation_schema',
          'form_with_facts',
          'validate_form',
          'reference_resolver',
          'plain',
          'generation_schema'),
 'seen_in': (('forms/sequence_homology_evidence_communication.py',
              'the whole boundary: validate_closed_schema and its cache (step 1, with the branches that '
              'decide which recorded keys this copy accepts), interpretation_schema (step 2), '
              'form_with_facts (step 3), validate_form and its meaning walk with reference_resolver (step '
              '4), ReportBoundaryError for every refusal, plain on everything taken in; generation_schema is '
              'the whole form with the keywords a model is not shown dropped; the module docstring says it '
              'never assesses science and why recorded fields bind to facts'),
             ('forms/gene_context_evidence_communication.py',
              'the same boundary for another kind of evidence, with steps 1 and 4 only: it receives reports '
              'and fills none'),
             ('forms/evolutionary_history_evidence_communication.py',
              'the same four steps, with many more recorded kinds and row validators of their own'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'step 4 in use: receive admits a handoff and a status sample with validate_form and a resolver '
              "over the registry's own tables, and lets a refusal rise"),
             ('readers/bvbrc_data_views.py',
              'steps 1 and 4 at another receiver: it accepts the form with validate_closed_schema (of the '
              'gene context copy) and raises ReportBoundaryError with codes of its own when the handed facts '
              'differ from the recorded ones'),
             ('model_exchange/sequence_homology_evidence_action_transport.py',
              'its own generation_schema, which the example Episodes ask their model with (for the choice of '
              'a go, not for a report)')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_communication/validate_form/a_report_is_admitted_by_a_closed_grammar_and_refused_with_a_code_and_the_place.py',
               'steps 1 and 4 in full: every rule of the grammar, the order of the checks, how a refusal is '
               'written, and how a refusal of a check written elsewhere reaches the sender'),
              ('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'steps 2 and 3 in full, with what a source puts under its key, the one reference the host '
               "grants, and the variant where the model's judgement is a choice of which recorded result to "
               'use'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'how a source registers a kind of recorded fact so that a receiver can ask for it by name'),
              ('forms/lessons/gene_context_evidence_communication/validate_form/the_same_boundary_for_another_kind_of_evidence.py',
               'the three copies of this module side by side, and which to take for a new kind of work'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               "the closed form and the plain finite copy across the library's other contracts"),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               "the step before this one: a model's text read into data before it is put in a form"),
              ('reports/lessons/report_reading/need_problems/each_need_says_what_it_is_for.py',
               'what a receiver asks back at all: what would move its next decision and nothing it would not '
               'use'))}
