LESSON = {'topic': 'Reading a table or a workbook: the model names the file and the rows or cells by what they are '
          "called, code reads every number from the file's own text or cells and checks the layout as "
          'relations between places, and a fact that does not fit refuses the whole read; the readers differ '
          'in layout and in what a cell without a plain number does',
 'use_when': "turning a delimited table, a publisher's spreadsheet or the authors' own data workbook into "
             'controlled data, where a model must say which file, rows or cells it means but must never type '
             'a number, where a wrong row or cell must end in a refusal and not in a number from the wrong '
             'place, and where blanks, limits and non-detections must stay what they were',
 'files': ('task.py',),
 'with': ('label_schema',
          'rate_observation_population_schema',
          'entry_meaning',
          'validate_selected_layout',
          'read_reported_rate_grid',
          'reported_rate_grid_population_schema',
          'reported_rate_grid_extraction_schema'),
 'says': 'Point: when the numbers a calculation needs sit in a table or a workbook, code reads them and the '
         'model only says where. The model names the file, and the rows or cells by what they are called (a '
         'subject and an experiment, a cell address with the text it must show, a row by its labels, a row '
         "number with its time); code reads every number from the file's own text or cells, checks the "
         'layout as relations between places, and refuses the whole read when a fact of the file is not what '
         'was named. A mistake in naming therefore ends in a refusal, never in a number from the wrong '
         'place, and every number kept can be traced to the line or cell it came from. Six readers do this '
         'for five layouts. The two kinds of evidence hold the same code; only their import lines differ.\n'
         'What all six share. The form the model fills has no field for a measured number. A delimited table '
         'carries the subject and the experiment on every row, and a row of another one is not skipped: the '
         'call is refused, naming the line, because a mixed table is never filtered by name. A workbook '
         'reader checks each label cell against the text the model said it holds, or a header row against '
         'fixed labels, and refuses a mismatch; a label that matches proves where the label sits, not that '
         "the model's reading of it is right, and the readers authenticate the cells, not their scientific "
         'meaning. Every reader keeps beside each number where it came from: the physical line number and '
         "the raw line as printed, or the cell address with its stored text and whether it was a formula's "
         'cached result (the readers of labelled rows and of a grid keep the whole cell, its type included). '
         "A unit is recognised only from the reader's closed list of spellings (or, in the reader of "
         'labelled rows, kept as the label cell prints it) and nothing is rescaled. Nothing is averaged, '
         'filtered, matched to a similar name or chosen among rows; choosing the reference and the test is '
         "the calculator's step, on the Episode's request. What the file does not establish (how the entries "
         'were grouped or repeated, a covariance between arms, how many preparations there were, which '
         'product formed, a detection limit behind a printed zero) the workbook readers return as a fixed '
         "'unknown', null or qualification, and the delimited readers infer none of it. The code's own "
         "words: model arguments identify meanings and locations, never measured values; the source's bytes "
         'supply every measured number.\n'
         'The variants, what was adjusted, and when a designer wants each.\n'
         '- A delimited table of summary rates (read_rate_table): one row for each arm and condition with a '
         'printed spread. The header is exactly its thirteen columns, each once; the delimiter is named '
         '(comma or tab), never guessed; a record that spans lines is refused, so a row number is a physical '
         'line and the raw line a faithful copy; a blank line inside the table is refused too, as a '
         "column-count mismatch. A value cell is blank (unavailable), or an optional '~' (approximate), an "
         "optional '<', '<=', '>' or '>=' (censored, the printed threshold kept as the number) and a number; "
         "'ND' is outside this grammar and refuses the read. The spread's kind comes from its own column, "
         "and a blank kind is 'unreported' without a magnitude and 'unspecified' with one, so a printed "
         "spread is never taken for an SD or an SEM. The origin is the table's own column (reported, "
         'graph_derived, synthetic), and a synthetic fixture whose rows do not all say synthetic is refused. '
         'Want it when the source prints a summary per arm and the comparison is made later.\n'
         '- A delimited table of individual measurements (read_rate_replicate_table): the same reading, '
         "adjusted for raw readings. It imports the summary reader's grammar of a value cell, so '~' and a "
         'bound read the same in both. Its columns add sampling_unit, sampling_basis and observation_id, and '
         "these identities are the table's own, never worked out from the order of rows: the observation ID "
         'names one physical measurement even when it appears in several rows, and the same unit ID may '
         "stand in both arms, which is what leaves a pairing possible. 'ND' or 'not detected' becomes "
         'not_detected with no number. The printed text is kept beside the number as raw_value, so later '
         'arithmetic is exact, and a non-zero decimal that a float would make zero is refused. The whole '
         'table text is kept in the record, so that a record taken away from its source is checked by '
         'reading that text again. Want it when the uncertainty is to be worked out from the readings '
         'themselves and which readings belong to one unit must be what the source says.\n'
         '- A workbook of labelled rows under group headers (read_rate_observations): the model gives cell '
         'addresses with the text each must hold. Before any cell is read, validate_selected_layout checks '
         'the selection as relations: each group header lies below the subject header; one header text is '
         "not given at two cells; an observation's label and value are on one row, the value in the "
         "subject's column, the label in its header's column and below it; the rows run from under the "
         'header without a gap and stop before the next selected header of that column. The check validates '
         "representation, not independence: two rows labelled 'rep1' stay two entries. Each value cell is "
         'then classified by the cell itself: a non-formula numeric cell whose stored text is a plain '
         'decimal is observed, as the exact fraction of that stored text (not the number as the sheet '
         "displays it); a blank is missing; 'ND' is not_detected; a comparator and a number ('<1', '>=50', "
         'the signs ≤ and ≥ too) is censored, with the comparator as the bound and the limit left in the '
         "cell's text; a formula's cached result, an error cell, a text numeral or another lexeme is "
         'unsupported. Each of these stays on the roster with its reason instead of refusing the read. Each '
         "entry's identity is made from the cells and labels it was read from (entry_meaning), so selecting "
         'the same cells twice gives one identity, which the calculator counts once, and two cells with one '
         "text give two. The unit is the text of the label cell the model names. Want it for a publisher's "
         'table of replicate values where blanks, limits and non-detections are an ordinary part of what is '
         'reported.\n'
         '- A grid of concentrations by repeated curves (read_reported_rate_grid): the same cell reading, '
         'adjusted for a series. Its coordinate check: the concentrations share one column that is no '
         "curve's column, each curve has its own column, every point names one rate cell for each curve in "
         "the point's row and under the curve's header, and one cell cannot carry two meanings; a selection "
         'repeated identically is recorded, one repeated differently is refused. A censored cell keeps its '
         'limit as an exact number. Units come from closed lists (three amount-per-minute codes; M, mM, uM, '
         "nM or 'unknown'), and every code but 'unknown' needs a witness whose text spells that unit: a "
         "label cell, or a quoted span of another document given with its bytes and its hash ('unknown' may "
         'have none). Such a document can support a unit or a meaning and never supplies a number. How the '
         "curves were sampled is recorded with its witnesses, because a source's reporting label is not a "
         "sampling unit and a triplicate caption does not by itself establish independence, as the family's "
         "instruction says: 'supported' needs the source's own claim that the curves are independent, and "
         "'stipulated_sensitivity' uses the same assumption but may not claim the source supports it, so a "
         "model the source does not give can still be used and cannot pass for the source's word. Five "
         'qualifications are always returned (reporting columns are not physical units, the preparation '
         'count and the published estimator are unknown, no product-specific conversion, no Vmax to kcat), '
         'and the reader ends by checking its own extraction. Want it when later steps fit curves or quote a '
         'precision and must know which cells, in what unit, and on whose word the curves count as '
         'independent.\n'
         '- One workbook of a fixed column layout, a row named by its labels (read_parent_depletion_inputs): '
         "the form holds the version, the source, the workbook's expected sha256, the sheet's name, the "
         'compound, the submixture and a whole number of hours, and nothing else. Code finds exactly one '
         'available sheet of that name; lists the rows whose column I equals the compound, case-sensitively, '
         'in one page of 32, and refuses unless the listing is complete with at most 32 matches, so every '
         'candidate was seen and uniqueness can be judged; checks the fixed labels of header row 1 in '
         'columns A to G and I to L, refusing another layout rather than adapting to it; keeps the rows with '
         "that submixture whose time cell's own text is the hours written as an integer (a time stored as "
         '4.0 does not match 4 and ends in the refusal for a missing row), and needs exactly one. Each of '
         'the eight cells must be a finite literal number, except the two columns of differences the source '
         "prints, which may be a formula's cached result and say so (the calculator checks them). Want it "
         "when the file's columns are known, so the model's part shrinks to naming a row. A designer facing "
         "another such workbook builds the same shape with that workbook's labels and columns and keeps the "
         'same refusals.\n'
         "- The authors' own data workbook, a data sheet and a metadata sheet "
         '(read_stoichiometric_balance_inputs): its form (stoichiometric_balance_population_schema) fixes '
         "the sheet to 'Data' and the panel to 'D' as single permitted values and leaves the Episode the "
         'source, the hash, a row from 53 on and a time in minutes. There is no quotation to re-find: the '
         'evidence is the cell, so code checks every fact the numbers depend on, each with its own code: the '
         'panel label is the same on both sheets; the header names the columns exactly; the time-zero row '
         'has time zero and zero for every product and for phosphate; both time cells of the row equal the '
         'time asked for (compared as numbers); no reported spread is negative; the metadata rows carry the '
         'expected labels and units; the initial acceptor equals the nominal charge of the metadata; the '
         "calibration text names each calibrated interval; the authors' premise that phosphate released "
         'equals donor converted is present word for word; the method is the stated assay run in duplicate. '
         "Every number is a literal numeric cell, never a formula's cached result (the pH, which the authors "
         'stored as a text token, is read from that token and marked so). Each of the five means must lie '
         'inside its calibrated interval, ends included, or the time point is refused rather than read with '
         "a mark (the family's instruction says out-of-calibration quantities are not replaced). Want it "
         'when the numbers are in a deposited data file whose meaning rests on facts stated elsewhere in it: '
         'a baseline, a calibrated range, a premise.\n'
         'What a cell without a plain number does, which is the choice between variants. The readers of '
         "labelled rows and of a grid keep a blank, a limit, a non-detection or a formula's result on the "
         'roster with its reason; the two fixed-layout readers refuse the read for any cell that is not a '
         "literal number (and the authors' workbook also for a mean outside its calibrated range); the "
         'delimited readers keep blanks and limits and refuse a token outside their grammar. Keep with a '
         'reason where missing and limited values are an ordinary part of what the file reports and a later '
         'calculation must show them (its whole-set cells then stay empty with the reason); refuse where '
         "every number of the row is needed together, so that the calculator's sheet is whole or does not "
         'exist.\n'
         "Custody. The four workbook readers take the file's bytes and refuse bytes whose sha256 is not the "
         'one they were named by (the expected hash in the form of the two fixed-layout readers; the '
         "artifact reference the store passes with the bytes, 'artifact_' and the hash, for the readers of "
         'labelled rows and of a grid). The readers of labelled rows and of a grid, like the fixed-layout '
         'reader of one row, need exactly one available sheet of the name given; they also refuse a '
         "worksheet in which a selected cell address occurs twice, and the authors'-workbook reader one in "
         'which a row number occurs twice. The delimited readers are given decoded text by the store, which '
         'fetched it by its reference, and keep that reference on every row. The readers of labelled rows '
         'and of a grid re-raise their own refusal codes; the two fixed-layout readers turn every ValueError '
         'raised while the workbook is open into their read-failed code (parent_depletion_xlsx_read_failed, '
         'stoichiometric_balance_xlsx_read_failed), and their contract error is a ValueError, so a refusal '
         'about the sheet comes out under that code.\n'
         'Fixed numbers: none takes a decision of an Episode. The column names, header rows, column letters, '
         'the first selectable row 53 and the cell addresses are facts of each layout; the page of 32 rows '
         'with at most 32 matches, and the page of 100 data rows with at most 100 rows, make one listing '
         'hold every candidate, read without a cell or row error, so uniqueness can be known; the metadata '
         'sheet is read for its first 40 rows, which hold the metadata rows the reader checks, under the '
         'same limit of 100; the calibrated intervals (2.5 to 50, 2.5 to 15, 1 to 7.5 and 1 to 2.5 mM) are '
         "the authors' stated ranges, which the reader also requires the metadata text to name; the unit "
         'spellings and the value grammar are what each reader accepts as a unit and a number.',
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_rate_reader import '
          'read_rate_table\n'
          'from function_library.literature.evolutionary_history_evidence_literature_rate_replicate_inputs '
          'import read_rate_replicate_table\n'
          '\n'
          "summary_head = ('subject,experiment,arm,condition,endpoint,normalization,value,unit,'\n"
          "                'uncertainty_kind,uncertainty_magnitude,count,sampling_basis,origin\\n')\n"
          "summary = {'source_ref': 's', 'artifact_ref': 'a', 'representation': 'primary_table', "
          "'delimiter': ',',\n"
          "           'text': summary_head + 'E1,exp,ref,c1,rate,none,<0.5,umol/min,,,,,reported\\n'\n"
          "                                  'E1,exp,test,c1,rate,none,2.0,umol/min,,0.1,3,,reported\\n'}\n"
          "read = read_rate_table(summary, expected_subject='E1', expected_experiment='exp')\n"
          "print([(r['status'], r['bound'], r['value'], r['uncertainty']['kind'], r['source']['row_number']) "
          "for r in read['rows']])\n"
          "for extra in ('E2,exp,ref,c1,rate,none,2.0,umol/min,,,,,reported\\n', "
          "'E1,exp,ref,c2,rate,none,ND,umol/min,,,,,reported\\n'):\n"
          '    try:\n'
          "        read_rate_table({**summary, 'text': summary['text'] + extra}, expected_subject='E1', "
          "expected_experiment='exp')\n"
          '    except Exception as error:\n'
          "        print('whole read refused:', error)\n"
          '\n'
          'raw_head = '
          "'subject,experiment,arm,condition,endpoint,normalization,sampling_unit,sampling_basis,observation_id,value,unit,origin\\n'\n"
          "raw = {'source_ref': 's', 'artifact_ref': 'a', 'representation': 'primary_table', 'delimiter': "
          "',',\n"
          "       'text': raw_head + "
          "'E1,exp,ref,c1,rate,none,u1,technical_measurements,o1,ND,nmol/min,reported\\n'}\n"
          "row = read_rate_replicate_table(raw, expected_subject='E1', "
          "expected_experiment='exp')['rows'][0]\n"
          "print(row['status'], row['value'], row['sampling_unit'], row['observation_id'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_reader.py',
              'read_rate_table and _measurement, the grammar of a value cell: the delimited table of summary '
              'rates, refused whole for a row of another subject or experiment; validate_rate_extraction in '
              'the contracts is the check it ends with'),
             ('literature/experimental_activity_evidence_literature_rate_reader.py',
              'the same reader for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_replicate_inputs.py',
              'read_rate_replicate_table: the delimited table of individual readings; the unit and '
              "observation IDs are the table's, ND is read, raw_value and the whole table text are kept"),
             ('literature/experimental_activity_evidence_literature_rate_replicate_inputs.py',
              'the same reader for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_inputs.py',
              'validate_selected_layout (the layout as relations between cells), read_rate_observations (a '
              'value cell without a plain number stays on the roster with its reason), entry_meaning, and '
              'read_reported_rate_grid with _grid_layout (the coordinate check) and the witnessed units and '
              'sampling'),
             ('literature/experimental_activity_evidence_literature_rate_observation_inputs.py',
              'the same readers for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_parent_depletion_inputs.py',
              'HEADERS and VALUES are the fixed layout; read_parent_depletion_inputs finds one row by its '
              "labels, and only the two printed difference columns may be a formula's cached result"),
             ('literature/experimental_activity_evidence_literature_parent_depletion_inputs.py',
              'the same reader for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_stoichiometric_balance_inputs.py',
              'stoichiometric_balance_population_schema fixes the sheet and panel; '
              'read_stoichiometric_balance_inputs checks the facts of the layout, the baseline, the '
              'metadata, the calibration and the premise, and refuses a mean outside its calibrated '
              'interval'),
             ('literature/experimental_activity_evidence_literature_stoichiometric_balance_inputs.py',
              'the same reader for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_experimental_contracts.py',
              'HEADERS, RATE_UNIT_ALIASES, ORIGINS, SAMPLING_BASES and validate_rate_extraction: the closed '
              'lists the delimited readers read against'),
             ('tools/evolutionary_history_evidence_spreadsheet_tools.py',
              'Workbook.layout, Workbook.rows and Workbook.cell: each cell with its stored text, its type, '
              "whether it is a formula's cached result, and whether a listing was complete"),
             ('literature/evolutionary_history_evidence_literature_rate_observation_storage.py',
              'the store passes the stored bytes of the received source to the spreadsheet readers and '
              'checks a saved selection against the layout again when it reads a sheet back'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              "the store decodes the saved original or its text and names the table's kind and delimiter "
              "from the Episode's request before calling the summary reader")),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_calculations/summarize_rate_replicates/estimates_from_what_a_reader_kept_count_in_the_unit_the_design_names_and_use_only_a_whole_set.py',
               'what the calculators make of what these readers keep, and how a kept blank or limit empties '
               'a whole-set cell'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family in general, which selects quoted spans of a document; these are its '
               'table and workbook forms'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_inputs/validate_rate_replicate_extraction/a_saved_extraction_is_checked_by_reading_the_retained_table_again.py',
               'how a record of a delimited table is checked later by reading the text it kept again'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/validate_reported_rate_grid_extraction/a_saved_extraction_is_checked_by_deriving_each_quantity_again_from_its_own_witness_cell.py',
               'how a record of a grid is checked later without the workbook, from the witness cell kept '
               'beside each quantity'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_reader/read_binding_parameter_table/a_table_of_fitted_binding_parameters_is_read_whole_and_rows_go_to_two_arms_by_exact_labels.py',
               'a reader of a table given as JSON that holds many experiments and takes rows into two arms '
               'by their exact labels, leaving the rest out, where these readers refuse a row of another '
               'subject or experiment'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_storage/LiteratureRateObservationRepository/from_selected_cells_to_a_saved_sheet_and_back_to_the_cells_asked_for.py',
               'the whole path the workbook reading is one step of: from the cells a model selects to one '
               'saved sheet and back to exactly the cells a parent asked for'))}
