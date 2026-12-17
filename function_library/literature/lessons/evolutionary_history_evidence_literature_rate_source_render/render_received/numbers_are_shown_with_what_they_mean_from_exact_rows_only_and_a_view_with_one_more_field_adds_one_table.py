LESSON = {'topic': 'Showing returned cells to the Episode that receives them: only rows of the exact closed form, '
          'each number beside what it measures and for whom, one comparison at a time, with no source read '
          'and nothing recomputed; a view with one more field is shown by the same display and one more '
          'table',
 'use_when': 'a store hands cells to another Episode (or back to the one that made them) and the receiver '
             'must read each number together with its meaning; or a second, richer form of the same cells is '
             'added and must be shown without disturbing how the first is shown',
 'files': ('task.py',),
 'says': 'The display is a function of rows and of the records the receiver holds, and does no reading: the '
         'host passes the rows the Episode owns or was admitted and the records of the meanings it '
         'possesses; the display does not read a source, infer a meaning that is missing, or recompute a '
         'cell.\n'
         'A row is shown only if it is a row of the closed form (is_row checks it against the same closed '
         'schema the store returns): rows_from_reports finds them in a report by shape, any list in the '
         'report all of whose entries are such rows, and a row that is not of the form is never expanded '
         'generically. render_received shows one comparison per call. Rows are taken by (sheet, component); '
         'two different rows for one pair, or rows from more than one sheet, or rows whose meaning '
         "references differ, are refused with 'literature_rate_source_display_context_mismatch' rather than "
         'shown mixed. Three tables follow: what was compared (the experiment, the measured endpoint, the '
         'normalization, the assayed subject shared by both arms); the reference arm and the test arm '
         '(subject, construct, preparation, condition); and the requested components, each with its label, '
         'value, unit, status, bound symbol, threshold, whether approximate, the reason it is unavailable, '
         "the statistical conditions its value requires in words ('none declared' when there are none) and "
         "its origin. A meaning is shown by its label from the receiver's own records; a reference the "
         "receiver does not hold is shown as 'meaning retained for scoped access' and an absent one as "
         "'unknown'.\n"
         'The Episode that made a sheet is shown it through the same display: own_rows matches an actual '
         'outcome (its sheet and cells) with the projected rows of that sheet and refuses with '
         "'literature_rate_source_display_outcome_mismatch' if any displayed field of a cell differs from "
         'what the outcome says, so the maker and a receiver cannot be shown two different numbers; '
         'render_own_result shows them and tells whether there was anything to show. hidden_records gives '
         'the handles the display already shows by their meaning (the sheet, its evidence source and the '
         'meaning references) and so are to be hidden elsewhere, only those and never a whole paper.\n'
         'The variation for a view with one more field (the domain module). Its rows carry reported_domain, '
         'so the native closed form rejects them and the domain form, native plus that one closed field, is '
         'checked by its own is_row; its rows_from_reports, own_rows, hidden_records and render_received '
         'check each row against the domain form, take reported_domain off to get the native rows (base_rows '
         'refuses a row that does not fit), call the native function on those, and render_received then adds '
         'render_domains: a note and a table of the returned domain of each requested component (kind, '
         'lower, whether lower is included, upper, whether upper is included, whether the numbers are exact '
         'or rounded outward, the basis, the conditioning, the failure). The note says what the numbers are '
         'and are not: logical enclosures of the reported operands under the recorded endpoint, '
         'normalization and units; outward projection marks rounding of numbers; approximation stays '
         'separate; they are not sampling confidence intervals and not evidence of independence or of the '
         "ends being reached together; and the status shown above concerns the point estimate. The code's "
         'comment gives the reason for building it so: the original masking and the scientific labels are '
         'kept as they are, and a row never falls through a generic expansion only because its closed form '
         'has one more field. Make the same adjustment when you add a richer form of cells that a receiver '
         'already reads: validate the new form, show the old display on the old fields, and add only the new '
         "field's table with a note of what it is not.\n"
         'Fixed numbers: none; the only fixed things are the labels of the components and of the bounds.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_rate_domains.py',
              'is_row, base_rows, rows_from_reports, hidden_records, own_rows, render_received and '
              'render_domains: the same display on the domain form, with one more table and its note'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'rate_source_cells_schema is the closed form every row is checked against; '
              'LiteratureRateSourceDomainProjection returns the rows the domain display shows'),
             ('literature/experimental_activity_evidence_literature_rate_source_render.py',
              'the same display with its own import lines')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "What each returned row carries beside its value, and why every family's row has its own "
               'closed form, which is what this display checks before it shows a row.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_domains/apply_native_domains/an_exact_interval_is_handed_on_as_floats_that_can_only_be_wider_and_a_cell_takes_only_what_its_slots_can_hold.py',
               'How the exact interval of each cell is handed on as floats that can only be wider, which is '
               'what the domain table shows.'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'Why a richer form of rows is added beside the old one, as a view with its own version and '
               'receipts, so sheets already saved keep their meaning.'))}
