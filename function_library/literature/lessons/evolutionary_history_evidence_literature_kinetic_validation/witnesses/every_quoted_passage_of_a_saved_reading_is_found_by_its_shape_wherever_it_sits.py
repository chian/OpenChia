LESSON = {'topic': 'Every quoted passage of a saved reading is found by its shape wherever it sits, so one check '
          'covers all of them and a nested quote cannot be missed',
 'use_when': 'checking that every passage a saved result rests on still lies in a source the result names, '
             'when the passages sit at many depths (meanings, subject and context literals, units, spreads, '
             'counts) and a check written field by field would miss one',
 'files': ('task.py',),
 'says': 'witnesses(value) walks any nest of dicts and lists and yields every dict that has exactly the '
         'fields of a saved quote: source reference, artifact reference, representation, start, end and the '
         "quote's text. It does not inspect what the dict is called or where it sits, so a new place for a "
         'quote in the reading is covered without changing the check. The store runs it over a saved reading '
         'and requires of each passage that its artifact is the one its source holds in that representation '
         'and that its source is one of the direct sources of the sheet; the saved-sheet check requires that '
         'the sources the reading says it touched are the selected source plus the source of every passage '
         'found, none missing and none repeated.\n'
         'The shape is a closed set of fields: a passage as the model selected it, without the artifact '
         'reference the reader adds, is not yielded, so the walk is applied to what was saved and not to the '
         'selection.\n'
         'What walking by shape gives: the check is a property of the whole reading and not of the fields '
         'someone remembered to list, so a quote that sits in a new field is checked without any change to '
         'the check.\n'
         'Fixed numbers: none.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_kinetic_validation '
          'import witnesses\n'
          '\n'
          'def quote(source):\n'
          "    return {'source_ref': source, 'artifact_ref': 'artifact_x', 'representation': 'original', "
          "'start': 0, 'end': 2, 'quote': 'Km'}\n"
          '\n'
          "reading = {'operands': {'numerator': {'parameter_kind': {'value': 'Km', 'witnesses': "
          "[quote('s1')]},\n"
          "                                       'subject': {'molecule': quote('s2'), 'organism': None}}},\n"
          "           'comparison': {'subject_relationship': {'value': 'unknown', 'witnesses': []}}}\n"
          "print(sorted(w['source_ref'] for w in witnesses(reading)))",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_kinetic_validation.py',
              'the same function for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_kinetic_storage.py',
              '_read checks the artifact and source of every passage found')),
 'leads_to': [('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/how_far_the_check_of_a_saved_sheet_derives_again_associations_only_or_every_value_rebuilt_from_saved_text.py',
               "the check of a saved sheet this walk serves, and how far each family's check derives again: "
               'the links between the saved parts only, or every value rebuilt from the saved text')]}
