LESSON = {'topic': 'How to check a closed record: copy it through canonical JSON, demand exactly the named fields, '
          'one error code for the whole kind',
 'use_when': 'writing the check of a record that crosses between Episodes or is saved and read back, where a '
             'record of the wrong shape must be refused at once and in one recognisable way, and the '
             "caller's own object must stay untouched",
 'files': ('messages/read_from_parent.py',),
 'says': 'Every validator of this file is built from the same four small steps, and a designer writing a new '
         'record check builds it the same way. (1) The value is first passed through its canonical JSON text '
         "and read back: what comes out is plain finite JSON detached from the caller's object, and a value "
         'that cannot be written as JSON (a set, a number that is not finite, a key that is not text) is '
         'refused here with its own code, sequence_homology_evidence_json_invalid, not the code of the '
         'record kind; a tuple comes back as a list. (2) The field set must be exactly the one named, with '
         'none missing and none extra. (3) A version tag is compared with the one the record kind has, so a '
         'record of another kind with the same fields is not taken for this one (the selection and its '
         "parent view carry different tags, and each check refuses the other's). (4) Each field is then "
         'checked for its own form (non-blank text, a 64-character hex digest, an option id that fits its '
         'slot), and every failure raises ValueError with the code of the kind, not a different message for '
         'each field.\n'
         '\n'
         'The checker returns the detached copy, so the caller uses what was checked and not the original '
         'that was passed. The checker refuses; it does not repair, fill in or guess.\n'
         '\n'
         'A record whose own fields are malformed is refused with the one code of its kind. A check that '
         "calls another check passes that check's code on (a selection with a bad option reference raises "
         'the option reference code, a revision origin with a bad invocation reference raises '
         'scientific_invocation_reference_invalid), and the tool rows of a selection have their own codes. '
         "The module's docstring states the limits of these records: they identify information a parent "
         "selected; they bring in no reference to evidence of the store and decide neither a child's action "
         'nor its credit.',
 'shows': 'from function_library.records.construction_records import validate_revision_origin, '
          'REVISION_ORIGIN_VERSION\n'
          '\n'
          'good = {"version": REVISION_ORIGIN_VERSION, "parent_invocation_ref": "scientific_invocation_" + '
          '"0" * 24,\n'
          '        "preparation_operation_ref": "operation_" + "1" * 24}\n'
          'copy = validate_revision_origin(good)\n'
          'assert copy == good and copy is not good\n'
          'for bad in ({**good, "extra": 1}, {k: v for k, v in good.items() if k != "version"}, {**good, '
          '"version": "other"}):\n'
          '    try:\n'
          '        validate_revision_origin(bad)\n'
          '    except ValueError as error:\n'
          '        assert "revision_origin_invalid" in str(error)\n'
          '    else:\n'
          '        raise AssertionError',
 'runs': 'python',
 'seen_in': (('instructions/sequence_homology_evidence_evidence_axis_instructions.py',
              'builds its own record check from the same small checks (detached copy, exact fields, '
              'non-blank text, option id)'),
             ('records/option_records.py', 'the same checks, written again for the other axis')),
 'leads_to': (('records/lessons/construction_records/validate_selection/what_a_parent_chooses_for_a_child_is_one_closed_record_pinned_to_a_frozen_library.py',
               'the record built from these checks, and the second check no record check can make: that the '
               'frozen library holds exactly what a reference names'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               "the same closed check across the library's other forms, and when a designer takes a strict "
               'copy, exact integer types or a code naming the failing place instead'),
              ('instructions/lessons/experimental_activity_evidence_evidence_axis_instructions/instruction_view/from_a_frozen_library_to_the_heads_commission_and_the_task_text_of_its_axis.py',
               'a record check built from these same small checks, the published instruction record, which '
               'raises every failure again as one code with the first error kept as its cause, on the path '
               'from a frozen library to the text a model reads'))}
