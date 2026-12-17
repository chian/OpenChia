LESSON = {'topic': "A record may claim 'complete', 'all sequences' or 'validated' only when the evidence for the "
          'claim is in the same record, and a sample can never claim to be the whole',
 'use_when': 'building the form of a result that others will rely on as complete or as checked (a set of '
             'extracted sequences, a described database, an integrity check, a built database), so that a '
             'reader never has to trust a label without the evidence beside it',
 'files': ('task.py', 'goal.py'),
 'with': ('validate_blast_utility_operation',),
 'says': 'The relationship checks of each result kind turn a claim into a requirement for the facts that '
         'support it. The same idea is used four times.\n'
         '\n'
         "Sequence extraction: the record says 'complete_selection' only if no requested selector is "
         "missing, no returned record was matched by no selector, every record is 'complete', the captured "
         "output is 'complete', the run 'succeeded', and no parse or association failure was recorded. The "
         'lists missing_selector_ordinals and unexpected_record_keys must equal what the records show (the '
         'selectors nothing matched; the records no selector matched), so a record cannot say it is whole '
         "while a selector has nothing. Each record's own length facts are checked against each other: the "
         'symbol count must equal the length of the normalized sequence, the sequence must hold only symbols '
         'of the declared molecule, normalized must be the upper case of original, and the range actually '
         'returned must start where the requested range starts, have the length of what came back, and, when '
         "the full length is known, end at the requested end or the full sequence's end, whichever comes "
         'first; a native-reported length is compared with the count only when it describes the same '
         'sequence (a returned sequence, or the full sequence when no range was asked for), and a count that '
         'cannot be established must be explained by a recorded failure.\n'
         '\n'
         "Integrity: the scope is 'all_sequences', 'selected_sample' or 'unknown'. A 'pass' or 'fail' "
         'observation of native integrity must be backed by evidence in the standard output or error '
         'occurrences and by a diagnostic of the matching category (check_pass or check_failure); a pass '
         'also needs the run to have succeeded; a full-check pass needs the scope all_sequences, and that '
         'scope needs a full-check observation with evidence and, when both are given, the number checked '
         'equal to the population; a sample can never carry a full-check pass '
         "('sampled_full_integrity_claim').\n"
         '\n'
         'Inspection of database facts and metadata of a built database: every native field keeps its unit, '
         'a locator (a line number or a JSON pointer), and a value that is null exactly when a missing '
         'reason is given. When two facts the program reported disagree (a residue count whose unit is '
         "neither the molecule's own nor 'symbols', two different exact counts or format versions of the "
         'same thing, and, for a built database, a format version other than the one asked for), the '
         'validator does not choose between them: it requires that a failure of conflict '
         '(database_metadata_conflict, database_kind_conflict or incompatible_database_format) be recorded.\n'
         '\n'
         "Built database: the compatibility 'validated' needs a complete inventory, a succeeded run, and a "
         'passing full integrity check whose evidence is a blastdbcheck text output; an inventory called '
         'complete needs the writer closed and every output complete with a path. Without that evidence the '
         "record must say 'unverified' or 'incompatible', and is still valid.\n"
         '\n'
         'Use this design where a later decision depends on the whole set having been seen. The counts and '
         'limits inside these checks are definitions of what the word means (the number checked equals the '
         "population for 'all'); none of them takes a decision from an Episode.",
 'shows': 'from function_library.forms.sequence_homology_evidence_blast_utility_contracts import '
          'validate_blast_utility_record\n'
          '\n'
          "check = {'name': 'native_integrity', 'status': 'unknown', 'subject_refs': [], 'method': "
          "'native_sample_check',\n"
          "         'reason': None, 'evidence_occurrence_ids': []}\n"
          'try:\n'
          "    validate_blast_utility_record('ValidationObservation', check)\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_utility_observation_reason'\n"
          "kept = validate_blast_utility_record('ValidationObservation', {**check, 'reason': "
          "'sampled_check_scope'})\n"
          "assert kept['status'] == 'unknown' and kept['reason'] == 'sampled_check_scope'\n"
          'try:\n'
          "    validate_blast_utility_record('ValidationObservation', {**check, 'name': 'syntax', 'reason': "
          "'sampled_check_scope'})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'blast_utility_integrity_method'",
 'runs': 'python',
 'seen_in': (('tools/sequence_homology_evidence_blast_database_extraction.py',
              'parse_blastdbcmd_sequences builds the records, joins them to selectors and sets '
              'population_completeness; validate_sequence_extraction hands the finished record to this form'),
             ('tools/blast_database_inspection.py',
              'builds the native fields and the integrity record that these checks refuse to overstate'),
             ('tools/makeblastdb_artifacts.py',
              "builds the artifact set whose compatibility is 'validated' only on evidence")),
 'leads_to': (('forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py',
               'the same rule across every kind of partial result (a page of a stored table, a window of a '
               'long value, a filtered list, a matrix that may be cut short), with counts recomputed and '
               'unknown kept apart from zero'),)}
