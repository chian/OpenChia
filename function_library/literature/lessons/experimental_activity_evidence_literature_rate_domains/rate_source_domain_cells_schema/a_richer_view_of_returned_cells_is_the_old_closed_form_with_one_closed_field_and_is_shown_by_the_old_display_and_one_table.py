LESSON = {'topic': 'A richer view of returned cells is the old closed form with one more required, closed field, '
          'checked by its own form, and shown by the old display on the old fields plus one table and a note '
          'of what the new field is not',
 'use_when': 'adding to the cells an Episode returns a field that carries more (here the whole interval a '
             'derived number can take), when receivers of the old form must not be disturbed and a row that '
             'does not fit the new form must never be shown half-understood',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_rate_domains import '
          'rate_source_domain_cells_schema\n'
          'from function_library.literature.experimental_activity_evidence_literature_rate_storage import '
          'rate_source_cells_schema\n'
          '\n'
          "old = rate_source_cells_schema()['items']['properties']\n"
          'new_schema = rate_source_domain_cells_schema()\n'
          "new = new_schema['items']['properties']\n"
          "assert set(new) - set(old) == {'reported_domain'} and set(old) <= set(new)\n"
          "assert set(new_schema['items']['required']) == set(new)\n"
          "assert new_schema['x-source'] == 'literature_rate_source_domain_cells'\n"
          "assert 'finite_interval' in new['reported_domain']['properties']['kind']['enum']",
 'runs': 'python',
 'with': ('is_row',
          'base_rows',
          'rows_from_reports',
          'hidden_records',
          'own_rows',
          'render_received',
          'render_domains'),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_storage.py',
              'rate_source_cells_schema is the old closed form; LiteratureRateSourceDomainProjection returns '
              'the rows that carry reported_domain'),
             ('literature/experimental_activity_evidence_literature_rate_source_render.py',
              'the old display that render_received and own_rows of this file call on the rows without '
              'reported_domain'),
             ('literature/experimental_activity_evidence_literature_rate_meaning_delivery.py',
              'the next view in the chain: its schema is this one with two more fields')),
 'says': 'The point. The domain form is made from the old one: rate_source_domain_cells_schema takes '
         'rate_source_cells_schema and adds one field, reported_domain, required like the others and closed: '
         'its kind (point, lower_bounded, upper_bounded, finite_interval, unbounded, undefined, unavailable, '
         'numerical_range), lower and upper (numbers or null), whether each is included, the projection '
         '(exact, outward, none), the basis, the conditioning and the failure reason, each from a fixed '
         'list. It has its own source name, literature_rate_source_domain_cells. The three rate forms '
         '(cells, domain cells, meaning cells) are different projections of the same rate work, not new '
         'experiments, and each is returned by a projection that takes the same list of requested rate '
         'components.\n'
         'Checking and showing. is_row checks a row against the new form (the validator is built once and '
         'kept). base_rows requires every row to fit it, or raises '
         'literature_rate_domain_display_contract_mismatch, and returns the rows without reported_domain; '
         'hidden_records, own_rows and render_received each call the old function of the old display on '
         'those rows, so the old display is unchanged. render_received then adds render_domains: a note and '
         'a table, one row for each requested component, of kind, lower, whether it is included, upper, '
         'whether it is included, projection, basis, conditioning and failure. The note says what the '
         'numbers are: conditional logical enclosures of the reported operands under the recorded endpoint, '
         'normalization and units; outward projection marks rounding; approximation is separate; they are '
         'not sampling confidence intervals, nor evidence of independence or that both ends can occur '
         'together; and the status shown above is about the point estimate. own_rows and rows_from_reports '
         'return the rows of the new form, not the stripped ones.\n'
         'Make the same adjustment when a richer form of cells is added for receivers that already read the '
         'old one: a new closed form that extends the old, a new check, the old display called on the old '
         'fields, and one added table that states what the new field does not mean.\n'
         'Fixed numbers: none; the lists of kinds, bases and conditionings are the closed vocabulary of the '
         'form.',
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_rate_source_render/render_received/numbers_are_shown_with_what_they_mean_from_exact_rows_only_and_a_view_with_one_more_field_adds_one_table.py',
               'the display of the old form that this view calls on the old fields, and the one added table, '
               'in full'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_domains/apply_native_domains/an_exact_interval_is_handed_on_as_floats_that_can_only_be_wider_and_a_cell_takes_only_what_its_slots_can_hold.py',
               'how the interval in reported_domain is made: exact ends kept beside floats rounded outward '
               'so they always contain the exact interval'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'the other ways a closed return form grows beside the old one, and how each view of the rate '
               'store keeps its own table of admitted cells')]}
