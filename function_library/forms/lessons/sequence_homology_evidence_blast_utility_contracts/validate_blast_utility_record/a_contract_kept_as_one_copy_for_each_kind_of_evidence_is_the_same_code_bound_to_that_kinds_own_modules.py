LESSON = {'topic': 'A contract kept as one copy for each kind of evidence: the copies are the same code and differ '
          "only in the import lines that bind each to its own kind's record module, sibling contracts, "
          'readers, tools and graders',
 'use_when': 'several kinds of evidence (or several Episodes) need the same closed contract for an outside '
             "program's jobs and results, each kind must be tunable without changing the others, and a "
             'designer must know what a copy for a new kind has to change, what it calls back into, and '
             'which copy the code shared by every kind binds',
 'files': ('task.py',),
 'says': 'The point. A set of closed contracts is kept once for each kind of evidence that uses it. Compared '
         'with the import statements left out, the copies are the same code. What makes a copy belong to its '
         "kind is only its import lines: each copy calls its own kind's modules, and each kind's tools and "
         'readers are built on their own copy. A change made in one copy reaches that kind alone; a change '
         'meant for every kind has to be made in each copy.\n'
         '\n'
         'The sets kept this way. (1) The five contracts of the sequence search program, one set for each of '
         'sequence homology, gene context and evolutionary history evidence: the standard database job '
         '(<kind>_evidence_native_blast_standard_database_contracts), the database preparation '
         '(_blast_preparation_contracts), the utility results (_blast_utility_contracts), the archive '
         'utilities (_blast_vdb_utility_contracts) and the masking records (_sequence_masking_contracts). '
         '(2) The execution contracts (closed forms, the canonical text and digest of a value, the '
         'commission and the handoff of a job), one for each of sequence homology, gene context, '
         'evolutionary history and structural homology. (3) The protein structure contracts, one for '
         "evolutionary history and one for structural homology. (4) The strict reading of a model's JSON "
         'answer, kept as forms/forms_boundary_validation.py and again as '
         'forms/sequence_homology_evidence_boundary_validation.py. What differs besides imports changes '
         'nothing that runs: the evolutionary history standard database copy has one more sentence in its '
         'module docstring, the sequence homology boundary copy has a one-line docstring, and the structural '
         'execution copy takes plain() from records/structural_homology_evidence_domain.py where the others '
         'take it from forms/<kind>_evidence_communication.py, the same function.\n'
         '\n'
         'What binds a copy to its kind. (a) Its record module, records/<kind>_evidence_domain.py, for '
         'ContractError and parse_sequences. These are the same in every kind: ContractError is one class '
         'that every record module imports from the same place, so code that catches it catches it from any '
         "kind's copy. (b) Its sibling contracts of the same kind: the utility contract builds its schemas "
         "from the same kind's preparation and archive-utility builders, the preparation and archive "
         "contracts take their schema-building functions from the same kind's standard database contract, "
         "and the protein structure contract takes canonical and digest from the same kind's execution "
         "contract. A kind's set is therefore copied whole. (c) Modules of its own kind that are not forms, "
         "called from inside a validator: the utility contract's check of a prepared artifact set calls "
         "tools/<kind>_evidence_blast_preparation_population.py; the archive contract's check of an "
         'extraction calls tools/<kind>_evidence_blast_database_extraction.py to normalise symbols; the '
         "masking contract's checks call readers/<kind>_evidence_blast_maskinfo_inputs.py; the standard "
         "database contract's metadata registry asks "
         'readers/<kind>_evidence_native_blast_database_metadata.py, whose rows name '
         'calculations/<kind>_evidence_blast_sequence_database.py; the protein structure contract rebuilds a '
         'stored alignment with grading/<kind>_evidence_biopython_pairwise_grader.py. So a copy for a new '
         "kind needs that kind's own readers, tools and graders in place. (d) What is the same for every "
         'kind is not copied: the copies that need them import forms/native_blast_database_contracts.py '
         '(preparation and utility), forms/blast_program_context.py (standard database) and '
         'instructions/launch_instructions.py (execution) from one place.\n'
         '\n'
         "Who binds which copy. Each kind's tools, readers and other contracts import that kind's copy and "
         "no other's: the gene context copies, for example, are imported only by the gene context database "
         'extraction, preparation and preparation-population tools, the gene context result views and '
         'metadata and masking readers, and the other gene context contracts. Code that serves every kind '
         'binds one copy, and that copy is then not private to its kind: the search contracts not made for '
         'one kind (forms/native_blast_utility_contracts.py, forms/native_blast_masking_contracts.py, the '
         'utility materializations and practical execution records, the preparation-input reader, the '
         'utility job context, the archive context, database inspection and database-building tools) import '
         'the sequence homology copies; the sequence homology boundary copy is bound by the sequence '
         'homology, feature calling and organism identification Episodes, the other by the experimental '
         'activity Episodes and by model_exchange/strict_output.py, the strict-output transport through '
         'which every Episode that uses model_exchange/validity_fix.py reaches it. The execution contracts '
         'split: the command tools and the native acquisitions bind the sequence homology copy, while the '
         'native storage, local file capture, protein structure job contract and result views bind the '
         'evolutionary history copy. A change to such a copy reaches every module that binds it.\n'
         '\n'
         'Why copies. A change made in one copy reaches only the modules that bind it, so one kind can be '
         'changed without changing another. The other way the library offers is one function that takes what '
         'differs between uses as parameters and that each Episode calls explicitly with its own pieces; '
         'with it a change is made once and reaches every user. Copies are the choice where each kind must '
         'be tuned alone.\n'
         '\n'
         "Making a copy for another kind. Copy the kind's whole set and rename every import that names the "
         'old kind. Most of them are inside function bodies (the preparation contract 5 of its 7, the '
         'utility contract 7 of 11, the archive contract 6 of 9, the masking contract 2 of 3, the protein '
         'structure contract 1 of 2, the standard database contract its only one): the preparation '
         "contract's docstring says validation imports lazily to avoid a circular initialization dependency "
         '(the utility contract imports the preparation and archive contracts when it loads; they import it '
         "back inside their functions) and a second failure policy, and the standard database contract's "
         'docstring says no metadata module is imported by producer validation or execution, so its other '
         'functions run with no reader. An import missed inside a function is not seen when the module '
         "loads; the copy would call the old kind's module only when that function runs. As the copies "
         'stand, none imports a module of another kind. The standard database registry also checks its '
         "kind's reader where the two meet: it keeps the reader's rows for the four (consumer, schema) pairs "
         'the job form admits (_METADATA_TUPLES), and raises metadata_registry_contract_mismatch unless they '
         "are exactly those four in that order, so a new kind's reader that registers something else is "
         'found at once.\n'
         '\n'
         'Fixed numbers: none.',
 'shows': 'from function_library.forms.sequence_homology_evidence_native_blast_standard_database_contracts '
          'import standard_blast_database_metadata_registry as homology_registry\n'
          'from function_library.forms.gene_context_evidence_native_blast_standard_database_contracts import '
          'standard_blast_database_metadata_registry as context_registry\n'
          'from function_library.forms.sequence_homology_evidence_blast_utility_contracts import '
          'ContractError as homology_error\n'
          'from function_library.forms.gene_context_evidence_blast_utility_contracts import ContractError as '
          'context_error\n'
          'from function_library.forms.sequence_homology_evidence_execution_contracts import digest as '
          'homology_digest\n'
          'from function_library.forms.structural_homology_evidence_execution_contracts import digest as '
          'structure_digest\n'
          '\n'
          "# The same code: one value gets one name in every kind's copy, and one error class is raised.\n"
          "request = {'program': 'blastp', 'options': ['-evalue', '1e-5']}\n"
          'assert homology_digest(request) == structure_digest(request)\n'
          'assert homology_error is context_error\n'
          "# Bound to its own kind: each copy's registry leads to that kind's own calculation.\n"
          "print(homology_registry()[1]['populator_module'])\n"
          "print(context_registry()[1]['populator_module'])\n",
 'runs': 'python',
 'seen_in': (('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'the utility contract every lesson of this folder is written against; its SCHEMAS are built '
              "from the same kind's preparation and archive builders, and _artifact_set calls the kind's "
              'preparation-population tool; the copy that the search modules not made for one kind bind'),
             ('forms/gene_context_evidence_blast_utility_contracts.py',
              'the same code; imports name gene context modules only'),
             ('forms/evolutionary_history_evidence_blast_utility_contracts.py',
              'the same code; imports name evolutionary history modules only'),
             ('forms/sequence_homology_evidence_native_blast_standard_database_contracts.py',
              "standard_blast_database_metadata_registry: the kind's reader imported inside the function, "
              'its rows filtered to _METADATA_TUPLES and refused unless they are exactly those four. The '
              'registry only describes: its docstring says the bytes of a metadata input are checked by the '
              "reader's own validator, and that the native6 preparation entry among its rows is not a "
              'preparer of a standard job'),
             ('readers/*_native_blast_standard_database_result_views.py',
              "import _METADATA_TUPLES from the same kind's standard database contract and build the schema "
              "of a job's metadata descriptors from it, so the four pairs are one list read by the job "
              'schema, the job check (metadata_schema_unsupported), the registry and these views'),
             ('forms/gene_context_evidence_native_blast_standard_database_contracts.py',
              'the same code; the registry asks the gene context metadata reader'),
             ('forms/evolutionary_history_evidence_native_blast_standard_database_contracts.py',
              'the same code; the registry asks the evolutionary history metadata reader; one more docstring '
              'sentence'),
             ('forms/sequence_homology_evidence_blast_preparation_contracts.py',
              'its docstring gives why the sibling imports are made inside functions'),
             ('forms/gene_context_evidence_blast_preparation_contracts.py', 'the same code for gene context'),
             ('forms/evolutionary_history_evidence_blast_preparation_contracts.py',
              'the same code for evolutionary history'),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              "validate_vdb_sequence_extraction calls the kind's database-extraction tool"),
             ('forms/gene_context_evidence_blast_vdb_utility_contracts.py', 'the same code for gene context'),
             ('forms/evolutionary_history_evidence_blast_vdb_utility_contracts.py',
              'the same code for evolutionary history'),
             ('forms/sequence_homology_evidence_sequence_masking_contracts.py',
              "its record checks call the kind's maskinfo-input reader"),
             ('forms/gene_context_evidence_sequence_masking_contracts.py', 'the same code for gene context'),
             ('forms/evolutionary_history_evidence_sequence_masking_contracts.py',
              'the same code for evolutionary history'),
             ('forms/evolutionary_history_evidence_execution_contracts.py',
              'the execution contract whose lessons teach it; the copy native storage, file capture and the '
              'protein structure job contract bind'),
             ('forms/sequence_homology_evidence_execution_contracts.py',
              'the same code; the copy the command tools and native acquisitions bind'),
             ('forms/gene_context_evidence_execution_contracts.py',
              'the same code; bound only by readers/bvbrc_data_views.py, the views of selected BV-BRC data'),
             ('forms/structural_homology_evidence_execution_contracts.py',
              'the same code; plain() comes from the structural records module, the same function; bound '
              'only by the structural protein structure contract'),
             ('forms/evolutionary_history_evidence_protein_structure_contracts.py',
              'the protein structure contract whose lessons teach it; _check_snapshot rebuilds an alignment '
              'with the evolutionary history pairwise grader'),
             ('forms/structural_homology_evidence_protein_structure_contracts.py',
              'the same code; canonical and digest from the structural execution copy, the structural '
              'pairwise grader in _check_snapshot; the copy the acquisitions of structure files bind'),
             ('forms/forms_boundary_validation.py',
              "the strict reading of a model's JSON answer, bound by the experimental activity Episodes and "
              'by model_exchange/strict_output.py'),
             ('forms/sequence_homology_evidence_boundary_validation.py',
              'the same functions with a one-line docstring, bound by the sequence homology, feature calling '
              'and organism identification Episodes'),
             ('records/*_evidence_domain.py', 'where each copy takes ContractError and parse_sequences'),
             ('tools/*_evidence_blast_preparation_population.py',
              'called by the utility contract of the same kind'),
             ('tools/*_evidence_blast_database_extraction.py',
              'called by the archive contract of the same kind'),
             ('readers/*_evidence_blast_maskinfo_inputs.py',
              'called by the masking contract of the same kind'),
             ('readers/*_evidence_native_blast_database_metadata.py',
              'metadata_schema_registry, asked by the standard database contract of the same kind'),
             ('grading/*_evidence_biopython_pairwise_grader.py',
              'called by the protein structure contract of the same kind'),
             ('forms/native_blast_database_contracts.py', "shared by every kind's copies, not copied"),
             ('forms/native_blast_utility_contracts.py',
              'serves every kind and binds the sequence homology copies')),
 'leads_to': (('records/lessons/experimental_activity_evidence_domain/plain/one_record_vocabulary_is_copied_for_each_kind_of_evidence_and_two_copies_also_keep_the_function_that_makes_a_value_plain.py',
               'the record module each copy imports is kept once for each kind in the same way'),
              ('records/lessons/sequence_homology_evidence_execution_recording/publish_native_statistics/a_finished_slow_run_is_written_once_into_the_shared_timings_by_one_export_that_the_exit_hook_and_recovery_share.py',
               'copies for each kind that were adjusted for their kind (the recorders and the memory of run '
               'times), and when each adjustment is wanted'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/blast_utility_schema_for_version/a_new_kind_of_record_joins_a_closed_family_as_new_branches_and_the_old_ones_stay_exact.py',
               'what the utility contract itself is and how its branches are added'),
              ('forms/lessons/native_hmmer_contracts/validate_native_hmmer_job/a_job_for_an_outside_program_is_closed_on_every_side_and_its_files_follow_a_table_by_program_and_mode.py',
               'the job form whose metadata pairs the registry check guards'),
              ('forms/lessons/evolutionary_history_evidence_execution_contracts/canonical/one_canonical_text_names_a_value_binds_a_record_to_what_it_came_from_and_equality_is_exact_about_types.py',
               'the canonical text and digest the execution contracts give a value, and how their copies '
               'differ in what they accept before writing and what they give back'),
              ('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               'what the protein structure contracts are and how they are built'),
              ('forms/lessons/structural_homology_evidence_protein_structure_contracts/validate_file_identity/a_file_is_named_by_its_digest_and_this_copy_serves_the_acquisition_of_models.py',
               'how the structural copy is used where structure files are fetched'),
              ('forms/lessons/forms_boundary_validation/parse_json_value/a_model_answer_becomes_data_only_if_it_means_one_thing_and_is_otherwise_refused_with_its_kind_of_fault.py',
               "what the boundary copies do with a model's answer"))}
