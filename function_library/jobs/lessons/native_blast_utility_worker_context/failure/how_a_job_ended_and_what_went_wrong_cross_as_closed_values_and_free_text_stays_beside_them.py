LESSON = {'topic': 'How an outside job ended and what went wrong in it cross to the reader as closed values: a state '
          'from a closed list, failure rows of a code, a stage and a place from fixed lists, refusals that '
          'are codes, and free text kept beside the rows, never in them',
 'use_when': 'an outside job can fail in many places, and the Episode that reads it decides what to do next '
             'among known cases, so it must be told how the job ended and where and why it failed in a form '
             'it can count, compare and act on, without reading text written for a person',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'with': ('unique_failures', 'diagnostic'),
 'says': 'The point: what crosses from a job to its reader is controlled data. How the job ended is one word '
         'of a closed list; each failure is a row whose every field is drawn from a fixed list or names a '
         'place in the record; a check that refuses says which rule broke by a short code; and the free text '
         'of an exception is kept apart from the rows, so rows can be counted, compared and stripped of '
         'repeats by value, and the message is never part of what is compared.\n'
         '\n'
         "How the job ended (qualified_utility_context): 'succeeded' when it started, returned 0 and its "
         "writer closed; 'failed' when it returned nonzero, or did not start and recorded failures; "
         "'unknown' otherwise, and also for an isolated run not started that recorded the wrapper's status "
         'as unavailable and no setup, exec or launcher failure. The closed record of the outcome also '
         "allows 'incomplete', which this function never gives. Unknown is kept apart from failed: a job cut "
         'short, or whose end cannot be read, is not claimed to have failed.\n'
         '\n'
         'The same idea is built twice, for two kinds of job.\n'
         '- Sequence-database utilities (the context their grading is planned from). failure(stage, code, '
         'occurrence_id=None, native_returncode=None) builds a row through the shared closed validator of '
         'the records: the stage one of request, input, native, capture, parse, association, validation and '
         'projection; the code one of the fixed FAILURE_CODES; the place an occurrence id (a file the '
         "context lists); the record also has a record key and a line number for a parser's row, which "
         'failure() leaves empty. The row holds itself consistent: a nonzero-exit row must carry a nonzero '
         'return code, a start failure none, a line number needs an occurrence. unique_failures(rows) checks '
         'each row and keeps the first of equal rows, in order. diagnostic(error) is the other side: the '
         "exception's type name and message as plain text, for a caller to keep beside the rows. The "
         'producer that seals the job records many specific failures (the folding table holds twenty-nine '
         'codes, the six of the isolated run among them); qualified_utility_context folds them by one table '
         'into the short closed list: every identity mismatch of software, input, database or runtime file '
         'becomes input_identity_mismatch; a program that could not be executed, a command not available, a '
         'wrapper that could not set up or exec becomes native_start_failed; and so on. A row is tied to a '
         'file only when exactly one captured selected file matches its input key, database key or output '
         'path, never guessed among several; the return code is carried only on the nonzero-exit row; '
         'capture failures are mapped by their code and the direction of the file; an incomplete inventory '
         'adds its own row; and a failed job with no start or exit failure gets one. validate_context later '
         'requires every row to name an occurrence that exists and to carry a return code only when it '
         "equals the outcome's.\n"
         '- Supplied-measurement jobs (fluorescence_execution_common). validate_failure(value) accepts a row '
         'of exactly code, stage, input_index and role: the code one of FAILURE_CODES (input and capture '
         'files unavailable or not matching their digests, a manifest missing or in conflict, a batch '
         'unavailable or invalid, an original execution or software that does not match, the process that '
         'runs the calculation exiting nonzero, running out of a resource, leaving no output or a malformed '
         'one or not matching its execution, a saved sheet that is incompatible, a projection that breaks '
         'its contract, a preparation unavailable, incompatible or failed); the stage one of input, capture, '
         'authority, the stage of the process that runs the calculation, and projection. The code and the '
         'stage are checked separately: any listed code is accepted with any listed stage. The place is the '
         'role (a named record of the job such as manifest, sheet or diagnostics, or an item of a collection '
         'written kind:index, such as event_input:3) and input_index, and a role written kind:index must '
         'carry the same index in input_index, so the two ways of naming the place cannot disagree. There is '
         'no detail field at all. closed(value, keys) requires a plain dict with exactly the keys named (a '
         'subclass of dict is refused), and require(condition, code) is how every check of these contracts '
         'refuses: a ValueError whose text is a short code naming the rule, never a sentence. Use the pair '
         'for every validator of a form: closed first, then a require for each rule. closed gives '
         'invalid_fluorescence_contract for any wrong shape and the checks after it give the code of their '
         'rule; validate_failure gives one code, invalid_fluorescence_failure, for every rule of the row, '
         "while the forms' checks mostly give each rule its own. The capture's check requires each "
         'input_index to lie inside the collection its role names and no row twice; the result requires its '
         'rows unique; and the view that hands the parent its facts checks the failure facts with '
         'validate_failure. The code list is written twice, as this tuple and as the enum of the schema the '
         "parent's return form shows, and a new kind of failure must be added to both before it can travel.\n"
         '\n'
         "What differs and when a designer wants which. The utility form folds: its producer's codes are "
         'many and specific, and the reader is given a few, with the place a reference into the record of '
         "what was captured and the return code on the exit row; take it when the producer's own vocabulary "
         "is larger than the reader's decision needs, or the failure is about one captured file. The "
         "fluorescence form folds nothing: the rows are checked in the reader's vocabulary wherever they are "
         "kept, and the place is an input's index in the job's own lists; take it when a failure is "
         'naturally about the n-th input of the job. In both a code or a stage outside its list is refused, '
         'the refusal itself being a code (blast_utility_schema_invalid; invalid_fluorescence_failure, or '
         'invalid_fluorescence_contract for a row with other keys), and so is every other refusal of these '
         'files (ContractError with a code prefixed by the kind of job; ValueError with the code).\n'
         '\n'
         'The grading processes of captured search output use a looser form of the same idea: the manifest '
         'they return holds only the distinct (stage, code, record key) triples, and the details stay on '
         'disk in diagnostics.json beside it; their codes are the names their own checks raise, not one '
         'fixed list.\n'
         '\n'
         'Fixed numbers: none. The folding table and the code lists are classification code; no decision of '
         'an Episode turns on them.',
 'seen_in': (('jobs/native_blast_utility_*context.py',
              'failure, unique_failures and diagnostic; the state and the folding table in '
              '_qualified_utility_context; validate_context: every row names an occurrence that exists and a '
              "return code only equal to the outcome's"),
             ('forms/sequence_homology_evidence_blast_utility_contracts.py',
              'FAILURE_CODES and the closed records UtilityFailure and NativeOutcome, with the rules that '
              'keep a row and a state consistent'),
             ('jobs/native_blast_vdb_utility_execution.py',
              'OFFLINE_FAILURE_CODES: the six failures of an isolated run that the table folds'),
             ('forms/native_blast_utility_contracts.py',
              'producer_failure: the specific failure rows the sealed record holds before they are folded'),
             ('jobs/fluorescence_execution_common.py',
              'closed, require, FAILURE_CODES, FAILURE_STAGES and validate_failure'),
             ('forms/native_fluorescence_contracts.py',
              '_failures: every row checked, its input_index inside the collection its role names, no row '
              'twice; closed and one require for each rule throughout'),
             ('forms/fluorescence_result_contracts.py',
              "FAILURE_SCHEMA: the enum the parent's return form shows; the result's failures checked and "
              'required unique'),
             ('readers/fluorescence_return_views.py',
              'validate_fluorescence_fact_values: the failure facts checked with validate_failure before '
              'they are returned'),
             ('jobs/native_*_result_*.py',
              'the looser form: (stage, code, record key) triples in the manifest, details in '
              'diagnostics.json')),
 'shows': 'from function_library.jobs.fluorescence_execution_common import closed, require, '
          'validate_failure\n'
          '\n'
          "place = {'code': 'input_file_unavailable', 'stage': 'input', 'input_index': 2, 'role': "
          "'event_input:2'}\n"
          'assert validate_failure(place) == place\n'
          'try:\n'
          "    validate_failure({**place, 'input_index': 3})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'invalid_fluorescence_failure'\n"
          'try:\n'
          "    closed({'a': 1}, 'a b')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'invalid_fluorescence_contract'\n"
          'try:\n'
          "    require(1 > 2, 'one_is_not_more_than_two')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'one_is_not_more_than_two'",
 'runs': 'python',
 'leads_to': (('jobs/lessons/native_blast_vdb_utility_execution/run_vdb_offline_once/an_isolated_run_sees_only_the_files_selected_and_the_programs_outcome_is_claimed_only_where_the_wrapper_confirms_it.py',
               'where the six offline failures, and the unknown end of an isolated run, come from'),
              ('forms/lessons/native_blast_masking_contracts/validate_original_bundle/the_sealed_record_of_an_attempt_is_accepted_only_against_the_plan_held_outside_it_and_every_absence_carries_its_failure.py',
               'the specific failure rows the sealed record holds, each backed by what shows it happened, '
               'before they are folded'),
              ('jobs/lessons/fluorescence_execution_common/same/records_are_compared_and_fingerprinted_by_one_byte_form.py',
               'the one byte form by which rows are compared and stripped of repeats'),
              ('readers/lessons/fluorescence_return_views/fluorescence_fact_sources/a_kind_of_recorded_fact_is_registered_once_beside_the_code_that_makes_it_and_a_parent_binds_a_field_to_it_with_exactly_that_schema.py',
               'how the failure facts reach the parent, checked again on the way'))}
