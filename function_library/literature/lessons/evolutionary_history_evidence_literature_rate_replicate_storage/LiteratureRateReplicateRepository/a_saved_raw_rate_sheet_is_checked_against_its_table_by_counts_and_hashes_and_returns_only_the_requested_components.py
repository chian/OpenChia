LESSON = {'topic': 'The store of raw replicate rates: one call reads the table, calculates the contrast and saves it; '
          'a saved sheet is checked against the retained table by hash and by counts, with no parsing or '
          'arithmetic; what is handed up is the requested components with the groups they rest on',
 'use_when': 'building the store that saves a calculated comparison of two groups of individual measurements '
             'and hands a parent or a grader only the cells it asked for, each with the counts, units and '
             'pairing it rests on, and that must be able to check a saved sheet later without redoing the '
             'science',
 'files': ('task.py',),
 'says': 'LiteratureRateReplicateRepository adds to the store of a family (which the pattern lessons teach) '
         'what is particular to raw replicate rates.\n'
         'Populating. The arguments are checked against a closed form with no field for a measured number. '
         'The source named is looked up in the scope the Episode was given; its original or its text '
         'representation is taken, and a table that is not UTF-8 is refused. The reader and the contrast '
         'calculator run, the whole sheet is checked against its closed schema, and the sheet and the '
         'request are saved in one transaction as content-named artifacts under a source record whose '
         'identity is made from what it holds, together with the sources the table descends from. The '
         'request saved beside the sheet holds the operation key, the arguments, the scope and the requested '
         "components, and the record's identity is made from it too: saving again with all of these the same "
         'gives the same record and reports no changed record, and a different operation key or component '
         'list gives a different record. The caller names, in its assignment, which components it wants (a '
         'closed list of eleven, no repeats); only those are returned.\n'
         'The eleven components are the seven cells of the contrast (reference and test rate, difference, '
         "retained fraction, fractional decrease, paired SD, difference SE) and four of the groups' own "
         "(each group's sample SD and the SE of its mean), so a group's own result can be asked for when the "
         'contrast is empty (the instruction for this family asks that usable individual group results are '
         'preserved when a cross-group contrast is unavailable). Each returned row says which table it came '
         'from, its value, unit, formula, status, reason when empty, the conditions it rests on, whether it '
         'is approximate, the subject and experiment actually observed (empty when no row was found), the '
         'unit model and dependence chosen, the unit pairing, the origins of the rows used and, for each of '
         'reference and test, the selection that was asked for with whether it was observed in the table '
         'and, if it was, its counts of measurements, representations and units, its sampling basis and each '
         "unit's own limitations. A group asked for that the table does not hold comes back as a cell empty "
         'with missing_reference_group or missing_test_group, and its entry under groups says not_observed: '
         'it is not presented as measured.\n'
         "Reading back. read(sheet_ref) checks the record's identity, the hashes of both saved artifacts, "
         'their closed structure and that the saved arguments equal the request. It then checks that the '
         'sheet binds to its source: the hash of the retained table text is the artifact it names, the '
         "subject, experiment, selections, unit model and dependence equal the arguments, every row's source "
         'is that table, no row number repeats, the groups are exactly those the rows hold, and for each '
         'group and unit the counts of measurements, representations, units, complete units and the sampling '
         'basis equal what the rows give; the pairing lists equal the sets of unit IDs of the two selected '
         'groups; every cell rests only on rows of this table and a cell is empty exactly when its status '
         'says so. As the code states it, hashing the retained text authenticates its original bytes, and no '
         'parsing, token conversion, averaging or contrast calculation is repeated: no cell value is '
         'recomputed or compared with the values of the rows. project_cells and fact_cells then answer from '
         'the saved sheet alone, and fact_cells refuses a sheet outside the scope the Episode was given.\n'
         'Why it is built so: the reader and the calculator own the science; the store owns choice of what '
         'is saved, its identity and what is returned, and never reinterprets a committed sheet.\n'
         'The copy made for the other kind of evidence differs only in custody: it keeps its own ledgers of '
         'operations and of received sheets keyed by run and Episode, which this one leaves to the store it '
         'is given.\n'
         'Fixed numbers: none takes a decision; the eleven components and the lists of reasons and '
         'conditions are the closed vocabulary of the sheet.',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_replicate_storage.py',
              'the same sheet and checks, with operations and receipts kept in its own ledgers by run and '
              'Episode'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'the family store this subclasses; the save, the identity and the projection of cells live '
              'there'),
             ('literature/literature_rate_replicate_prompt.py',
              'the rows returned here are rendered for the model from this, section by section: components, '
              'groups and status, counts, units, pairing, formulas')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'The base store this class subclasses, with custody left to the store the Episode is given: '
               'why it keeps no ledger of operations or receipts and compares no repeated key.'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               "The whole pattern of a family's store that this one adds to: one call that saves once, a "
               'read that never recomputes, and only the cells asked for handed up, shown in the copy that '
               'keeps its custody in ledgers.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_storage/rate_replicate_population_schema/the_request_names_the_groups_and_the_statistical_design_and_holds_no_measured_number.py',
               "The form the model fills to ask for this store's work: the table, the two groups, and the "
               'unit model and dependence it chooses, with no field for a measured number.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_calculations/summarize_rate_replicates/estimates_from_what_a_reader_kept_count_in_the_unit_the_design_names_and_use_only_a_whole_set.py',
               'The calculator this store runs: how readings are averaged inside a sampling unit, and when '
               'the standard errors and the paired or independent difference are filled.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               "How this read's choice, checking the retained table by hash and by counts and recomputing no "
               'value, stands among the depths other families chose for a saved sheet.'))}
