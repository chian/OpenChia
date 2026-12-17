LESSON = {'topic': 'A sheet of cells holds, inside it, the whole reading it was calculated from, and the calculator '
          "checks its own output against the sheet's closed form, whose cell form can be narrowed to one "
          'component',
 'use_when': 'defining the form of what a calculator returns so that a saved sheet can be checked later '
             "without the sources: the sheet carries its inputs, its requested cells and each cell's fixed "
             "formula, meaning and unit, and a cell of one component can be held to that component's own "
             'constants',
 'files': ('task.py',),
 'with': ('endpoint_signal_cell_schema',),
 'says': 'Point: endpoint_signal_sheet_schema is the closed form of the sheet populate_endpoint_signal '
         'returns, and the function ends by checking its own sheet against it, so a sheet that does not fit '
         'is raised and never handed on. The sheet holds its version, its axis and section names, '
         'requested_cells (the cells the parent asked for, in the order asked), the cells (one for each, no '
         'repeats), the whole extraction it was made from as input_snapshot (the form of the extraction is '
         'nested in the form of the sheet), and joint_propagation, the 5 by 5 covariance of the five amounts '
         'or null.\n'
         'endpoint_signal_cell_schema is the form of one cell. With no argument it admits any of the ten '
         'components, with a formula, a meaning and a unit taken from the allowed lists but not tied to one '
         "another; given a component it fixes the component, its formula and its meaning to that component's "
         'constants. The closed lists a cell draws on (the reasons for being empty, the qualifications, the '
         'conditions it rests on) are fixed in the calculator, so a reason that is not on the list cannot be '
         'written. No file of the library calls it with a component; the store that returns these cells to a '
         'parent holds the same per-component constants in its own form of a row, as a rule for each '
         'component, so that a row of the total amplitude cannot carry the formula of a variance.\n'
         'Why: carrying the reading inside the sheet lets a saved sheet be checked alone, against the schema '
         'forms saved with it, without opening any source and without calculating again; the nesting of the '
         "forms (the extraction's form inside the sheet's) is what the store checks when it reads a sheet "
         'back.\n'
         'Requested cells: the sheet holds only the cells asked for, in that order, but every cell is '
         'calculated from the same reading, so asking for fewer changes nothing in a value.\n'
         'Fixed numbers: none; the lists are closed vocabularies and the sizes (three levels, five amounts, '
         'five variances) are the definition of the family.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              'ENDPOINT_SIGNAL_CELLS_SCHEMA holds the same cell forms as a literal, and read checks that the '
              'forms saved with a sheet nest as they do here'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_calculations.py',
              'the same code, made for the other kind of evidence; written in another layout, nothing '
              'differs in what it does')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'what a row handed to a parent carries beside its cell: only what that cell rests on, fixed '
               'statements of what it does not establish, and context with every number nobody asked for '
               'kept out'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/populate_endpoint_signal/three_marked_levels_of_one_trace_give_five_related_amounts_and_each_waits_on_the_stated_meanings_it_needs.py',
               'the function that fills this sheet, and what each of its cells means and waits on'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_storage/LiteratureEndpointSignalRepository/a_refused_source_stops_the_call_and_the_sheet_is_saved_once_with_every_source_behind_it.py',
               "the store's read, which checks that the forms saved with a sheet nest as they do here, "
               'without opening a source or calculating again')]}
