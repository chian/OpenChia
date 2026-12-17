LESSON = {'topic': 'A kind of fact a child can hand back is registered once, beside the code that makes it, as a '
          'name, a closed schema and one sentence of what it means and does not mean; a parent binds a whole '
          'top-level field of its form to that name with exactly that schema, and each row that comes back '
          "is checked again by that kind's own check",
 'use_when': 'a parent is to receive, in its own report form, facts that code already holds about a run of '
             'an outside program (chosen numbers, files, saved sheets, failures), chosen by the parent, '
             'filled by code and not by a model, and with no way for the form to reshape or reword them',
 'files': ('messages/msg_to_child.py', 'messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'Every module of this family offers a registry, a function named <kind>_fact_sources(): for each '
         'kind of fact the module can deliver it gives one entry under a source name, with type array, a '
         "one-sentence 'meaning' and a 'report_schema', which is an array of that kind's closed row form "
         "tagged 'x-source' with the same name. The registry sits in the module whose code makes the facts, "
         'so the shape and the meaning of a fact are written once, where the rows are made, and a form can '
         'only point at them. The parent chooses which kinds it wants and under which field name; it cannot '
         "change what a fact looks like. The reason, in the form code's own words, is that recorded fields "
         'bind to facts instead of asking a second model to compose them: code puts the held values into '
         'those fields unchanged, and the model fills only the judgement fields.\n'
         '\n'
         "The path has three steps. (1) Offered: the registry. (2) Compared, when the parent's form is "
         "compiled: in the communication module of each kind of evidence, a field whose 'x-source' carries a "
         'registered prefix must be a whole top-level field, and its schema must be identical, as JSON with '
         'sorted keys, to the registered report_schema; a name the registry does not hold is refused too. '
         'The comparison is of the JSON text, so True, 1 and 1.0 count as three different values. A registry '
         'is imported only when a form holds a field of its kind. (3) Admitted, when the report comes back: '
         "each row of a bound field goes to that kind's own value check, which checks what a schema cannot "
         'say (identities made of what they name, flags that must agree; see the lesson on checking a '
         'returned view), and a refusal names the field.\n'
         '\n'
         'The meaning sentence is the part to copy as a habit. It states facts about the rows, gives no '
         'instruction, and says what the rows must not be taken for: unavailable numbers are not zero and an '
         'E-value is not paired relevance (pairwise rows); unbound rows are measurements without an invented '
         'biological subject, and there is no annotation score (HMMER rows); null and a measured zero are '
         'distinct (additional-database rows); integrity is observed scope, never inferred coverage, '
         'preparation facts carry no scientific confidence, paths confer no byte access (utility facts); '
         'masking quantities carry no function confidence; the MinHash counts say that neither the searched '
         'population nor the completeness of the search is known; document counts of a fetched page are '
         'acquisition metadata (BV-BRC); a saved-sheet descriptor is not receipt of the values it does not '
         'select (protein structure); provenance identities do not grant source access (fluorescence). The '
         'schema tells code what is valid; the sentence tells the receiver what it is looking at.\n'
         '\n'
         'What differs between the registries, and when each is wanted.\n'
         '- Which steps are wired. The utility and masking kinds are compared and admitted in the forms of '
         'all three kinds of evidence. The standard-database and additional-database kinds are compared in '
         "all three, and admitted only by the form's general schema check. Of the four MinHash families only "
         'the calculation diagnostics are compared (in the gene-context and sequence-homology forms). '
         'Fluorescence and protein structure are compared and admitted in the evolutionary-history form, the '
         'protein-structure rows through a table from source name to validator kept in that form. The '
         'pairwise, HMMER and BV-BRC data registries are read by no form check in this library; the BV-BRC '
         'module brings its own return check instead, which requires a bound field to equal the facts '
         'recomputed from the kept records, a stronger tie than an equal schema (see the lesson on checking '
         'a returned view).\n'
         '- Where the schema comes from. From one table of families and measures (pairwise, HMMER, both '
         'database views): a family added to the table is described without another function. From the '
         'schema of the stored record each fact copies (utility: the extraction row, inspection, integrity '
         'record, artifact occurrence, failure, with a source reference and, where a run holds several '
         'databases, a database key added): a change to the stored record changes the view with it. From '
         'shared contracts (fluorescence, BV-BRC, protein structure). The protein-structure schemas carry '
         'their definitions inside them and an $id that is a digest of their own content, so a form can hold '
         'one without referring to the module, and a changed form has a different id.\n'
         '- Result-wide kinds. The two database registries add, beside one source for each family of rows, '
         'the references of the result, the failures as a closed record, and four yes-or-no facts on how far '
         'the work went (acquisition complete, projection complete, native execution successful, complete); '
         'their rows are unique by calculation and record key. The additional-database registry also lists '
         'the saved inputs of a function calculation that may be selected again.\n'
         '- A stored file as a reference. Fluorescence marks the artifact reference of a saved sheet as a '
         'reference of the artifact namespace, so a stored file crosses as a reference that is resolved '
         'later and not as text that names a path.\n'
         '- Copies. Every registry except the pairwise and HMMER ones hands out a fresh copy on every call '
         'that shares no object with the module or with another call, so a caller that edits one changes '
         'what nobody else reads; the utility and masking modules also build FACT_SOURCES once at load for '
         'their own value checks. The pairwise and HMMER row forms are built anew on each call but share '
         'nested pieces (the reference and key forms) with the module, so an edit to one of those reaches '
         'every later caller.\n'
         '- Which kinds are built. Fluorescence reads which kinds a form asks for from the bindings of its '
         'top-level fields alone (requested_fluorescence_sources: a set, so order and repeats do not matter; '
         'a binding with the fluorescence_ prefix that names no registered kind refuses at once rather than '
         "reading as 'asks for nothing'). select_fluorescence_return_facts then returns only those kinds, "
         "each row checked by its kind's checker through one table from name to checker (a fifth kind is one "
         'more name and one more entry); a kind asked for and not held refuses, while a held empty list is a '
         'fact and comes back empty. The BV-BRC and MinHash views take the requested families as an argument '
         'and build no other.\n'
         '- Copies for each kind of evidence. The utility, masking, both database and MinHash modules exist '
         "once for each kind of evidence, and each kind's form imports its own copy. The copies differ only "
         'in import lines, except two: the gene-context masking copy holds only the registry, the value '
         'check and the two failure functions, so a child of that kind can be asked for masking facts and '
         'its report is checked, but nothing there builds the view; and the gene-context additional-database '
         'copy has no saved_function_descriptor.\n'
         '\n'
         "When to build it so: where what is recorded has a shape too rich for the form's own small grammar, "
         'or numbers that must reach the parent exactly as they were stored. A judgement about those facts '
         'is a field the model fills beside them. Fixed numbers: none; the names of kinds, sources and '
         'stages are closed lists.',
 'shows': 'from function_library.readers.fluorescence_return_views import (\n'
          '    fluorescence_fact_sources, select_fluorescence_return_facts)\n'
          '\n'
          'sources = fluorescence_fact_sources()\n'
          "failed = sources['fluorescence_failures']\n"
          "assert failed['report_schema']['x-source'] == 'fluorescence_failures' and failed['meaning']\n"
          "form = {'type': 'object', 'properties': {'failed': failed['report_schema'], 'note': {'type': "
          "'string'}}}\n"
          "failure = {'code': 'input_file_unavailable', 'stage': 'input', 'input_index': 0, 'role': "
          "'event_input:0'}\n"
          "held = {'fluorescence_failures': [failure], 'fluorescence_contexts': []}\n"
          "assert select_fluorescence_return_facts(held, schema=form) == {'fluorescence_failures': "
          '[failure]}\n'
          'try:\n'
          '    select_fluorescence_return_facts({}, schema=form)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'fluorescence_return_requested_source_unavailable', error\n"
          'else:\n'
          "    raise AssertionError('a kind asked for and not held must refuse')\n"
          "failed['report_schema']['items'] = {}\n"
          "assert fluorescence_fact_sources()['fluorescence_failures']['report_schema']['items'] != {}",
 'runs': 'python',
 'seen_in': (('readers/fluorescence_return_views.py',
              "the whole path in one small file: the registry with its four meanings, the saved sheet's "
              "artifact reference marked as a reference, the reading of a form's bindings, the one table "
              'from kind to checker, and the choice of only the kinds asked for'),
             ('readers/*_evidence_blast_utility_result_views.py',
              'blast_utility_fact_sources: fourteen kinds whose schemas are taken from the stored records '
              'they copy; the sequence and missing kinds accept a standard row or a VDB row, and the VDB row '
              'carries a version tag because the two shapes share one source name; '
              'validate_blast_utility_fact_values is the admission check'),
             ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
              'masking_fact_sources: seven groups, every row closed and holding no free text; '
              'validate_masking_fact_values is the admission check'),
             ('readers/evolutionary_history_evidence_sequence_masking_result_views.py',
              'the same registry and checks'),
             ('readers/gene_context_evidence_sequence_masking_result_views.py',
              'the registry, the value check and the failure functions only; no view is built in this copy'),
             ('readers/*_evidence_native_blast_standard_database_result_views.py',
              'standard_blast_database_fact_sources: one source for each family of rows from the definitions '
              "table, plus the result's references, failures and four completeness flags"),
             ('readers/*_evidence_native_blast_database_result_views.py',
              'native_blast_database_fact_sources: the same, plus the saved inputs of a function '
              'calculation'),
             ('readers/*_evidence_bvbrc_minhash_views.py',
              'minhash_fact_sources: four families written as fresh deep copies; only the diagnostics family '
              'is compared by a form'),
             ('readers/bvbrc_data_views.py',
              'bvbrc_data_fact_sources: six kinds whose sentences are matched to the shared schemas by '
              "position; no form check reads it, and validate_bvbrc_data_return is the module's own return "
              'check'),
             ('readers/protein_structure_result_views.py',
              'protein_structure_fact_sources: four self-contained schemas with a digest as their id; the '
              'validators that admit the rows check their form and the relations inside them, and do not '
              "make the comparison with the original result record that the projections' meaning sentence "
              'speaks of'),
             ('readers/blast_pairwise_result_views.py',
              'native_blast_fact_sources: built from FAMILY_SOURCES and the measures table; read by no form '
              'check here'),
             ('readers/hmmer_native_result_views.py',
              'native_hmmer_fact_sources: the same built for three families; read by no form check here'),
             ('forms/sequence_homology_evidence_communication.py',
              'validate_closed_schema compares each registered kind whole; validate_form admits the utility '
              'and masking rows through their value checks'),
             ('forms/gene_context_evidence_communication.py',
              "the same two steps against this kind's copies"),
             ('forms/evolutionary_history_evidence_communication.py',
              'the same, with the fluorescence and protein-structure kinds compared and admitted as well')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'How one report form is filled: the judgement fields by a model and the recorded fields by '
               'code, unchanged, from what the source recorded.'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               'Other sources that register their kinds of fact, among them a kind whose answer is shaped by '
               'the question, and what a new kind needs before the form check accepts it.'),
              ('readers/lessons/hmmer_native_result_views/validate_native_hmmer_result_selector/a_receiver_picks_families_rows_and_measures_in_a_closed_selector_refused_unless_the_run_behind_it_could_hold_them.py',
               'How the receiver chooses which rows and numbers of a recorded result fill a kind, in a '
               'closed selector checked before any work.'),
              ('readers/lessons/sequence_homology_evidence_blast_utility_result_views/validate_blast_utility_projection/a_view_is_trusted_only_after_what_it_may_hold_and_the_references_it_hands_on_are_derived_again.py',
               "What the admission check and a view's own check recompute when the report comes back, so "
               'that a row not asked for or a reference never granted is refused.'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               'How a parent decides which facts to ask for at all, starting from the decision it makes '
               'next.'))}
