LESSON = {'topic': 'A request that carries the command beside the declared job, and joins a union of kinds of job',
 'use_when': 'an assignment may ask for one of several kinds of run (a plain command, or a declared job of a '
             "named program family), and each kind's shape must be one branch the assignment's schema can "
             'choose among',
 'files': ('task.py', 'goal.py', 'messages/msg_to_child.py'),
 'says': 'preparation_requested_job_schema(program, mode) wraps the declared job (preparation_job_schema) in '
         'a closed object with three fields: argv (at least one non-empty text with no null byte and no line '
         'break), environment (the same closed variable names as in the job), and native_hmmer_preparation '
         '(the declared job). So a request of this kind carries the command in argv and, beside it, the '
         'declared job it was compiled from; the schema checks the shape of each and not that the argv is '
         'the compilation of the job, which the checks that relate fields perform after it. The constant '
         'NATIVE_HMMER_PREPARATION_REQUESTED_JOB_SCHEMA is this schema with no program or mode given: its '
         'job field is an anyOf over every program and mode pair, and the records module puts it as one '
         'branch in the anyOf REQUESTED_JOB_SCHEMA, next to the plain argv-and-environment form and the '
         "other native program families, so an assignment's requested job may be any one of them.\n"
         '\n'
         'The design for another family of outside programs: give each family its own closed branch whose '
         'key names the family, make the schema a function of the program and mode so a narrower request can '
         'be written when they are known, and register the unfiltered constant in the one union. The numbers '
         "are the shape's own (at least one argv item); they take no decision from an Episode.",
 'shows': 'from jsonschema import Draft202012Validator\n'
          'from function_library.forms.native_hmmer_preparation_job_schema import (\n'
          '    NATIVE_HMMER_PREPARATION_REQUESTED_JOB_SCHEMA, preparation_requested_job_schema)\n'
          '\n'
          "narrow = preparation_requested_job_schema('hmmstat', 'summary')\n"
          "assert narrow['required'] == ['argv', 'environment', 'native_hmmer_preparation']\n"
          "assert narrow['properties']['native_hmmer_preparation']['properties']['program'] == {'const': "
          "'hmmstat'}\n"
          'assert '
          "len(NATIVE_HMMER_PREPARATION_REQUESTED_JOB_SCHEMA['properties']['native_hmmer_preparation']['anyOf']) "
          '> 1\n'
          "assert not Draft202012Validator(narrow).is_valid({'argv': [], 'environment': {}, "
          "'native_hmmer_preparation': {}})",
 'runs': 'python',
 'seen_in': (('records/practical_execution_records.py',
              'REQUESTED_JOB_SCHEMA: the constant is one branch of the anyOf of requested jobs, beside the '
              'generic argv form and the native families'),
             ('forms/native_hmmer_preparation_contracts.py',
              'JOB_VERSION and the program-mode table the job inside the request is built from')),
 'leads_to': (('forms/lessons/bvbrc_data_schema/schema/one_description_gives_the_schema_a_model_fills_and_the_validator_cut_to_what_is_asked.py',
               "how the declared job's schema is written from the tables by program and mode, cut to one "
               'pair or an anyOf of every pair that fits, with a field only where a program reads it'),)}
