LESSON = {'topic': 'A closed form of what crosses between Episodes grows beside the old one, never in place: a closed '
          'list only gains words, a wider form rebuilds each earlier form exactly, a new kind of result is a '
          'new view with its own record version, and a sheet carries the form it was saved under, so saved '
          'sheets keep their meaning',
 'use_when': 'adding a field, a reason, a component or a whole new kind of returned result to a closed '
             'return form after results have already been saved and handed on under it; keeping one table of '
             'saved work while offering it in several shapes',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py', 'task.py'),
 'says': "Point. A returned row's closed form is the contract of every sheet already saved and every row "
         'already received: a saved sheet is read back without recomputing, and what it returns must still '
         'pass the form. So the stores of this library change a form only by adding beside it. Five ways, '
         'each kept where the code needs it.\n'
         "1. A closed list only gains words. The corrected-rate sheet's closed list of reasons for an empty "
         "cell keeps its '..._unreported' reasons and adds three '..._not_supplied' ones after them, with "
         'the comment that the earlier reasons remain valid for exact saved returns, and that a new '
         'population describes only the operands supplied and cannot establish that a publication leaves '
         'something out. A sheet saved with an old word still passes the form it is read back through.\n'
         '2. A wider form rebuilds each earlier form exactly. perturbation_summary_cells_schema starts from '
         "the point form (perturbation_cells_schema) and widens it: more components (each arm's summary, "
         'spread, count, SD, standard error, variance of the mean, and the contrasts), more units, reasons '
         'and conditions, the descriptors of a summary and the kinds of bound kept apart. Two switches '
         'rebuild the earlier forms: with include_interpretation_basis off it is exactly the form that '
         'existed before bases were added, with it on and include_covariance_interpretations off the form '
         'between, with both on the full form. The report check '
         '(forms/evolutionary_history_evidence_communication.py) accepts a declared form equal to any of the '
         'three. The basis is optional only for rows of records that never supplied one; where it was '
         'supplied the saved value is checked exactly, so it cannot be dropped. Whatever a field allows is '
         'narrowed per component: a basis only for the roles that component is calculated from (and those '
         'needed to decide it is valid), a covariance interpretation only on the cells that use that pair '
         'and forbidden on every other.\n'
         '3. A new kind of result is a new view of the same saved work. A view has its own record version, '
         'its own closed row form and namespace, and refuses a sheet whose saved version is not its own; it '
         'is not a second sheet. The rate store: LiteratureRateRepository projects the table-read sheets; '
         'LiteratureRateSourceProjection (source_projection()) the quoted-operand sheets and refuses '
         'populate (populate_native is inherited); LiteratureRateSourceDomainProjection '
         '(source_domain_projection()) is that view with one more field, the saved exact interval of each '
         'cell, where a sheet saved without the interval trace gives only what was saved (its point, or its '
         'threshold and relation, basis stored_cell) and a contrast never saved is never inferred; '
         'LiteratureRateSourceMeaningProjection adds, as quoted places, the endpoint, normalization and unit '
         'of each arm the cell rests on, reading the saved extraction and nothing else; a null there means '
         "only that the saved selection does not hold it, not that the publication omits it (the form's "
         'docstring). The meaning view is the one for a receiver whose judgement turns on the endpoint, '
         'normalization or unit; the plain or the domain view is enough when it needs only the numbers or '
         'the values they can take. The rate store makes its views only from itself (an exact type check in '
         'one copy, its provider and its ledger of operations in the other), so a family built on the base '
         'with another provider cannot be read through them; source_meaning_projection checks an '
         'operations_table attribute that no store of the library defines, so as the code stands the meaning '
         'view is built directly and not through that function. The perturbation store saves two versions '
         'from one operation (a point reading gives the point sheet, a reading with summary statistics the '
         'summary sheet); the point store hands a summary record to LiteraturePerturbationSummaryProjection '
         'when asked to read it and refuses to project it itself. The rate-observation store takes one '
         'operation whose form is a choice between the labelled-rows request and the curve request; '
         'LiteratureReportedCurveRepository has its own record version, row form (rate_grid_cells_schema) '
         'and namespace, and its component is a selector written as canonical JSON, not a name from a list, '
         'so a sheet saved under the first version is still read by the first rules. Where the store keeps '
         'its own custody, the views share the one table of saved operations (one key space, one replay) and '
         "each keeps its own table of received cells (the rate store's SOURCE_RECEIVED and "
         "SOURCE_DOMAIN_RECEIVED, the curve view's GRID_RECEIVED), so cells admitted in one form are not "
         'read as admitted in another. The meaning view names a received_table of its own, but the receipt '
         'methods it inherits use the attribute received, so as the code stands its receipts go to the '
         "domain view's table. validate_empty_return_family lets an Episode return nothing through a view, "
         "unless it holds sheets of the supported versions and none of the view's own: 'nothing was "
         "available' is told apart from 'asked through the wrong view'.\n"
         '4. A sheet carries the form it was saved under. The concentration-window, endpoint-signal, '
         'summary-precision and measurement-comparison stores keep their forms as exact literals '
         "(ORIGINAL_SCHEMAS, and the endpoint's request and row literals, whose comment says no scientific "
         'or current schema factory is called when the form compiler checks this type), save them in the '
         'payload and, on reading back, require the saved forms to equal the literals and to nest as they do '
         'in the calculator, so an older sheet is never reinterpreted by a newer form. The price: the '
         'literal and the factories must agree, or the sheets saved on one side stop reading. The coupling '
         'store saves a projection version beside the sheet; a payload that carries another version is '
         'refused (product_coupling_saved_projection_version_unsupported) and one saved before the field '
         'existed is projected the same way. The base rate store reads an exact old payload as it was saved, '
         'never upgraded or recalculated.\n'
         '5. A descriptor binds a store and its sheets to the form. implementation_descriptor '
         '(controlled-response and gel stores) holds the provider, the record version, the kind of evidence '
         '(reported_source or synthetic_fixture, anything else refused) and a SHA-256 of the row form; the '
         "gel's adds the versions of the image library and the schema checker. A caller that passes the "
         'descriptor it expects gets a store only if it is the same; a changed row form shows as a different '
         'hash. The descriptor and the kind of evidence are saved in the payload and in the signature of the '
         'work, so the same request under another descriptor is other work, and reading back requires the '
         "two to agree. In the controlled-response store's words the profile check binds the caller-declared "
         'execution profile, not publication truth. The kind of evidence is a property of the store, not of '
         'a request: a store for reported sources takes only primary sources and retained extractions, a '
         'store for fixtures only fixtures, and each row carries the origin (graph_derived or synthetic) so '
         'a receiver tells them apart. The gel read does not compare the saved descriptor with the libraries '
         'in use now.\n'
         'When to use which. A new reason or field that old rows can lack: add it to the list or behind a '
         'switch that rebuilds the old form (1, 2). A different kind of result over the same saved work: a '
         'new view with its own version and its own receipts (3). A form a report or a grader binds to, '
         'which must not move under sheets already saved: keep it as a literal saved with the sheet, or hash '
         'it into a descriptor (4, 5).\n'
         'Fixed numbers: none. The meaning view carries at most two meanings, one for each arm of a '
         'comparison.',
 'shows': 'from function_library.literature.literature_perturbation_summary_storage import '
          'perturbation_summary_cells_schema\n'
          'from '
          'function_library.literature.experimental_activity_evidence_literature_rate_observation_storage '
          'import LiteratureRateObservationRepository as rows, LiteratureReportedCurveRepository as curves\n'
          "full = perturbation_summary_cells_schema()['items']['properties']\n"
          'middle = '
          "perturbation_summary_cells_schema(include_covariance_interpretations=False)['items']['properties']\n"
          'first = '
          "perturbation_summary_cells_schema(include_interpretation_basis=False)['items']['properties']\n"
          'print(sorted(set(full) - set(middle)), sorted(set(middle) - set(first)))\n'
          "print('one table of operations:', curves.operations is rows.operations)\n"
          "print('received apart:', rows.received.name, curves.received.name)\n"
          "print('record versions:', rows.record_version, curves.record_version)\n",
 'runs': 'python',
 'with': ('LiteraturePerturbationSummaryProjection',),
 'seen_in': (('literature/literature_perturbation_summary_storage.py',
              'perturbation_summary_cells_schema: the two switches and the per-component narrowing; '
              'LiteraturePerturbationSummaryProjection: a versioned view that refuses another version'),
             ('literature/literature_perturbation_storage.py',
              'perturbation_cells_schema, the form the summary widens; populate chooses the record version '
              'by what was read; read hands a summary record to the view and project_cells refuses it'),
             ('forms/evolutionary_history_evidence_communication.py',
              'the report check accepts a perturbation summary form equal to any of the three the function '
              'builds'),
             ('literature/evolutionary_history_evidence_literature_assay_storage.py',
              "REASONS: the earlier reasons kept, the 'not_supplied' ones added after them, with the comment "
              'that says why'),
             ('literature/experimental_activity_evidence_literature_assay_storage.py', 'the same list'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'record_version per class; LiteratureRateSourceProjection refuses populate; '
              'LiteratureRateSourceDomainProjection adds reported_domain; an exact old payload read as '
              'saved; validate_empty_return_family'),
             ('literature/experimental_activity_evidence_literature_rate_storage.py',
              'the same views with SOURCE_RECEIVED and SOURCE_DOMAIN_RECEIVED beside the one OPERATIONS '
              'table'),
             ('literature/evolutionary_history_evidence_literature_rate_meaning_delivery.py',
              'the meaning view over the domain view; as the code stands it keeps the keyword-only '
              "permitted_record_refs of the custody copy, which this kind's fact_cells does not pass, so it "
              'is not reached through fact_cells'),
             ('literature/experimental_activity_evidence_literature_rate_meaning_delivery.py',
              'the meaning view; its received_table is named but unused (receipts go through the inherited '
              'received); source_meaning_projection reads an operations_table attribute no store defines'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_storage.py',
              'LiteratureReportedCurveRepository: its own record version, row form and selector components '
              'under one operation'),
             ('literature/experimental_activity_evidence_literature_rate_observation_storage.py',
              'the curve view shares OPERATIONS with the rows view and keeps GRID_RECEIVED; '
              'grid_projection() makes it once'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_storage.py',
              'ORIGINAL_SCHEMAS saved as original_schemas and compared canonically on read'),
             ('literature/experimental_activity_evidence_literature_concentration_window_storage.py',
              'the same literals'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              'the request and row forms as exact literals; read requires the saved forms to equal them and '
              'to nest'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_storage.py',
              'the same literals'),
             ('literature/evolutionary_history_evidence_literature_kinetic_summary_precision_storage.py',
              'ORIGINAL_SCHEMAS saved with the sheet; an older sheet is not reinterpreted by a newer form'),
             ('literature/experimental_activity_evidence_literature_kinetic_summary_precision_storage.py',
              'the same literals'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_storage.py',
              'ORIGINAL_SCHEMAS saved with the sheet and compared on read'),
             ('literature/experimental_activity_evidence_literature_measurement_comparison_storage.py',
              'the same literals'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_storage.py',
              'PROJECTION_VERSION and _projection_policy: an unknown version refused, a payload without one '
              'read the same way'),
             ('literature/experimental_activity_evidence_literature_product_coupling_storage.py',
              'the same policy'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_storage.py',
              "implementation_descriptor: the row form's hash and the kind of evidence; the store refuses an "
              'expected descriptor that differs'),
             ('literature/experimental_activity_evidence_literature_controlled_response_storage.py',
              "the same descriptor, part of the work's signature"),
             ('literature/literature_gel_storage.py',
              "implementation_descriptor with the image library's and schema checker's versions; _profile "
              "pairs the kind of evidence with a picture's source kind")),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_domains/rate_source_domain_cells_schema/a_richer_view_of_returned_cells_is_the_old_closed_form_with_one_closed_field_and_is_shown_by_the_old_display_and_one_table.py',
               "the domain view's form: the old closed form with one closed field"),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'what a row of any of these forms carries and keeps out'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'the reading back that a saved form has to keep passing'),
              ('literature/lessons/literature_perturbation_summary_storage/publish_covariance_meanings/what_was_said_of_each_covariance_is_saved_with_its_quotes_and_checked_again_on_reading_back.py',
               'the covariance interpretations the widest form allows, and how they are saved and checked'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store whose saved work the views share'))}
