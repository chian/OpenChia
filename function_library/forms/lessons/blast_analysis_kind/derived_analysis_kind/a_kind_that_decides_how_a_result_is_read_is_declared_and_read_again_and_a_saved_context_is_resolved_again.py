LESSON = {'topic': 'A kind that decides how a result is read is declared, read again by one function from what will '
          'run, and accepted only when the two are equal; a saved description of a run is resolved again '
          'from its own facts by every reader',
 'use_when': 'routing work to the right way of reading, grading or checking its result by what kind of work '
             'it is, where a wrongly named kind would send a result to the wrong reader without anything '
             "failing; or keeping a description of an outside program's run that several later steps rely "
             'on, where each step must know the description still agrees with itself and with the report it '
             'came from',
 'files': ('task.py',),
 'with': ('checked_analysis_kind',),
 'says': "When one controlled value decides how a job's result will be read, the commission declares it and "
         'one function reads it again from the job itself, from what the job is and never from a field, a '
         'name or a path that says it. The declared value is accepted only when it equals the derived one; '
         'nothing repairs a difference and nothing falls back to a default. A commission that names the '
         'wrong kind for its job then fails at the first point the job can be seen, instead of having its '
         'result read by the wrong reader. The same idea holds for a saved description of a run: every later '
         'reader resolves it again from its own saved facts and uses it only when it comes out unchanged.\n'
         'How the kind is read (derived_analysis_kind). The vocabulary is closed: pairwise, database_search, '
         'all_vs_all, database_build, masking. There is one recognizer for each job form, and the one '
         'function runs them all. A recognizer answers None when the job is not of its form, and raises when '
         'the job is of its form but malformed (its own validator refuses it), so a half-formed job is never '
         "taken for 'no kind'. Exactly one must answer: none raises "
         "'analysis_kind_not_derivable:no_blast_job_of_a_known_form', two raise "
         "'...the_job_is_of_more_than_one_form', and a recognizer's own refusal comes back under "
         "'analysis_kind_not_derivable:' with its reason, so the caller sees one family of errors. The "
         'forms: pairwise is the pairwise job, or a native job whose mode is pairwise and that names no '
         'database operand; database_search is a native job whose mode is database (the standard-database '
         'family must also have exactly one database operand and a query that is a sequence or a profile '
         "matrix; the other database family is recognized by its mode alone) or the public service's job, "
         'recognized by its exact set of four fields; all_vs_all is the all-vs-all job; database_build and '
         "masking are preparation plans, and their kind is read from the program the plan's first step runs "
         "(makeblastdb; dustmasker or segmasker), never from the plan's own kind field, because that field "
         'is exactly what is being checked.\n'
         'Where it is checked, and the adjustment for a tool of one kind. checked_analysis_kind(declared, '
         "job) refuses a declared value outside the vocabulary ('analysis_kind_not_declared_or_unknown') and "
         "one that differs from the derived kind ('analysis_kind_conflict:declared:...:derived:...'), and "
         'returns the derived kind. A preparation is checked at every step where the plan changes hands: '
         'compile_preparation derives the kind from the plan it has just built; validate_plan does the same '
         'for a plan read back (version, kind in the vocabulary, kind equal to the one its steps give; it '
         'does not check that the plan holds no other fields, and a plan with no steps or an unknown first '
         "program raises the kind function's own error); the run checks it again when staging the job and, "
         'for a local run, with checked_analysis_kind on the compiled plan; and when the result is taken in, '
         "acquire_prepared_data reads the plan from the handoff row's own staged inputs, what was actually "
         'launched and not what a commission claims, and compares its kind with the kind declared. The '
         "receipt reader then reads the result by the plan's kind (a database: its inventory and the native "
         "summary's counts; a mask: its output), which it can do because the kind has been shown to be what "
         'the steps run. The adjustment: a tool that only ever does one kind passes the constant of its kind '
         "instead of a commission's value (the pairwise comparison passes PAIRWISE on the request it built, "
         "before the request is stored or run), so the tool's kind is a fact of the tool and its own request "
         "is proven to be of it. Use the commission's value where an Episode chooses the work and the kind "
         'decides the route; use the constant where the route is fixed by the tool. In this library the kind '
         'function is called only on preparation plans (by the preparation form and the preparation run) and '
         'by the pairwise tool; nothing yet checks a declared database_search or all_vs_all kind, though the '
         "all-vs-all job's own form states its kind is derived the same way.\n"
         "The saved description of a run, and how strict each reader is. A search's program context (seven "
         'fields: the program run, the program the report names, the mode, the query and reference kinds, '
         'the version text and the geometry) is resolved by resolve_blast_program_context where the report '
         'is read, saved with the search, and resolved again by each reader, which removes geometry_program, '
         "resolves the other six and compares. Where the report is read, the invocation's four facts are "
         'resolved at the entry and a contradiction there refuses the whole collection before any report is '
         'read; a report whose own program or version contradicts them does not stop the reading: the reason '
         "is recorded as an issue at the report's pointer and the context is kept with its geometry None, so "
         'the record says plainly that the geometry could not be established. The readers differ in '
         'strictness, and the strictness follows what the step needs. A step that only places coordinates '
         'needs only the geometry and takes it from the four facts with no reported program. The pairwise '
         "results reader grades one pair: a difference raises 'blast_pairwise_program_context_conflict', a "
         "geometry of None raises 'blast_pairwise_geometry_unresolved', and it also requires pairwise mode, "
         "a sequence query and reference, the normalized search's program to be the program run and the "
         "report's own program to be the reported program, and then takes the query and reference molecules "
         "from the units of the geometry. The metadata linker builds the expected context from the job's "
         "program and query kind and the report's own program and version, and treats a difference, or a "
         "geometry that is not the job's program, as an incompatible relation. The archive calculators tell "
         'a context that is missing a fact (no reported program or no geometry: unresolved, the data '
         'unavailable) from one that contradicts itself (a different result or a refusal by the resolver: a '
         'conflict, the data invalid), so a report that never named its program is unavailable, not invalid. '
         'The sequence-database calculators treat a difference or a missing geometry as unresolved and a '
         "refusal as incompatible, keeping the resolver's reason as an issue, and also require a program of "
         'their own and a sequence reference. Both calculators also compare the saved context with the '
         "normalized search's program and version and with the report's own program and version, so the "
         'context is tied to the report it came from as well as to itself.\n'
         'Fixed numbers: none is a threshold. The five kinds are the closed vocabulary that a commission '
         'declares and the recognizers derive (the receipt reader is keyed on the two preparation kinds); '
         "the first step of a plan, the service job's four fields and the context's seven fields are the "
         'shapes of those forms. No decision of an Episode turns on them: a commission that names no kind or '
         'an unknown one is refused, not guessed. All of it is plain code over the job, with no model call.',
 'shows': 'from function_library.forms.blast_analysis_kind import checked_analysis_kind, '
          'derived_analysis_kind\n'
          'from function_library.forms.blast_program_context import resolve_blast_program_context\n'
          '\n'
          "service_job = {'program': 'blastp', 'database': 'nr', 'hitlist_size': 10, 'query_file': "
          "'query.fa'}\n"
          "assert derived_analysis_kind(service_job) == 'database_search'\n"
          "plan = {'version': 'blast_preparation_job', 'kind': 'masking', 'steps': [{'argv': "
          "['/usr/bin/makeblastdb']}]}\n"
          "assert derived_analysis_kind(plan) == 'database_build'\n"
          'try:\n'
          "    checked_analysis_kind(plan['kind'], plan)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'analysis_kind_conflict:declared:masking:derived:database_build'\n"
          'try:\n'
          "    derived_analysis_kind({'version': 'blast_preparation_job', 'steps': []})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'analysis_kind_not_derivable:blast_preparation_plan_has_no_steps'\n"
          "saved = resolve_blast_program_context(execution_program='psiblast', reported_program='PSIBLAST',\n"
          "    scientific_mode='database', query_kind='msa', reference_kind='sequence', "
          "native_version='PSIBLAST 2.15.0+')\n"
          'assert resolve_blast_program_context(**{k: v for k, v in saved.items() if k != '
          "'geometry_program'}) == saved",
 'runs': 'python',
 'seen_in': (('forms/blast_analysis_kind.py',
              'derived_analysis_kind runs one recognizer for each job form and requires exactly one answer; '
              "_preparation_plan reads the kind from the first step's program, never from the plan's own "
              'field; checked_analysis_kind compares a declared kind with the derived one'),
             ('forms/blast_preparation_job.py',
              'compile_preparation derives the kind from the plan it has just built and refuses a '
              'difference; validate_plan is the same check for a plan read back, and does not refuse other '
              'fields'),
             ('forms/blast_program_context.py',
              'resolve_blast_program_context is what every reader calls on the six saved facts; its output '
              'equals its input plus the geometry, so a saved context can be resolved again and compared'),
             ('forms/blast_pairwise_job.py',
              'its validator is what the pairwise recognizer runs: a malformed pairwise job raises and is '
              "not 'of no kind'"),
             ('forms/blast_all_vs_all_job.py', 'its validator is what the all-vs-all recognizer runs'),
             ('jobs/blast_preparation_run.py',
              '_staged checks at staging, prepare_locally checks again with checked_analysis_kind, and '
              'acquire_prepared_data checks the plan held in the handoff row against the kind declared'),
             ('readers/blast_preparation_receipt.py',
              "evaluate reads a receipt one way for database_build and another for masking, by the plan's "
              'kind: the reading the declared kind decides'),
             ('tools/pairwise_blast_comparison.py',
              'the adjustment for a tool of one kind: it passes PAIRWISE on the request it built, before '
              'storing and running it'),
             ('tools/blast_report_collection.py',
              "_contract resolves the invocation's four facts at the entry; _program_context resolves each "
              "report's context and records a refusal as an issue with the geometry None, and a report "
              'program or version that is not a non-empty text is recorded the same way with that field set '
              "to None; the geometry is also set to None where the report's search target is malformed or "
              'contradicts the mode; _bind_query takes only the geometry'),
             ('tools/blast_pairwise_results.py',
              '_validate resolves the saved context again, requires equality, a geometry, pairwise mode and '
              "sequence query and reference, the normalized search's program and the native report's "
              'program; the molecules are then read from PROGRAM_UNITS of the geometry'),
             ('readers/*_native_blast_standard_database_metadata.py',
              'the linker builds the expected context from the job and the report and marks a difference, or '
              "a geometry that is not the job's program, as incompatible; a saved query binding whose "
              "search's context differs in the same way is refused"),
             ('calculations/*_blast_vdb_calculators.py',
              'a missing reported program or geometry is unresolved (unavailable); a difference or a refusal '
              'is a conflict (invalid); the context is also compared with the normalized search and the '
              'report'),
             ('calculations/*_blast_sequence_database.py',
              'a difference or a missing geometry is unresolved; a refusal is incompatible with the '
              "resolver's reason kept; also its own programs and a sequence reference only")),
 'leads_to': (('forms/lessons/blast_program_context/resolve_blast_program_context/the_program_run_the_program_reported_and_the_geometry_come_from_one_closed_table_of_what_each_program_takes_and_reports_in.py',
               'what the context that every reader resolves again holds, and the table it is checked '
               'against'),
              ('readers/lessons/blast_preparation_receipt/evaluate/judge_a_job_run_elsewhere_from_its_receipt_counts_equal_the_input_and_every_file_is_there.py',
               'how the result is read once its kind is established'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'the step that reads the kind again from what was launched when the result is taken in'),
              ('forms/lessons/native_blast_contracts/compile_native_blast_job/the_command_is_compiled_from_the_job_and_a_request_must_equal_its_own_compilation.py',
               'the same equality for the command itself: a request is accepted only when it equals its own '
               'compilation'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/calculate_blast_sequence_database_components/a_saved_database_search_is_worked_out_again_from_its_sheet_alone_in_stages_and_a_stage_that_cannot_go_on_leaves_a_coded_issue_and_a_status_never_a_guess.py',
               'a reader for which the context resolved again is one of several agreements a saved search '
               'must show'))}
