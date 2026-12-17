LESSON = {'topic': 'A form is checked in two steps: its closed shape, then the record against itself and against what '
          "produced it, with what a reader derived from a program's output worked out again from that output",
 'use_when': 'writing the validator of a record that later steps will trust without redoing the work: a '
             "result a child returns, a saved sheet read back later, a document read from a program's text, "
             'a request with its supplied context; deciding what to check beyond types and required keys, '
             'what to work out again and what to leave to the calculation',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py', 'task.py'),
 'says': 'A closed shape is not enough. Every validator of this family checks the shape first (every key '
         'named, none extra, enumerations spelled out, an integer only an int and never 1.0 or True, a '
         'number only finite, no cycle) and then the relations a shape cannot say: the parts of the record '
         'are checked against each other and against what produced them, and what a reader derived from a '
         "program's output is worked out again from that output. So a record that contradicts itself, or one "
         'that was built or edited by another route than its reader, is refused, and whoever reads it never '
         'has to decide which of two disagreeing fields to believe. The check raises on the first broken '
         'relation with one stable code, repairs nothing, reads no file, and hands back a detached copy, so '
         "the caller's own value is never touched.\n"
         '\n'
         'The plainest form of it is validate_blast_utility_record(kind, value): copy the value as JSON, '
         'check it against SCHEMAS[kind], then run _VALIDATORS[kind] on the copy. The relation functions of '
         'the table are written to run only after the shape (validate_preparation_operation says so in its '
         'docstring), so they read keys without guarding them; validate_preparation_document_relationships, '
         'validate_vdb_member_relationships and validate_vdb_context_relationships are entries of that '
         'table, and its entry for an operation (_operation) sends a preparation request on to '
         'validate_preparation_operation and a VDB request to validate_vdb_utility_operation.\n'
         '\n'
         'What must agree, with where each shows:\n'
         '- a state and its evidence: a run that succeeded or completed returned 0, one that failed returned '
         'non-zero or nothing known, one never attempted has no code (the outcome of the blast utility and '
         'masking forms, the executions of the conservation value and the phylogeny context; the blast '
         'utility outcome also needs a closed writer to call a run succeeded); a value is present exactly '
         'when its state says available or present (a number cell of the protein structure form, every '
         'quantity of the conservation and phylogeny forms), and a count or fraction of masking holds either '
         "a value or the reason it has none, never both; a parser's status agrees with how complete the "
         'alignment it parsed is, and a capture called complete kept as many bytes as the original had '
         '(conservation);\n'
         '- a copy and its source: a field one record copies from another must equal it, compared with a '
         'type-sensitive equality (the protein structure sheet: each correspondence row carries unchanged '
         'the symbol, position, residue and alpha-carbon choice of the sequence row it points at, and a '
         "pair's coordinate equals that atom's; masking: the return code and output-complete flag of the "
         "custody equal the outcome's; phylogeny: a branch's length is its node's, and a support measurement "
         'names its node as its subject and carries the method and scale of the observation that claims it; '
         'protein structure again: an uncertainty row a pair names is for that same atom, and what a fit '
         "used or excluded was requested; preparation: an alias file's fields are exactly the rows of their "
         'keys, in order, with the same line and lexeme, and a diagnostic row carries a count, a parameter '
         'observation or an output reference exactly for the categories that have one);\n'
         "- an identity and the content it names: an artifact reference is 'artifact_' and its sha256 "
         '(protein structure, conservation, phylogeny); the calculation id of the protein structure '
         'components is the digest of its numerical inputs and parameters, so a result cannot be attached to '
         "other inputs; a row's label is the first word of its header, and the alignment's identity is its "
         "artifact reference plus '#alignment' (conservation);\n"
         '- a declared population and what uses it: the inputs an operation declares are exactly those its '
         'parameters read, refused in both directions (preparation); the coordinate pairs are exactly the '
         'correspondence rows that map both sides, in order (protein structure); the stored trees of a role '
         "are as many as the output says it kept (phylogeny); the sheet's inputs are exactly the custody's "
         '(masking); the entry bindings are the selectors, in order (VDB context); the masked fraction of a '
         'masking component has the masked positions over the input length, and is given only with a '
         'numerator no larger than a non-zero denominator (the components of the masking form, the record '
         "the sheet's numbers are put into);\n"
         '- a kind and the fields it allows: a read identity only on a read, a reference identity only on a '
         'reference or a whole-genome sequence, neither on a member of unknown kind, nothing worked out from '
         "an identifier, and each identity carries a pointer to where it was reported (VDB member); a mode's "
         'own combinations, such as an index made from FASTA having an input and no database, and every '
         "output path relative so what is written stays inside the run's folder (preparation operation); "
         'only its own named fields in each kind of document (preparation); statistics only from the one '
         'program that writes them (masking);\n'
         '- a record and the request it belongs to: a context is refused when it describes another request '
         '(VDB context: same view, same inputs in the same places, same entries, a database binding of the '
         "request's key that lists every path used, dependencies that resolve); a parsed output's format is "
         "the operation's (masking); a tree's source file is the output the context holds for its role "
         "(phylogeny); the scientific mode is the request's (protein structure).\n"
         '\n'
         'What is worked out again, and what is not. Work out again what can be read off the stored output '
         'itself: the masked intervals as the runs of lowercase letters or of positions turned into N, and '
         'half-open intervals as the native inclusive ones plus one (masking); the leaves as the nodes '
         'without children and the branches as the nodes with a parent (phylogeny sheet); a count from its '
         'digits (preparation); the modal symbol of a site as the character its first source row holds at '
         'that column, for the rows on the page (conservation); a page and its four counts from the '
         "selection (conservation value, phylogeny value); a token's byte span from its UTF-8 length "
         '(preparation list). Where the producer has a function for it, the check calls that same function, '
         'so builder and check cannot drift apart: _mask_runs serves both; the conversion variant of the '
         "masking sheet must equal what the reader's one constructor (_conversion_output) builds again from "
         "the same inputs, which the code's comment says prevents saved rows or omissions from bypassing the "
         'original source and outcome proof; a stored pairwise alignment in the protein structure form must '
         "equal what the grader's build_biopython_pairwise_sheet builds from the native result; the "
         'conservation and phylogeny values are checked with the same _page, _accounting and _indices the '
         'builders call. A scientific calculation is not redone in the form: the phylogeny sheet holds a '
         'quantity to its population and its state, not to an arithmetic, _mask_runs says it only extracts '
         'runs and leaves the counting to the calculator, and the conservation builder says it never parses, '
         'counts or calculates.\n'
         '\n'
         'A part the record says it could not read asks less, exactly there. Rows numbered from zero may '
         'leave a gap only when the document carries a failure saying a row or the document could not be '
         "read (preparation); with the input only partly read, a row with no match is 'unavailable' and not "
         "'unmatched', and the unmatched inputs are listed only when the input was read whole "
         '(conservation); an output whose tree count is unknown must have no tree stored (phylogeny); the '
         'checks against the input sequence run only on a record that claims a measurement (masking). So a '
         'partial record stays valid as partial, and nothing it does not hold is claimed.\n'
         '\n'
         'Who runs it: both ends of the exchange. The builder checks what it built before handing it on '
         '(conservation_public_value, project_phylogeny_value, populate_sequence_masking_sheet, the tools '
         "that read a program's output), and the reader checks what it is given before it reads a field "
         '(project_phylogeny_value checks the sheet first; the result views check the VDB context and the '
         "operation first). A return that adds one granted reference runs the value's check again on the "
         'rest (project_conservation_return, project_phylogeny_return).\n'
         '\n'
         'What it does not do: no validator of the family reads a file, launches work, authenticates a '
         "digest against bytes or decides what to fetch; each module's docstring says so in its own terms "
         '(no I/O, no acquisition, no authentication of a file or custody). The step that holds the bytes '
         'checks them and records that it did. validate_vdb_utility_context states its limits: with no '
         "database binding only the selection and the internal links are checked, and a list's bytes and the "
         "metadata's content are shown true where the original bytes are held.\n"
         '\n'
         'The variations, and when to want each.\n'
         '- The shape step. Draft 2020-12 JSON Schema with integer redefined as int only and number as '
         'finite: the protein structure form (its schemas a projection of its TypedDict declarations), the '
         'conservation and phylogeny forms (one table of definitions, also handed out as the schema of the '
         'result). A closed-schema checker of its own (_schema): the blast utility, preparation and VDB '
         'forms, whose branches are also handed out (blast_utility_schema_for_version). Exact key sets '
         "written into each kind's own function (_object): the masking form, whose request schema is "
         "generated from its parameter table; there each part's key set and types are checked in its own "
         "function just before that part's relations, part by part, rather than the whole shape before any "
         'relation. Where a shape is also handed to whoever fills the record, it is kept as one object (a '
         "schema, or the masking form's parameter table) from which both the check and the shape handed out "
         "come, so the two cannot differ. Where a schema's const or equality forgives a type (2 equals 2.0), "
         "the relation step checks the type again (conservation's threshold must be a float and its decimal "
         'places an int; same, the type-sensitive equality of the protein structure form).\n'
         '- How the relation step finds its record. A table by the kind name the caller passes: blast '
         'utility, masking. A walk over every nested object, children first, recognising each record by its '
         'key set or its version: _relations of the protein structure form, so a number cell, a file '
         'identity or a selection is held to its relations wherever it sits, and one _validate serves every '
         'public name; the protein structure result views do the same on a fragment cut from a sheet, which '
         'need not carry its enclosing record. One composed function for a stored record, which calls the '
         'validators of its parts and then checks across them: the phylogeny sheet (the context, then each '
         'tree record), the conservation value, the VDB context (the closed context, the request, each '
         'database binding and occurrence through the core validator). Want the walk when the same small '
         'records sit inside many larger ones and parts are shown on their own; want the composed function '
         'when one stored record ties several finished records together.\n'
         '- The codes. Each module refuses with its own prefix and a code that names the relation '
         '(blast_utility_native_outcome, sequence_masking_native_soft_mask_relationship, '
         'protein_conservation_association_state_conflict, protein_phylogeny_branch_length_conflict). The '
         'protein structure form refuses with the same closed IssueCode words a record carries as an issue, '
         'so a refusal and a recorded problem speak one vocabulary, and a missing key, wrong type, index out '
         'of range, too deep a nesting or an overflow met while checking is invalid_schema. The blast '
         'utility form turns a recursion into finite_json_required and any other unexpected ValueError into '
         'record_invalid.\n'
         "- How much is given. validate_vdb_utility_context takes the database binding and the request's "
         'input occurrences as optional arguments and checks more the more it is given; the other validators '
         'take one record.\n'
         '- One exception kept on purpose. A page of the conservation value can hide the duplicate siblings '
         "of a row, so a row seen alone may keep the 'ambiguous' state its full set of siblings gave it; the "
         "code's comment says so.\n"
         '\n'
         'Fixed numbers: none takes a decision from an Episode. The conservation threshold (0.8, strictly '
         'greater) and display (two decimal places, ties to even) are constants of the schema that the '
         'context must carry; 0 to 100 is the range of a percent support in the phylogeny sheet; the line '
         "positions of the profile auxiliary file (line 9 plus twice the profile's number, and the next; "
         "settings on lines 1, 2, 3 and 8) are that native file's layout. The near-copies of these modules "
         'for other kinds of evidence differ only in their import lines.',
 'shows': 'from function_library.forms.sequence_homology_evidence_blast_utility_contracts import '
          'validate_blast_utility_record\n'
          '\n'
          "ended = {'started': True, 'returncode': 0, 'state': 'succeeded', 'writer_closed': True, "
          "'inventory_complete': True}\n"
          "kept = validate_blast_utility_record('NativeOutcome', ended)\n"
          'assert kept == ended and kept is not ended\n'
          "for broken, code in (({**ended, 'extra': 1}, 'blast_utility_schema_invalid'),\n"
          "                     ({**ended, 'returncode': None}, 'blast_utility_native_outcome')):\n"
          '    try:\n'
          "        validate_blast_utility_record('NativeOutcome', broken)\n"
          '    except ValueError as error:\n'
          '        assert str(error) == code\n'
          "row = {'ordinal': 0, 'line_number': 1, 'token_ordinal': 0, 'original_token': 'nt', 'start_byte': "
          "0, 'end_byte': 2}\n"
          "document = {'version': 'blast_preparation_document', 'kind': 'list', 'occurrence_id': 'occ1',\n"
          "            'native_fields': [], 'rows': [row], 'checks': [], 'failures': []}\n"
          "validate_blast_utility_record('PreparationDocument', document)\n"
          "row['end_byte'] = 5\n"
          'try:\n'
          "    validate_blast_utility_record('PreparationDocument', document)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_utility_preparation_list_span'",
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'validate_blast_utility_record: copy, SCHEMAS[kind], then _VALIDATORS[kind]; _outcome is the '
              'state-and-evidence check; _operation sends a preparation or VDB request to its own relation '
              'function'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'validate_preparation_operation: the declared inputs equal the set the parameters use; '
              'validate_preparation_document_relationships: fields equal their located rows, a count equals '
              'its digits, a span its UTF-8 length, and ordinals may leave a gap only where a failure says a '
              "row was unreadable; an alias file's residue count must say it was reported by the native "
              'text, not computed'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'validate_vdb_member_relationships: the kind decides which identity may be filled; '
              'validate_vdb_utility_context: a context bound to the exact request, checking more the more it '
              'is given, with its limits in its docstring'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              '_sheet and _parsed: shape by exact key sets in each function, then the intervals worked out '
              "again by _mask_runs; _conversion_sheet_relationships rebuilds the output with the reader's "
              'own constructor'),
             ('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              '_validate: strict JSON Schema, then _relations walking every nested record by its key set or '
              'version; _check_sheet ties the chain of records; _check_components recomputes the calculation '
              "id; _check_snapshot rebuilds the stored alignment with the grader's builder; refusals are "
              'IssueCode words'),
             ('forms/protein_conservation_result_contracts.py',
              '_validate_value: state and evidence, identities from content, label matching between two '
              "tables, and the page and its counts recomputed with the builder's own functions; the "
              'ambiguity kept on purpose for a row seen alone'),
             ('forms/protein_phylogeny_result_contracts.py',
              'validate_phylogeny_sheet: composed from the context and tree-record checks, then each tree '
              'against the context, with no arithmetic redone; validate_phylogeny_value recomputes the '
              'window and its accounting'),
             ('forms/*_evidence_blast_utility_contracts.py',
              'the same code for each kind of evidence; only imports differ'),
             ('forms/*_evidence_blast_preparation_contracts.py',
              'the same code for each kind of evidence; only imports differ'),
             ('forms/*_evidence_blast_vdb_utility_contracts.py',
              'the same code for each kind of evidence; only imports differ'),
             ('forms/*_evidence_sequence_masking_contracts.py',
              "the same code for each kind of evidence; each calls its own kind's reader module when it "
              'rebuilds'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'the same code for structural homology evidence; only imports differ'),
             ('readers/sequence_homology_evidence_sequence_masking_inputs.py',
              'populate_sequence_masking_sheet validates every part and then the finished sheet before '
              'returning it'),
             ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              '_conversion_output, the one constructor the sheet check calls again'),
             ('grading/evolutionary_history_evidence_biopython_pairwise_grader.py',
              'build_biopython_pairwise_sheet, which the protein structure form calls again to trust a '
              'stored alignment'),
             ('readers/protein_structure_result_views.py',
              '_shared_relations: the same relations checked on a selected fragment that lacks its enclosing '
              'record'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              "the reader's end: the VDB context and the operation are checked before a result is read "
              'against them'),
             ('tools/sequence_homology_evidence_blast_database_extraction.py',
              'a tool that validates what it is handed before reading and what it built before returning it'),
             ('jobs/native_blast_utility_*context.py',
              'the context of a finished job is checked with validate_vdb_utility_context before it is used'),
             ('calculations/phylogeny_calculation_contracts.py',
              'validate_literal_site_conservation_components, which the conservation builder calls on the '
              "components: the calculation's own contract holds a site's quantities to their population and "
              'state and does not recount characters'),
             ('forms/phylogeny_format_contracts.py',
              'validate_tree_record, the check of one parsed tree that the phylogeny sheet runs first; '
              'validate_alignment_document, the same identity-from-content checks on an alignment'),
             ('forms/native_protein_structure_contracts.py',
              'validate_protein_structure_request compares a request with the records it names through same, '
              "for instance a declared transform's selections with the request's")),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/what_a_program_got_wrong_is_written_into_the_record_and_never_raised.py',
               'the other half: a fault of the caller is refused here, a fault of the program is kept in the '
               'record as data'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/the_forms_of_one_masking_run_each_record_tied_to_what_it_rests_on.py',
               'how an output row is tied to its input before any of its intervals are checked against that '
               'input'),
              ('forms/lessons/native_fluorescence_contracts/validate_fluorescence_job/a_bundle_of_declarations_is_checked_as_a_linked_graph_before_any_data_is_read.py',
               'the first step of the VDB context check, the closed context alone'),
              ('tools/lessons/native_blast_vdb_utility_context/authenticate_vdb_utility_context/authenticate.py',
               'where what the form leaves unchecked is shown true from the original bytes'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/validate_calculation_parameters/a_comparison_request_states_everything_that_decides_its_result.py',
               'the rebuilt alignment in detail'),
              ('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'the builder whose output this check holds, and why it calculates nothing'),
              ('forms/lessons/blast_analysis_kind/derived_analysis_kind/a_kind_that_decides_how_a_result_is_read_is_declared_and_read_again_and_a_saved_context_is_resolved_again.py',
               'the same working-out-again applied to a saved context by every later reader'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               "the same check of a saved sheet's parts against each other, where nothing is reread or "
               'recomputed'))}
