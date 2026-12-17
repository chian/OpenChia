LESSON = {'topic': 'How precise a rate curve is: a request names each scalar wanted, and each cell keeps apart the '
          'spread of the reported numbers, the variation among separately fitted curves and the uncertainty '
          'of an estimator under a declared sampling model, saying what it rests on and why it is empty',
 'use_when': 'quoting a precision for a fitted curve from several repeated curves a source reports, when '
             'whether those curves are independent samples is not known from the source and a number must '
             'not borrow a covariance, an estimator or a sampling assumption that does not belong to it',
 'files': ('task.py',),
 'with': ('reported_curve_precision_selector_schema',
          'reported_curve_precision_request_schema',
          'reported_curve_precision_sheet_schema'),
 'shows': 'import hashlib, io, zipfile\n'
          'from function_library.literature.evolutionary_history_evidence_literature_rate_observation_inputs '
          'import read_reported_rate_grid\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_rate_observation_calculations '
          'import populate_reported_curve_precision\n'
          '\n'
          'def workbook(cells):\n'
          '    rows = {}\n'
          '    for address, value in cells.items():\n'
          '        rows.setdefault(int(address[1:]), []).append((address, value))\n'
          "    body = ''\n"
          '    for number in sorted(rows):\n'
          '        body += \'<row r="%d">\' % number\n'
          '        for address, value in rows[number]:\n'
          '            if isinstance(value, str):\n'
          '                body += \'<c r="%s" t="inlineStr"><is><t>%s</t></is></c>\' % (address, value)\n'
          '            else:\n'
          '                body += \'<c r="%s"><v>%s</v></c>\' % (address, value)\n'
          "        body += '</row>'\n"
          "    main = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'\n"
          "    rels = 'http://schemas.openxmlformats.org/package/2006/relationships'\n"
          "    office = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'\n"
          '    parts = {\n'
          "        '[Content_Types].xml': '<Types "
          'xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>\',\n'
          '        \'_rels/.rels\': \'<Relationships xmlns="%s"><Relationship Id="r1" '
          'Type="%s/officeDocument" Target="xl/workbook.xml"/></Relationships>\' % (rels, office),\n'
          '        \'xl/workbook.xml\': \'<workbook xmlns="%s" xmlns:r="%s"><sheets><sheet name="S1" '
          'sheetId="1" r:id="rId1"/></sheets></workbook>\' % (main, office),\n'
          '        \'xl/_rels/workbook.xml.rels\': \'<Relationships xmlns="%s"><Relationship Id="rId1" '
          'Type="%s/worksheet" Target="worksheets/sheet1.xml"/></Relationships>\' % (rels, office),\n'
          "        'xl/worksheets/sheet1.xml': '<worksheet "
          'xmlns="%s"><sheetData>%s</sheetData></worksheet>\' % (main, body)}\n'
          '    buffer = io.BytesIO()\n'
          "    with zipfile.ZipFile(buffer, 'w') as archive:\n"
          '        for name, text in parts.items():\n'
          '            archive.writestr(name, text)\n'
          '    return buffer.getvalue()\n'
          '\n'
          "curves = {'B': (10, 2), 'C': (11, 2.2), 'D': (9.5, 1.8)}\n"
          "cells = {'A1': 'Figure 3', 'B1': 'Enzyme Y', 'C1': 'rate', 'D1': 'umol/min', 'E1': 'uM'}\n"
          'for column in curves:\n'
          "    cells[column + '2'] = 'run ' + column\n"
          'for i, x in enumerate([1, 2, 4, 8, 16]):\n'
          "    cells['A%d' % (3 + i)] = x\n"
          '    for column, (v, k) in curves.items():\n'
          "        cells['%s%d' % (column, 3 + i)] = round(v * x / (k + x) * (1 + 0.01 * (i % 2)), 4)\n"
          'content = workbook(cells)\n'
          "label = lambda cell, text: {'cell': cell, 'expected_text': text}\n"
          "witness = lambda cell, text: {'kind': 'xlsx_label', **label(cell, text)}\n"
          "arguments = {'version': 'a105_reported_rate_grid', 'source_ref': 'source_' + 'a' * 24, "
          "'source_kind': 'primary_source',\n"
          "    'worksheet': 'S1', 'panel': label('A1', 'Figure 3'), 'subject': label('B1', 'Enzyme Y'), "
          "'native_rate_label': label('C1', 'rate'),\n"
          "    'curves': [{'header': label(c + '2', 'run ' + c)} for c in curves],\n"
          "    'points': [{'concentration_cell': 'A%d' % row, 'rate_cells': [c + str(row) for c in curves]} "
          'for row in range(3, 8)],\n'
          "    'rate_unit': {'code': 'umol/min', 'witness': witness('D1', 'umol/min')},\n"
          "    'concentration_unit': {'code': 'uM', 'witness': witness('E1', 'uM')},\n"
          "    'endpoint_relationship': {'status': 'unknown', 'witnesses': []},\n"
          "    'curve_sampling': {'status': 'unknown', 'assumption': 'none', 'source_claim': 'unknown', "
          "'witnesses': []}}\n"
          "request = {'version': 'a105_reported_curve_precision_request', 'fit_model': "
          "'unweighted_positive_km_mm', 'requested_components': [\n"
          "    {'scope': 'point', 'concentration_cell': 'A3', 'component': 'sample_sd'},\n"
          "    {'scope': 'estimator', 'estimator': 'mean_of_reported_curve_fits', 'component': 'Vmax'},\n"
          "    {'scope': 'estimator', 'estimator': 'mean_of_reported_curve_fits', 'component': "
          "'log_efficiency_standard_uncertainty'}]}\n"
          '\n'
          'def show(arguments):\n'
          "    grid = read_reported_rate_grid(content, arguments, artifact_ref='artifact_' + "
          'hashlib.sha256(content).hexdigest())\n'
          "    for cell in populate_reported_curve_precision(grid, request)['cells']:\n"
          "        print(cell['selector']['component'], cell['status'], cell['value'], "
          "cell['conditional_value'], cell['relationship_reasons'])\n"
          '\n'
          'show(arguments)\n'
          "arguments['curve_sampling'] = {'status': 'stipulated_sensitivity', 'assumption': "
          "'iid_reported_curve_vectors',\n"
          "                               'source_claim': 'not_established', 'witnesses': [witness('C1', "
          "'rate')]}\n"
          'show(arguments)',
 'runs': 'python',
 'says': 'populate_reported_curve_precision(extraction, request) takes the grid the second spreadsheet '
         'reader returned and a request, and returns a sheet with one cell for each scalar the request '
         'lists, and nothing it does not list. The request (reported_curve_precision_request_schema) is '
         "closed: a fit_model ('none' or an unweighted least-squares Michaelis-Menten fit with a positive "
         'Km) and a list of selectors, each a scope (point, curve, estimator, reported_curve_covariance, '
         'parameter_covariance, sensitivity, variance_term, grid) with the cell address or estimator it '
         "concerns and one component from that scope's own list. It is a choice of questions, not of "
         'numbers; a selector that names a cell outside the grid is refused outright, while a prerequisite '
         'that is not met empties only the cells that need it and says why.\n'
         'What the cells keep apart, which the instruction shown with this calculator asks for by name:\n'
         '- The spread of the reported entries at one concentration (point scope: mean, sample variance, SD, '
         "cv). The version over the whole row needs every entry; the 'available_point' version uses the "
         'entries that have numbers and says so.\n'
         '- The variation among separately fitted curves (estimator reported_curve_fit_distribution): the '
         'sample covariance of the parameter vectors fitted curve by curve. It describes the curves that '
         'were reported and assumes nothing about how they were sampled, so it is an ordinary value.\n'
         '- The mean of the fitted parameter vectors (mean_of_reported_curve_fits): its covariance is that '
         'spread divided by the number of curves.\n'
         '- A fit to the averaged observations (fit_of_point_means): its covariance is the sensitivity of '
         'the fitted parameters to each point mean, carried through the covariance of the curves, divided by '
         'the number of curves.\n'
         'The covariances of the last two (and the variances and variance terms built on them) hold only if '
         'the curves are independent samples, which the source usually does not say. They are therefore '
         'conditional: their number is returned in conditional_value, never in value; the status is '
         'conditional_scenario; the cell carries the key of the sampling model that was declared; and '
         'without a declared model (sampling unknown or conflicting) they are empty with '
         'sampling_model_unknown or sampling_model_conflicting. A declared model that the source supports '
         'and one only stipulated give the same numbers and different labels (see the reader). The variance '
         'of the log of the efficiency Vmax over Km is the covariance weighted by the gradient (1/Vmax, '
         '-1/Km); each signed term, the diagonal-only sum and the standard uncertainty can be asked for, and '
         'a negative total is empty with numerical_model_range.\n'
         'What each cell says it rests on: the unit; the formula as text; the keys of the measurements it '
         'used; the key of its estimator; the keys of the models it is conditional on; a cell key for the '
         'cell and a contribution key made only from measurements, estimator and models, so two cells that '
         'read the same estimator over the same data are recognised as one contribution and not two pieces '
         'of evidence; the count basis (distinct_reported_cells_and_columns_not_physical_preparations); and '
         "whether the numbers are source decimal arithmetic or computed from the fit's own floating-point "
         'operands (canonical_numeric_fit_operands_not_exact_fits). A cell that is empty gives its reasons '
         'in three lists: source_missing_reasons (the source lacks the point or count; entries that are '
         'blank, limits or non-detections are named here), relationship_reasons (the model, unit or sampling '
         'assumption is missing, or the numbers cannot meet the relation, such as a non-positive mean or '
         'response) and implementation_reasons (this code cannot read or compute it, such as a formula cell '
         'or a failed fit). The instruction says why they are separate: missing source information is kept '
         'distinct from unfinished implementation.\n'
         'What the sheet states it does not do: no physical preparation count and no covariance published '
         "with the source's estimate (both null); the concentrations are taken as fixed; and its remaining "
         'limits list that no typed binding, no overall quality or contradiction compilation and no '
         'correspondence with a target or final credit is made. It judges nothing.\n'
         "Fixed numbers: none takes a decision; the fit's settings are in the next lesson. The count minus "
         'one in each sample variance is the definition.',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_observation_calculations.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_rate_observation_storage.py',
              'the store hands each cell on in rows that add the sampling, the counts and the excluded '
              'uncertainties'),
             ('literature/literature_rate_observation_prompt.py',
              'render_grid_received shows ordinary and conditional values, the three kinds of limit and the '
              'shared estimators')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_calculations/populate_reported_curve_precision/a_fit_that_cannot_be_trusted_says_why_and_returns_no_number.py',
               'how each curve and the pooled curve are fitted, and when the fit is refused'),
              ('literature/lessons/literature_perturbation_calculations/populate_source_summary_restoration/how_precise_a_reported_mean_is_from_its_spread_and_count.py',
               'the same refusal to supply independence or a covariance that a document does not give, for '
               'printed summaries'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'a covariance belongs to its own estimator and measurements'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'where the sampling interpretation is recorded with its witnesses'))}
