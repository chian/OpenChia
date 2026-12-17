LESSON = {'topic': "The options an Episode gives an outside program are checked against one table of the program's "
          'own ranges, which also makes the schema the model is offered and the words of a refusal; a value '
          'is refused by field and range and never narrowed, and the request is passed on as given with what '
          'the program will do of its own accord said beside it',
 'use_when': 'letting an Episode or its model set options of an outside program (a size, a window, a seed, a '
             'cap, an on-only switch, a preset), offering those options to a model in a schema, telling a '
             'caller exactly which field is outside what the program takes before anything runs, and keeping '
             'a record of the run that tells what was asked from what the program did by itself',
 'files': ('task.py',),
 'says': 'The point. One table, PARAMETER_RANGES, holds each numeric option the read mapper is given with '
         'the smallest and largest value the program takes: k-mer 1 to 28, window 1 to 255, and 0 to '
         '2147483647 (NATIVE_INT_MAX, the largest signed 32-bit integer) for the cap on secondary alignments '
         'and for the seed. It is read in three places, so the three cannot drift apart: parameter_schema '
         "turns an entry into the integer field, with that minimum and maximum, that the mapping tool's "
         'schema offers the model; settings checks every numeric option given against it with '
         "native_integer; parameter_schema_failure recognises its names. PARAMETERS names each option's "
         'switch (-k, -w, -N, --seed) and PRESETS the six presets offered.\n'
         '\n'
         'A refusal names the field and the range, and nothing is narrowed. native_integer takes only a true '
         'int: a bool, a float or a text is refused as native_mapping_integer_required (with the type '
         'found), an int outside the range as native_mapping_integer_out_of_range (with the value); both '
         "details carry the field path, the minimum, the maximum and the name of the program's integer "
         'interface. The value is never clamped, rounded or replaced by a default. The thread count is not '
         'in the table: the configuration and the run check it with native_integer from 1 to '
         'NATIVE_INT_MAX.\n'
         '\n'
         'A failure the schema already found is explained, not checked again. When the tool call fails its '
         'schema, parameter_schema_failure takes that failure and answers only when the failing path, after '
         "an optional prefix, is exactly 'parameters' and a name of the table, the keyword that failed is "
         'minimum, maximum or type, and the field is an integer; it returns the same code and detail '
         'native_integer would give (minimum and maximum read from the schema that failed, plus the '
         'keyword), so a value refused by the schema and one refused by code arrive in one form. Anything '
         "else returns None and the caller keeps the schema's own feedback ('do not validate again'). The "
         "caller decides which tool's branch was in play, so a failure of another tool is never recast. "
         'Where an option has no schema, native_integer is called directly.\n'
         '\n'
         "The request is passed on as given and the program's own effects are said beside it (settings). "
         'settings refuses a preset outside PRESETS, a name outside the four numeric options and the two '
         'switches (secondary, homopolymer_compression), a switch that is not a bool, and '
         "homopolymer_compression=False: the program's -H can only be turned on, so a false could not turn "
         'off a compression a preset already enables and the run would differ from what was asked (the '
         "code's comment); the error names the field and the one allowed value, True. What it returns is the "
         "preset, the overrides exactly as given, a list of the program's own effects, and fixed statements "
         'of how the run is made: the base alignment written with its CIGAR and its long cs string, reads '
         'mapped unpaired, base qualities not used in mapping, and every option not named left to the '
         "installed program's own defaults for the preset, not set by the host. max_secondary=0 is passed on "
         'as 0, with secondary if it was given; the program treats -N0 as an alias that turns secondary '
         "output off and keeps the preset's internal count even when secondary output is asked for, so the "
         'effects list says so, and the schema field the model is offered for max_secondary says the same. '
         'With no such option the effects list is empty. The run builds the index switches (-k, -w, -H) and '
         'the mapping switches (-N, --seed, --secondary) from the overrides settings returns, and the '
         "overrides that shape the index are part of the cached index's name.\n"
         '\n'
         'When this design, and when the other. This one fits a handful of named options offered to a model '
         'as a schema: one table of ranges serves the schema, the check and the refusal, and a disclosed '
         "effect replaces any rewriting of the request. Where callers pass many options as the program's own "
         'tokens, the pairwise search and the profile tools check them instead against a table of flags with '
         'a kind for each value, per program (see where this leads). In all three the record keeps the '
         'options as they were asked: the pairwise search rebuilds its effective options from the saved '
         'request with _invocation (the requested hit and segment limits read from the tokens, and whether '
         'the run completed from its return code and failures), and the profile tools record the selected '
         'options and how the query was built.\n'
         '\n'
         "Fixed numbers: every bound is the program's own representation, not a threshold on the quality of "
         'a result and not a budget on work, so none takes a decision from an Episode; a range that stood in '
         "for 'how much to ask for' would. Which preset and which values to use stays the Episode's choice.",
 'shows': 'from function_library.records.read_mapping_values import settings, native_integer, '
          'parameter_schema, parameter_schema_failure\n'
          'from types import SimpleNamespace\n'
          '\n'
          "assert parameter_schema('kmer') == {'type': 'integer', 'minimum': 1, 'maximum': 28}\n"
          'for bad in (True, 21.0, 29):\n'
          '    try:\n'
          "        native_integer(bad, field_path=['parameters', 'kmer'], minimum=1, maximum=28)\n"
          '    except Exception as error:\n'
          "        assert 'native_mapping_integer' in str(error)\n"
          '    else:\n'
          '        raise AssertionError(bad)\n'
          "error = SimpleNamespace(absolute_path=['parameters', 'kmer'], validator='maximum', instance=40,\n"
          "                        schema={'type': 'integer', 'minimum': 1, 'maximum': 28})\n"
          "assert parameter_schema_failure(error)['code'] == 'native_mapping_integer_out_of_range'\n"
          "other = SimpleNamespace(absolute_path=['query_selection_ref'], validator='type', instance=3, "
          "schema={'type': 'string'})\n"
          'assert parameter_schema_failure(other) is None\n'
          "zero = settings('map-ont', {'max_secondary': 0, 'secondary': True})\n"
          "assert zero['overrides'] == {'max_secondary': 0, 'secondary': True}\n"
          "assert zero['native_option_effects'][0]['option'] == 'max_secondary'\n"
          "assert settings('map-ont', {'kmer': 15})['native_option_effects'] == []\n"
          'try:\n'
          "    settings('map-ont', {'homopolymer_compression': False})\n"
          'except Exception as error:\n'
          "    assert 'enable_only' in str(error)\n"
          'else:\n'
          "    raise AssertionError('false was accepted')",
 'runs': 'python',
 'with': ('native_integer', 'parameter_schema', 'parameter_schema_failure'),
 'seen_in': (('records/read_mapping_values.py',
              'PRESETS, PARAMETERS, NATIVE_INT_MAX and PARAMETER_RANGES (the one table), native_integer, '
              'parameter_schema, parameter_schema_failure and settings'),
             ('readers/read_mapping.py',
              'local_configuration and run_mapping check the thread count with native_integer; run_mapping '
              'calls settings first, builds the index and mapping switches from its overrides, names the '
              "cached index with the index overrides, and keeps the record settings returned in the run's "
              'metadata'),
             ('tools/sequence_homology_evidence_tools.py',
              "the mapping tool's schema built with parameter_schema for every name of the table; a failed "
              'schema check of that tool alone raised again with the code and detail of '
              'parameter_schema_failure when it answers'),
             ('records/native_blast_pairwise_*_values.py',
              "_invocation: the pairwise search's record of its options as asked, with the requested hit and "
              'segment limits read from the tokens'),
             ('readers/native_blast_hsp_views.py',
              'the reader that re-checks one observation rebuilds the invocation with the same _invocation '
              'and refuses the observation if it differs from the one saved in the sheet'),
             ('forms/native_blast_contracts.py',
              '_options: the table of flags and value kinds those tokens are checked against'),
             ('jobs/native_hmmer_result_*.py',
              '_metadata_inputs: the profile tools record the selected options and the query construction '
              'mode as given')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_native_blast_standard_database_contracts/validate_standard_blast_database_options/a_programs_settings_are_checked_against_a_table_by_program_and_mode_with_a_refusal_for_each_kind_of_fault.py',
               "the other design, for many options passed as the program's own tokens: a table of flags with "
               'a kind for each value, per program'),
              ('readers/lessons/read_mapping/run_mapping/the_program_is_named_by_its_bytes_and_a_derived_index_by_everything_that_made_it.py',
               'how the program that ran is named by the digest of its bytes, and why only the settings that '
               'shape the index enter the name of the derived index while those that only change mapping '
               'stay out'),
              ('records/lessons/read_mapping_values/parse_paf_line/a_row_an_outside_program_prints_is_kept_tied_to_its_place_and_its_input_proved_against_the_input_bytes_and_what_it_lacks_says_why.py',
               'the other side of the same run: how the rows the program prints are read into checked '
               'values'))}
