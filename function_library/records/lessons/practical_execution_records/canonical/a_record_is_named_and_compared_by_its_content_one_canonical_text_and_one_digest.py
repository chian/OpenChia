LESSON = {'topic': 'A record is named and compared by its content: one canonical text, one digest',
 'use_when': 'records that are written once and read back later, by another process or after a crash, and '
             'must be compared, named or bound to one another without trusting key order, spelling or '
             "anyone's say that two are the same",
 'files': ('task.py', 'credit.py'),
 'with': ('digest',),
 'says': 'canonical(value) is the one text a record has: JSON with keys sorted, no spaces, non-ASCII '
         'characters kept as they are, and no value JSON cannot hold (not-a-number and infinities raise '
         'ValueError rather than being written). digest(value) is the sha256 of that text, as 64 lowercase '
         'hexadecimal digits. Two records that mean the same have the same text and the same digest whatever '
         'order their keys came in, and one that differs in any value differs in both. The closed-form '
         'checks of this module also read every record through the same canonical form (a tuple becomes a '
         'list, a mapping a plain object), so a record that cannot be written as plain JSON is refused as an '
         'invalid record at the check rather than found later.\n'
         '\n'
         "Where it is used, so that it reads as a path: the assignment's digest is carried by every intent, "
         'receipt and completion proof, so a record names exactly the assignment it was made under; the '
         "requested job's digest is carried by the job facts and checked against the assignment's job; a "
         "recorded command carries the digest of its own command, directory and environment; a receipt's "
         'file is named by its digest, and a completion proof names the digest of the receipt that ends the '
         'work. The state of a job and the check of supplied judgments compare records by their canonical '
         'texts. Because a digest is only a name for the content, a record read back is compared with the '
         'digest it was written under, and one that was changed in between no longer has that name.\n'
         '\n'
         'Fixed numbers. sha256 and its 64 digits are the form of a digest; no decision of an Episode turns '
         'on them.',
 'shows': 'from function_library.records.practical_execution_records import canonical, digest\n'
          'assert canonical({\'b\': 1, \'a\': [1, 2]}) == \'{"a":[1,2],"b":1}\'\n'
          "assert digest({'b': 1, 'a': 2}) == digest({'a': 2, 'b': 1}) and len(digest({})) == 64\n"
          "assert digest({'a': 2}) != digest({'a': 3})\n"
          'try:\n'
          "    canonical({'a': float('nan')})\n"
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a value JSON cannot hold is refused')\n",
 'runs': 'python',
 'seen_in': (('jobs/practical_execution_state.py',
              "an intent's file name holds its ordinal and digest, a receipt's file name is its digest; a "
              'read-back record must equal its canonical text'),
             ('records/practical_execution_records.py',
              'validate_completion_proof names the assignment and the receipt by digest; '
              'terminal_job_matches compares digests of command, assignment and requested job')),
 'leads_to': (('records/lessons/practical_execution_records/assess_validations/a_commissioned_job_is_judged_by_code_from_what_each_action_left_against_the_facts_its_assignment_names.py',
               'the path of one commissioned action whose assignment, receipts and completion proof are '
               'named and compared by these digests'),
              ('records/lessons/native_record_identity/native_record_digest/a_record_is_named_by_the_digest_of_one_fixed_json_text_so_the_same_content_is_the_same_name_and_keeping_it_again_changes_nothing.py',
               'the other copies of naming by content and how they differ: how strictly they take a value, '
               'how much of the digest they keep and how they write non-ASCII text'))}
