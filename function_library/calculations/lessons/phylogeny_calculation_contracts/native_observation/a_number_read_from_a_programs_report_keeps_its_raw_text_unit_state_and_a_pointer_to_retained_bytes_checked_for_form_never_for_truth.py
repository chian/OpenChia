LESSON = {'topic': "A number read from an outside program's report is kept as the program gave it, with its raw text, "
          'unit, state, population and a pointer to the retained bytes it came from; the pointer is checked '
          'for form and place, never for truth',
 'use_when': 'recording what a program reported (a branch length, a support value, a log likelihood, a count '
             'of patterns) before any calculation is made on it, so that a later reader knows what unit and '
             'method the number is in and can find the bytes it was read from; deciding what a validator may '
             'say about evidence it cannot open',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. A reported number is kept before anything is worked out from it, as the program gave '
         'it: the value, the text as the program printed it, which reported thing it is, its unit and its '
         'state from closed lists, the population and subject it belongs to, the method that made it, an '
         'uncertainty when the program gave one, the ids of the gaps that explain an empty value, and where '
         "it came from. The check of where it came from is a check of the pointer's form and place only. The "
         'module states its limit first: its checks establish supplied relationships, not source '
         'authentication; the custody of the evidence and the extraction by the provider remain responsible '
         'for its truth; no file, schema, network connection or program is opened. A check that claimed the '
         'digest matches the bytes would claim what it cannot back.\n'
         '\n'
         'The record (native_observation). It is exactly: observation id, field, value, raw token (may be '
         'empty or None), state, unit, population id, subject id (or None), method, location, evidence, '
         'uncertainty and requirement ids. The field, unit and state each come from a closed list of the '
         'module (NATIVE_FIELDS, NATIVE_UNITS, STATES). The value is a number exactly when the state is '
         "'available', so a value the program did not give is empty with a state (missing, not_measured, "
         'failed, truncated, incompatible), never a zero. A source must be given: a location, or evidence, '
         'or both. An uncertainty is a kind (standard_error, interval, native_other), a method and optional '
         'lower, upper and value, with lower not above upper. Two fields are tied to their own units: a '
         'branch length may be in expected substitutions per model site, in joint mixed-partition model '
         "sites, or 'native_unknown'; a branch support may be a percent, a fraction, a native statistic or "
         "'native_unknown'. 'native_unknown' is the word for a unit, method or scale the report did not "
         'state: the number is kept without a meaning it was not told, and where a resolved meaning is '
         "needed the run's context must settle it from the report itself. The method is any non-empty text "
         'here; the closed lists of support methods and scales (SUPPORT_METHODS, SUPPORT_SCALES) are used by '
         'the stored-tree form built beside it, not by this check.\n'
         '\n'
         'The pointer (evidence, location). An evidence item is a content (source reference, which reference '
         'field of the artifact is meant: artifact_ref, text_ref, stdout_ref or stderr_ref, the artifact '
         'reference, a sha256 digest, a byte count) and a JSON pointer into it, empty for the whole or '
         'starting with a slash, with every tilde followed by 0 or 1. So an item says: this saved text, '
         'fixed by this digest and size, and this place inside it. A location is the place in the original '
         'output: the raw artifact, its source and digest, and at least one of a byte range, a line range '
         'and an XML path starting with a slash; a range has both ends or neither and its end is not before '
         'its start. A location with none of the three is refused as missing.\n'
         '\n'
         'The same rule elsewhere in the family. Counting a join of two saved collections '
         '(bvbrc_data_calculators.calculate_feature_sequence_counts) checks every row location it counts the '
         "same way: the page's digest, '/row/', a plain decimal ordinal, and an ordinal inside the rows "
         'retained from that page; it checks the pointer against what the sheet holds and opens no bytes.\n'
         '\n'
         'When to build it so: the numbers of a program are used by calculations whose meaning depends on '
         'what the program says its number is, the same field comes in different units from different '
         'methods, and a reader downstream will want to find where a value came from while the bytes '
         'themselves are kept by other code that is responsible for them.\n'
         '\n'
         'Fixed numbers: byte positions start at 0 with an exclusive end, line numbers at 1 with an '
         'inclusive end, a digest is 64 lower-case hexadecimal characters; these are the conventions of the '
         "kinds of position and of sha256, and no Episode decision turns on them. The lists are the module's "
         'vocabularies.',
 'with': ('evidence', 'location'),
 'shows': 'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          "item = {'content': {'source_ref': 's1', 'artifact_field': 'text_ref', 'artifact_ref': "
          "'artifact_x',\n"
          "    'sha256': 'b' * 64, 'byte_count': 4}, 'pointer': '/rows/0'}\n"
          "observation = {'observation_id': 'o1', 'field': 'branch_length', 'value': 0.12, 'raw_token': "
          "'0.12',\n"
          "    'state': 'available', 'unit': 'native_unknown', 'population_id': 'p1', 'subject_id': "
          "'t1/node/3',\n"
          "    'method': 'iqtree', 'location': None, 'evidence': [item], 'uncertainty': None, "
          "'requirement_ids': []}\n"
          'c.native_observation(observation)\n'
          "c.location({'artifact': {'raw_artifact_ref': 'r', 'source_ref': 's1', 'sha256': 'a' * 64},\n"
          "    'byte_start_0based': None, 'byte_end_0based_exclusive': None,\n"
          "    'line_start_1based': 3, 'line_end_1based_inclusive': 3, 'xml_path': None})\n"
          "for change, code in ((dict(value=None), 'phylogeny_native_value_state_conflict'),\n"
          "                     (dict(evidence=[]), 'phylogeny_native_source_missing'),\n"
          "                     (dict(evidence=[dict(item, pointer='/a~2')]), "
          "'phylogeny_evidence_pointer_invalid')):\n"
          '    try:\n'
          '        c.native_observation(dict(observation, **change))\n'
          "        raise AssertionError('must be refused')\n"
          '    except ValueError as error:\n'
          '        assert str(error) == code',
 'runs': 'python',
 'seen_in': (('calculations/phylogeny_calculation_contracts.py',
              'native_observation, evidence and location, and the lists NATIVE_FIELDS, NATIVE_UNITS, STATES, '
              'BRANCH_UNITS, SUPPORT_METHODS and SUPPORT_SCALES; the module docstring states the limit of '
              'the checks'),
             ('forms/protein_phylogeny_result_contracts.py',
              'validate_phylogeny_sheet checks each stored observation with native_observation, and the '
              "schema's enums are built from the module's lists; _quantities checks the evidence of every "
              'quantity of a stored tree'),
             ('forms/protein_conservation_result_contracts.py',
              'bind_conservation_population checks the evidence the host supplied; its docstring says the '
              'host supplies it and nothing here authenticates it'),
             ('calculations/bvbrc_data_calculators.py',
              'calculate_feature_sequence_counts checks each row location against the page digest and the '
              'retained row count, the same check of form and place')),
 'leads_to': (('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               "how a 'native_unknown' support is given its meaning only when the program's own report, the "
               'run and the trees say so, among the other forms that keep a value with its reason, unit and '
               'origin'),
              ('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_reply_becomes_controlled_data_through_one_frozen_field_table_after_it_is_shown_to_answer_the_saved_request.py',
               "the reader's side of the same rule: each value kept as the source wrote it, beside the "
               'reason it is missing or not a number'),
              ('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'what a number worked out from such records carries'))}
