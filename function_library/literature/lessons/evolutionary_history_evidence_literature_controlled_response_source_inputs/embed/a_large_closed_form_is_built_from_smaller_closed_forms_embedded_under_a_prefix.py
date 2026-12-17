LESSON = {'topic': 'A large closed form is built from smaller closed forms, each embedded under a prefix so that the '
          'names of their definitions cannot collide',
 'use_when': 'composing one schema (the form of an extraction, a saved sheet, a request) out of schemas that '
             'are already written and tested alone, where two of them define a part with the same name',
 'files': ('task.py', 'episode.py'),
 'says': "embed(schema, prefix, target) moves every definition of a schema into the target's definitions "
         'under the prefix and gives back the schema itself, without its own definitions and its declaration '
         'of the schema version, with every reference inside it rewritten to the prefixed names. The graph '
         "reading's form, the calculator's input form and the owner sheet form are each embedded into the "
         'extraction form this way (as G_, O_ and H_), so the extraction can hold a whole graph result, a '
         'whole set of calculator inputs and a whole sheet, each under the form its own module defines. '
         'arr(items, **extra) and enum(*values) are the two small constructors the forms of this module are '
         'written with: an array of a shape, and a closed list of values.\n'
         'What the prefix does: where two forms each have a definition called, for instance, Arm or '
         'Diagnostic, they stay two definitions in the outer form, one under each prefix. Where a definition '
         'is wanted in the outer form under its own name, the module copies it by name (the extraction form '
         "copies Rational, WitnessRecord and others out of the graph form's embedded definitions).\n"
         'Only a reference of the form #/$defs/<name> is rewritten; a reference of any other form is left as '
         'it is, so embed is for forms whose references are all of that kind.\n'
         'Fixed numbers: none.',
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_controlled_response_source_inputs '
          'import embed, arr, enum\n'
          "inner = {'$schema': 'x', '$defs': {'Unit': enum('a', 'b')}, 'type': 'object',\n"
          "         'properties': {'unit': {'$ref': '#/$defs/Unit'}, 'units': arr({'$ref': '#/$defs/Unit'}, "
          'minItems=1)}}\n'
          "target = {'Unit': enum('x')}\n"
          "outer = embed(inner, 'In_', target)\n"
          "print(sorted(target), outer['properties']['unit'], outer['properties']['units']['items'], '$defs' "
          'in outer)',
 'runs': 'python',
 'with': ('arr', 'enum'),
 'seen_in': (('literature/evolutionary_history_evidence_literature_controlled_response_source_inputs.py',
              "_sheet_schema embeds the owner calculator's input form; _extraction_core_schema embeds the "
              'graph form, the calculator inputs and the owner sheet; _schemas embeds the selection form and '
              'the local form into the extraction form, the local form into the local result form, and the '
              'local result into the population form'),),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_controlled_response_population/populate_controlled_response/every_reading_and_every_nominated_way_of_reading_the_experiment_is_worked_out_apart_and_a_cell_is_unaffected_only_when_all_agree.py',
               'the whole path these composed forms serve: the request with its five lists, the staged '
               'reading of each arm, the final, partial and local sheets, and how each saved piece is '
               'checked by rebuilding it'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/endpoint_signal_sheet_schema/a_sheet_holds_the_reading_it_was_calculated_from_and_is_checked_against_its_own_closed_form_before_it_is_returned.py',
               "another way a closed form holds a whole inner form: the sheet's form nests the extraction's, "
               'so a saved sheet can be checked alone against the forms saved with it')]}
