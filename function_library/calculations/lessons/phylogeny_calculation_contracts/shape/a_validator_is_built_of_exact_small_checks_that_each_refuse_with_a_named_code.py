LESSON = {'topic': 'A validator is built of a few exact small checks, each of which refuses with a code that names '
          'what was wrong',
 'use_when': 'writing the checks that stand in front of a calculation or a stored sheet whose values come '
             "from other code: deciding how strict a type check is, how a record's keys are closed, how an "
             'index list, an identifier list or a content digest is checked, and what a refusal looks like',
 'files': ('messages/final_to_parent.py',),
 'says': 'Every check of the module is built from the same few pieces, so that a long check reads as a list '
         'of relations and each refusal says which one failed.\n'
         "- require(condition, code) raises ValueError('phylogeny_' + code) when the condition is false "
         '(fail does the raising). The code, not a sentence, is what the caller gets, and it names the '
         'relation that failed. Nothing is corrected or defaulted.\n'
         '- shape(value, keys, code) says the value is a real dict (not a subclass) whose keys are exactly '
         'the set given: none missing and none extra. A record is closed, so a field that is added later has '
         'to be added to the check.\n'
         '- The type checks use the exact type. integer takes a real int at or above a minimum (0 unless '
         'said), so a boolean is refused; number takes an int or a finite float, so not a boolean and not '
         'nan or infinity; text takes a real string, and empty only when allowed; each may take None when '
         'called nullable. A value that looks right but has the wrong type is refused.\n'
         '- sequence takes a list when the value is stored and a list or tuple when it is only being passed '
         '(a stored value must be a list); unique_indices adds that every entry is a whole number and none '
         'repeats; strings adds that every entry is a non-empty string and none repeats.\n'
         '- digest takes a string of exactly 64 lower-case hexadecimal characters, the form of a sha256 '
         'digest, and may be None when nullable.\n'
         '\n'
         'When to build it so: the values pass between pieces of code and a result is read later without the '
         'code that made it. Exact types are what stop True from counting as 1 and a string from standing '
         'for a number.\n'
         '\n'
         'Fixed numbers: 64 hexadecimal characters is the length of a sha256 digest; the minimum of an '
         'integer is 0 (the count or index of something) and callers raise it where the thing starts at 1; '
         'no Episode decision turns on them.',
 'with': ('fail', 'require', 'text', 'integer', 'number', 'sequence', 'unique_indices', 'strings', 'digest'),
 'shows': 'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          "c.shape({'a': 1}, {'a'})\n"
          'c.integer(3)\n'
          'c.number(2.5)\n'
          "c.digest('0' * 64)\n"
          "for bad in (lambda: c.integer(True), lambda: c.number(float('nan')), lambda: c.shape({'a': 1, "
          "'b': 2}, {'a'}),\n"
          "            lambda: c.digest('A' * 64), lambda: c.unique_indices([1, 1])):\n"
          '    try:\n'
          '        bad()\n'
          '    except ValueError as error:\n'
          "        assert str(error).startswith('phylogeny_')\n"
          '    else:\n'
          "        raise AssertionError('should refuse')",
 'runs': 'python',
 'seen_in': (('forms/protein_phylogeny_result_contracts.py',
              'validate_phylogeny_sheet and the other validators call these checks on the stored records, '
              'then the relations between them'),
             ('forms/protein_conservation_result_contracts.py',
              "bind_conservation_population and the value checks use the same pieces through the module's "
              'c')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'what to check after the shape and the types: the record against itself and against what '
               'produced it'),
              ('calculations/lessons/phylogeny_calculation_contracts/validate_literal_site_conservation_components/a_result_is_checked_against_its_one_convention_and_its_input_without_recounting_and_a_gap_is_named_from_a_closed_list.py',
               'a whole check built of these small pieces, which ties a result to its one convention and to '
               'the input it names'),
              ('acquisition/lessons/bvbrc_analysis_protocol/RPCValidationError/a_refusal_names_each_problem_by_a_stable_code_and_a_path_and_repeats_nothing_it_refused.py',
               'the other ways a refusal can name its problem: every problem gathered with its path before '
               'one refusal, or a finding recorded without refusing, and why the message is the code alone'))}
