LESSON = {'topic': 'A report of a file captured from a finished job holds the exact stream, states in fixed fields '
          "what that stream does not prove, and keeps the job, each file and the report's own making in "
          'three separate places',
 'use_when': 'defining what an Episode is handed back about files a job, a command or a run left behind, '
             'where the bytes read are real but nothing shows which execution wrote them, whether the writer '
             'had finished, or whether the file was read as one consistent version; and where the job may '
             'have failed, some files may be missing and the collecting itself may break, and a reader must '
             'tell these apart',
 'files': ('messages/final_to_parent.py', 'task.py'),
 'says': 'Point. What was read from a file is exact: a stream that was kept has a byte identity. What those '
         "bytes are evidence of is not: the path, the job having ended and pinning the file's inode do not "
         'show which execution produced the file, nor that it was read as one atomic version. So the report '
         'carries its limits as data. Every outcome must hold four provenance fields, each a constant of the '
         "schema (ORIGIN): content_location 'current_resource_filesystem', attempt_output_version "
         "'unverified', read_consistency 'pinned_regular_file_stream_not_atomic_snapshot', writer_closure "
         "'not_established'. A report with any other value is refused, so no producer can write a stronger "
         'claim, and a parent or a grader reading the report cannot take the file for more than it is. Use '
         'this where a receiver would otherwise treat a file found at the expected path after a job ended as '
         "that job's output.\n"
         '\n'
         'Three places, three failures. The outcome states apart what the job did, what became of each file, '
         "and whether the report itself could be made. 'job' holds the job's state, its return code (an "
         "integer or null) and a failure code (a text or null). Each entry of 'files' holds one file: its "
         'path, its format, a reference in the source namespace or null, its availability, which is one of '
         "exactly 'retained', 'unavailable' and 'not_acquired', its size (an integer of at least zero, or "
         "null) and its own failure. The outcome's own 'failure' is the failure of the collecting as a "
         'whole. Both failures are the same closed object holding one non-empty code, or null. So a job that '
         'exited with an error and left every file retained, a job that succeeded with one file unavailable, '
         'and a collecting that broke before it looked at anything are three different reports, and none is '
         "squeezed into another's field.\n"
         '\n'
         "One shape for two operations. 'operation' is 'execution.results.collect' or "
         "'execution.results.status', and 'version' is the constant 'execution_file_source_outcome'; the "
         'report has one form for both and says which it is. Every field of every object is required and no '
         'unnamed field is allowed, so what does not apply is stated as null and never left out.\n'
         '\n'
         'How a parent asks for it. OUTCOMES_SCHEMA is a list of outcomes tagged with the source '
         "'execution_file_capture_outcomes'. A field of a parent's requested form bound to that source must "
         'be a whole top-level field and must carry exactly OUTCOMES_SCHEMA; anything else is refused when '
         'the form is checked. So the limits travel with the report unchanged: a parent cannot ask for a '
         'looser version of it.\n'
         '\n'
         'Fixed numbers: the minimum of one character on a path, a format, a state and a code, and the '
         'minimum of zero on a size, are limits of the data; the two operations and three availabilities are '
         'the closed vocabulary of the form. None takes a decision from an Episode.',
 'shows': 'from function_library.forms.evolutionary_history_evidence_execution_contracts import checked\n'
          'from function_library.records.local_file_capture_results import OUTCOME_SCHEMA, ORIGIN\n'
          '\n'
          "outcome = {'version': 'execution_file_source_outcome', 'operation': 'execution.results.collect',\n"
          "    'job': {'state': 'failed', 'returncode': 1, 'failure_code': 'nonzero_exit'},\n"
          "    'files': [{'path': 'out.txt', 'format': 'text', 'source_ref': None, 'availability': "
          "'not_acquired',\n"
          "        'size_bytes': None, 'failure': {'code': 'missing'}}],\n"
          "    'provenance': dict(ORIGIN), 'failure': None}\n"
          "assert checked(outcome, OUTCOME_SCHEMA, 'bad')['files'][0]['availability'] == 'not_acquired'\n"
          "outcome['provenance']['writer_closure'] = 'established'\n"
          'try:\n'
          "    checked(outcome, OUTCOME_SCHEMA, 'bad')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'bad'\n"
          'else:\n'
          "    raise AssertionError('a stronger provenance was accepted')",
 'runs': 'python',
 'seen_in': (('records/local_file_capture_results.py',
              "ORIGIN holds the four provenance constants; OUTCOME_SCHEMA keeps 'job', each entry of 'files' "
              "and the outcome's own 'failure' apart; OUTCOMES_SCHEMA is the list a parent asks for, tagged "
              'with its source'),
             ('forms/evolutionary_history_evidence_execution_contracts.py',
              'obj builds every object of the schema closed (every field named and required, none extra); '
              'checked applies a schema and refuses with one code'),
             ('forms/evolutionary_history_evidence_communication.py',
              "a requested field bound to the source 'execution_file_capture_outcomes' must be a whole "
              'top-level field equal to OUTCOMES_SCHEMA')),
 'leads_to': (('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'the closed form this schema is built from and checked on, and what its copies adjust'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               "how a source's schema becomes a field a parent can ask for by name and must carry exactly, "
               'so the parent cannot ask for a looser report'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'the same device in a returned row: constants of the form state what a value does not '
               'establish, so none can be dropped on the way up'))}
