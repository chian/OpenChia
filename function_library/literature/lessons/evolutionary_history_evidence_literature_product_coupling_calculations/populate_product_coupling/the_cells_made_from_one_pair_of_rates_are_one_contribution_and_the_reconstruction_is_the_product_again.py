LESSON = {'topic': 'The cells made from one pair of rates share contribution keys, and the reconstruction of the '
          "product rate carries the product's own key, so a derived representation is marked as no new "
          'evidence',
 'use_when': 'producing several derived numbers from the same two measurements (a ratio, a fraction, the '
             "same fraction as a percent, a difference from the authors' figure, a reconstruction of an "
             'input) where a later step that adds up evidence must not count them as separate measurements',
 'files': ('task.py',),
 'says': 'Point: the cells that come from one pair of rates are not separate evidence, and each says so by '
         'its contribution_key. Cells that share a key are one contribution. In the library no later step '
         'counts by this key: the store checks it once when a saved sheet is read (below) and hands it up in '
         'every row, for a step that adds up evidence to count by.\n'
         "How the keys are made. A native cell (the product rate, the cofactor rate, the authors' coupling "
         "percentage) has the key of the printed number's own byte span in its source, so a number reached "
         'by two routes is one key. The ratio has a key made from the dependency keys of both rates. The '
         "productive fraction, its percent and the difference from the authors' percentage share one key, "
         'made from that pair and the key of the stoichiometric account, so a different account gives a '
         'different key. The reconstruction (the ratio times the same cofactor rate) takes the key of the '
         'product rate itself, because it gives the original product rate back: it is the original product '
         'contribution and no independent check, and a saved sheet in which the two keys differ is refused '
         'when it is read. The variance of the ratio, the variance of the fraction and its standard '
         'uncertainty share a third key, made from the pair and the source of the covariance, because they '
         'are one calculation. Where there is no printed number to key from, the key is made from the '
         "component's name and its input keys, so an empty cell still has one.\n"
         "Each cell also lists input_measurement_keys, the measurements it depends on: the printed number's "
         "key and the keys of the passages the model named as that quantity's dependencies. A quantity's "
         'physical-identity passage has a key of its own.\n'
         'A ratio is refused outright when one printed number, or one physical identity passage, was chosen '
         'for both the product and the cofactor (reused_source_observation): one observation cannot be both '
         'the amount formed and the amount consumed. The sheet repeats, among its qualifications, that the '
         'ratio, fraction, percent and reconstruction reuse their measurements, and that variance and '
         'standard uncertainty are one contribution and not independent support.\n'
         'Where this matters: any calculator that derives several numbers from the same few measurements. '
         'Give each derived number the key of what it is made from, give a representation of an old number '
         '(a re-expression, a reconstruction) the key of that number, and carry that key in the cell.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_product_coupling_storage.py',
              '_validate_bindings: refuses a saved sheet whose reconstruction key differs from the product '
              "rate's key; the returned row carries the key and the measurement keys"),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              'the product rate and the cofactor rate of this family are the cells a compiled sheet may take '
              'as native received components')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_channel_calculations/populate_channel_components/a_derived_quantity_with_a_physical_meaning_is_filled_only_under_the_premise_the_source_states.py',
               'what the coupling cells themselves are: the descriptive ratio, the productive fraction under '
               'a stated stoichiometric account, and when a cell is kept conditional instead of filled'),
              ('literature/lessons/experimental_activity_evidence_literature_product_coupling_storage/product_coupling_cells_schema/the_two_native_rate_rows_enter_a_later_contrast_as_operands_by_their_measurement_keys_and_keep_their_own_reasons.py',
               'how the product and cofactor rows enter a later comparison as operands through their '
               'measurement keys, with their own reasons carried on'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'how a later calculation names cells of other sheets and decides that two operands are one '
               'measurement only from where their numbers were read')),
 'shows': 'import hashlib, json\n'
          'from function_library.literature.evolutionary_history_evidence_literature_product_coupling_inputs '
          'import read_product_coupling_inputs\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_product_coupling_calculations '
          'import populate_product_coupling\n'
          "ref = 'source_' + 'a' * 24\n"
          "FIELDS = ('experiment', 'organism', 'expression_host', 'molecule', 'construct', 'preparation', "
          "'partners', 'intended_change', 'substrate', 'product', 'product_identity_method', "
          "'product_conditions', 'cofactor_conditions', 'blank', 'calibration', 'normalization', "
          "'repetition', 'uncertainty', 'source_conflict')\n"
          "def cells_for(p_sentence, p_token, p_unit, c_sentence='NADPH consumption was 30.0 per min.', "
          "c_token='30.0', c_unit='per min', p_semantics='reported_point', known=False, covariance=None, "
          "cov_status='known'):\n"
          "    r_sentence = 'The authors report 40 percent coupling.'\n"
          "    nu_sentence = 'The reaction consumes one NADPH per product.'\n"
          "    text = ' '.join((p_sentence, c_sentence, r_sentence, nu_sentence))\n"
          '    raw = text.encode()\n'
          '    def span(s):\n'
          '        i = text.index(s)\n'
          "        return {'source_ref': ref, 'representation': 'original', 'start': i, 'end': i + len(s), "
          "'quote': s}\n"
          '    def interp(value, *spans):\n'
          "        return {'value': value, 'witnesses': [span(s) for s in spans]}\n"
          "    def quantity(sentence, token, unit, role, semantics='reported_point'):\n"
          '        i = sentence.index(token)\n'
          "        return {'number': {'witness': span(sentence), 'number_start': i, 'number_end': i + "
          'len(token)},\n'
          "                'quantity_label': span(sentence), 'unit': span(unit), 'endpoint_role': "
          'interp(role, sentence),\n'
          "                'measurement_semantics': interp(semantics, sentence),\n"
          "                'normalization': interp('per_assayed_molecule', sentence) if known else "
          "interp('unknown'),\n"
          "                'physical_identity': None, 'dependency_witnesses': []}\n"
          '    def rel(value):\n'
          '        return interp(value, r_sentence)\n'
          "    a = {'source_ref': ref, 'source_kind': 'synthetic_fixture', 'context': {n: None for n in "
          'FIELDS},\n'
          "        'quantities': {'product': quantity(p_sentence, p_token, p_unit, 'product_formation', "
          'p_semantics),\n'
          "                       'cofactor': quantity(c_sentence, c_token, c_unit, "
          "'cofactor_consumption'),\n"
          "                       'reported_coupling': quantity(r_sentence, '40', 'percent', "
          "'coupling_fraction')},\n"
          "        'relationships': {'source_pairing': rel('author_assigned'), 'same_molecule': rel('same' "
          "if known else 'unknown'),\n"
          "            'same_preparation': rel('same' if known else 'unknown'), 'normalization': "
          "rel('compatible' if known else 'unknown'),\n"
          "            'conditions': rel('matched' if known else 'unknown'), 'product_identity': "
          "rel('chemically_identified'),\n"
          "            'molecular_attribution': rel('unknown')},\n"
          "        'nu_cofactor_per_product': {'kind': 'interpreted_reaction_account', 'direction': "
          "'cofactor_per_product',\n"
          "            'status': 'fixed_model', 'exact_value': {'numerator': '1', 'denominator': '1'}, "
          "'witnesses': [span(nu_sentence)]},\n"
          "        'covariance_source_ref': None}\n"
          '    def read_source(r, rep):\n'
          "        return {'artifact_ref': 'artifact_' + hashlib.sha256(raw).hexdigest(), 'content': raw}\n"
          '    if covariance is not None:\n'
          '        keys = [read_product_coupling_inputs(a, '
          "read_source=read_source)['quantities'][r]['number']['measurement_key'] for r in ('product', "
          "'cofactor')]\n"
          "        body = json.dumps({'version': 'a105_product_coupling_covariance', 'order': ['product', "
          "'cofactor'], 'measurement_keys': keys,\n"
          "            'units': ['per_min', 'per_min'], 'basis': "
          "'joint_covariance_of_selected_rate_estimates', 'variance_status': cov_status,\n"
          "            'origin': 'synthetic', 'covariance': covariance}).encode()\n"
          '        first = read_source\n'
          '        def read_source(r, rep, first=first):\n'
          "            return first(r, rep) if r == ref else {'artifact_ref': 'artifact_' + "
          "hashlib.sha256(body).hexdigest(), 'content': body}\n"
          "        a['covariance_source_ref'] = 'source_' + 'b' * 24\n"
          '    return populate_product_coupling(read_product_coupling_inputs(a, '
          "read_source=read_source))['cells']\n"
          "P = 'Product formation was 12.0 per min.'\n"
          "c = cells_for(P, '12.0', 'per min', known=True)\n"
          "print(c['reconstructed_product_activity']['contribution_key'] == "
          "c['reported_product_activity']['contribution_key'])\n"
          "print(c['productive_fraction']['contribution_key'] == "
          "c['displayed_coupling_difference_pp']['contribution_key'])\n"
          "print(c['product_per_cofactor']['contribution_key'] == "
          "c['productive_fraction']['contribution_key'])",
 'runs': 'python'}
