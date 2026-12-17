LESSON = {'topic': 'A form that checks supplied facts in two steps, a closed shape and then the agreement of the '
          "record's own parts, and refuses with one stable code",
 'use_when': 'building the form of what an outside program did and produced (an operation asked for, a file '
             'it wrote, how the run ended, a sequence extracted, a database described), where the form must '
             'judge only what is handed to it and never read a file, start a run, or check a digest against '
             'bytes',
 'files': ('task.py', 'goal.py'),
 'with': ('validate_blast_utility_operation',),
 'says': 'validate_blast_utility_record(kind, value) takes the name of one record kind and a value and gives '
         'back a detached JSON copy that has passed two steps, in this order. First the closed schema of '
         'that kind (SCHEMAS[kind]): every key named, none extra, enumerations spelled out, a digest exactly '
         '64 lowercase hex characters, line numbers from 1. Then the relationships the schema cannot say: an '
         "output must have the direction 'output', a returncode may only be present if the run started, a "
         "run that ended 'succeeded' must have started, returned 0 and closed its writer, a failure that "
         'names a line must name the file it is in, a database kind must agree with its molecule. The copy '
         "is made first, so the caller's own value is never touched. A refusal is always a ContractError "
         "whose text is 'blast_utility_' and one stable code (blast_utility_native_outcome, "
         'blast_utility_schema_invalid, blast_utility_unknown_record_kind ...), and the first fault found is '
         'the one reported; a value that is not finite JSON (a cycle, a number that is not finite, any type '
         'but text, number, boolean, null, list and object with text keys) is refused as '
         'blast_utility_finite_json_required.\n'
         '\n'
         'What the form does not do is part of the design: no validator reads an artifact, launches work, '
         'authenticates a digest against bytes, or chooses an additional check. It judges only the facts '
         'supplied to it. Whoever has the bytes checks them and records that check as an observation of its '
         'own (see the tools that read the native output, which compare size and digest and record a '
         "'custody' observation); whoever reads a file reports what it saw.\n"
         '\n'
         'The check is deterministic and refuses whole: a record is either accepted as it stands or refused '
         'with a code that says what to fix, and nothing is repaired on the way, so the filling of the '
         'record is corrected from the code and does not iterate. Use this two-step form where a result will '
         'later be read by code that trusts it (the tools and readers named below call it on their input '
         'before using a field).\n'
         '\n'
         "Fixed values are the form's closed vocabularies: the 64-character digest, line numbers counted "
         'from 1, the enumerations of roles, native formats and stages. None of them takes a decision from '
         'an Episode that knows the case; they say what a record of this kind is.',
 'shows': 'from function_library.forms.sequence_homology_evidence_blast_utility_contracts import '
          'validate_blast_utility_record\n'
          '\n'
          "ended = {'started': True, 'returncode': 0, 'state': 'succeeded', 'writer_closed': True, "
          "'inventory_complete': True}\n"
          "assert validate_blast_utility_record('NativeOutcome', ended) == ended\n"
          'try:\n'
          "    validate_blast_utility_record('NativeOutcome', {**ended, 'returncode': None})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_utility_native_outcome'\n"
          'try:\n'
          "    validate_blast_utility_record('NativeOutcome', {**ended, 'extra': 1})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_utility_schema_invalid'",
 'runs': 'python',
 'seen_in': (('tools/sequence_homology_evidence_blast_database_extraction.py',
              '_reader_context validates the occurrence, operation, binding and outcome it is handed before '
              'reading; the finished record is validated again before it is returned'),
             ('tools/makeblastdb_artifacts.py',
              'the same validation around the record of a database that was built'),
             ('readers/sequence_homology_evidence_blast_utility_result_views.py',
              'every view validates the result and the operation first and copies values out of the '
              'validated copy')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/what_a_program_got_wrong_is_written_into_the_record_and_never_raised.py',
               'what the result carries instead of an exception when the outside program itself fails'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_claim_that_a_set_is_complete_or_a_check_passed_must_carry_the_evidence_it_rests_on.py',
               'the relationships that stop a record claiming more than it holds'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'the two steps across the whole family of forms: what must agree, what is worked out again '
               "with the producer's own function, and how each member finds its record and names its "
               'refusal'))}
