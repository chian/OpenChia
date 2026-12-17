LESSON = {'topic': 'When a source prints a quantity more than once or offers several ways to read the whole '
          'experiment, every reading is read from the bytes and kept, one stands for its arm only for a '
          'reason the source states, each nominated way and each nominated pair of arms is worked out apart, '
          'and a cell is called unaffected only when every way gives the same cell resting on the same '
          'readings',
 'use_when': 'reporting results of an experiment whose readings are not all settled (a number in the text '
             'and a bar in a figure, a value under two normalizations, a covariance for only part of the '
             'arms), so that the parent can tell which cells hold whichever reading is taken and which '
             'depend on a choice nobody has made, without code picking the first, the best-looking or the '
             'average, crossing the alternatives, or treating them as independent experiments',
 'files': ('task.py', 'episode.py', 'messages/final_to_parent.py'),
 'with': ('validate_controlled_response_population',),
 'says': 'The point. populate_controlled_response(extraction) returns, side by side and each on its own, the '
         'final sheet (the four-arm contrast on the readings that stand), the partial sheet (made when no '
         "final one can be, with each unsettled arm masked), the local sheet (every reading's own raw cell "
         'and each nominated pair of arms), and one sheet for each compatible way of reading the whole '
         'experiment that the Episode nominated, each with its assignment of readings. It then lists apart '
         'the cells that do not depend on which way is taken (unaffected_components) from every cell of '
         "every way (conditional_components, with the way's index and what the cell rests on). It chooses "
         "nothing, averages nothing and combines nothing; the arithmetic is the calculators'. The family's "
         'instruction is the reason: an equal number, a shared paper or a common figure does not establish '
         'identity; a reading the source designates must be supported by its statements, and a nomination is '
         'not authority; compatible, unknown and conflicting alternatives are returned separately, with no '
         'set of combinations, no preferred alternative and no independent multiplication; a supported '
         'partial difference is kept when its variance is unknown, and local support does not establish the '
         'whole experiment.\n'
         'When this much is not needed. Where every quantity is printed once, the five added lists of the '
         'form are empty, only the base scope is read, no decision among readings is made, the final input '
         'is the four primary readings, there are no ways to compare, and every final cell that holds a '
         'value is unaffected.\n'
         'The path, step by step.\n'
         '(1) The form (controlled_response_arguments_schema). The plain four-arm form (source, images, the '
         'four arms each a reading or null, the relationships, the covariance with its bindings, the '
         'variance status and model) plus five required lists: companion_readings (more readings of an arm, '
         'each under a reading_key the Episode makes up), joint_reading_assignments (a reading for each '
         'role, null being the primary one, with an admissibility), joint_scopes (one per assignment, in '
         'order: its normalization, calibration, revision, covariance-scope and model-scope relations, its '
         'own covariance, variance status and model), reading_reconciliations (for a role with companions: '
         'how its readings relate, who designated which stands, and whether they share normalization, '
         'calibration, revision and model scope) and local_pair_assignments (a protein reading and a control '
         'reading of one condition, with their own admissibility, scope, covariance and variance status). '
         'Every relation is a value from a closed list in which unknown is always a choice, with its '
         'passages. The numbers in the form are places and recipes (character positions, pixel rows, colour '
         'bounds, a tolerance in pixels), never a measurement. The form is checked for names that resolve '
         'before any source is read, and a form that gives a role companion readings without a '
         'reconciliation for that role is refused.\n'
         '(2) The reading, in stages over one closed context (read_controlled_response_inputs). Every source '
         "the form names is fetched once through the caller's read_source callback, which alone decides who "
         'may read what; its bytes are hashed (one artifact handed back with two different contents refuses '
         'the call), every quoted passage is found again at its exact span, an image region proves only '
         'bytes and geometry (a crop that does not match its original, or a region outside the image, '
         'refuses the whole call), and a source not found, unreadable, timed out or ended early is recorded '
         'as unavailable, so the readings that rest on it carry source_dependency_unavailable while a '
         'refusal of access or any other error passes through; reading outside what was nominated is '
         "refused. The four primary roles are read, then the companions in the form's order, each in three "
         'stages: its science (five meanings, the protein arrangement, the context), its measurement (a '
         'number cut from the bytes at the nominated span, where only an exact literal gives a value, a '
         "printed 'less than', 'at most', 'greater than' or 'at least' becomes a bound, an approximate sign "
         'or a decimal a float cannot hold sets the approximate flag, a span that cuts a number short '
         "refuses the call, a unit the source defines must have the arm's own endpoint, and the place it was "
         "read is hashed into the reading's identity so one printed number read twice is one reading; or a "
         'bar handed to the figure reader), and its finish (the operand the calculator takes, with the '
         'printed spread kept beside it). Each stage value is stamped with its context, its reading and a '
         'frozen copy, and a later stage refuses one from another context or reading, or one changed since; '
         'the nominations and the relationships are frozen when the context opens, any later change of them '
         'refuses, the last stage refuses unless exactly the nominated arms, companion readings and scopes '
         'are handed in, in order, and a closed context refuses use. Then each covariance scope (the base '
         'scope of the four primary readings, each joint assignment, each local pair) is read, once per '
         'document, and bound to its readings.\n'
         "(3) Which reading stands for an arm. Code decides from the Episode's reconciliation, in order: the "
         'readings must be one science (every meaning established, the same canonical passage for each, the '
         'same protein arrangement; otherwise scientific_conflict, or unsupported_group_projection where a '
         'meaning is not established or the contexts differ); a conflicting authority or relationship is '
         'conflicting_authority; an unknown or conflicting normalization, calibration or revision is '
         'unsupported_group_projection. Then only: one reading stands (single); readings called '
         'exact_duplicate with identical exact values stand as the primary one (exact_equivalence); readings '
         "called same_reported_mean_and_display stand as the designated one when the source's authority "
         'names it, it is an exact printed value that is not approximate, and every other reading equals it '
         'or is an interval containing it (explicit_reported_mean_display), so a printed mean can stand for '
         'a bar whose interval holds it and a bar can never be designated. Readings whose value ranges '
         'cannot both be true are different_domains; anything else is unknown_authority, and no reading '
         'stands. Readings are never averaged or taken as replicates; the decision records '
         'same_representation_not_replication, conditional_digitization_not_sampling, '
         'source_explicit_reported_mean and mixed_original_origins_retained. The model-scope relation '
         "decides only whether the source's own model carries over.\n"
         '(4) The final and the partial input. If every standing reading is a primary one, the final input '
         'is made from the primary readings with the base covariance, keeping the model only if every '
         "settled role carries the source's model. If a companion stands, a final input exists only when a "
         'compatible joint assignment is exactly that choice, and then it uses that scope. A role whose '
         'decision is not ready is unresolved, unless its measurement cancels in the contrast and its '
         'readings are one science: what it is cannot change the effect. With an unresolved role no final '
         "input is made; the partial input is, with that role's operand replaced by a mask that carries no "
         'value and an identity made from the retained readings of the group (a real group, never an '
         'invented union), so every cell that does not need the role is still worked out. The partial input '
         "is not made when the group's readings differ in origin, lack identity or unit, or differ in "
         'science (partial_projection_state says which), and it is always made with no model, so its score '
         'and index stay empty.\n'
         "(5) The ways and the pairs. A joint assignment's admissibility is the Episode's statement made "
         'conflicting or unknown by a conflicting or unknown normalization, calibration or revision; only a '
         'compatible one becomes a way with its own calculator input, and every one is kept with its '
         'effective admissibility. A way is made without its covariance unless the covariance-scope relation '
         'is same, explicit_compatible or not_applicable, and without its model on the same terms for the '
         'model scope. A local pair is made whether or not the whole experiment has a final input, with its '
         'documents listed once and pointed at by index.\n'
         '(6) Sorting the cells. The candidate sheet is the final one, or the partial one when there is no '
         'final. A candidate cell is unaffected when it rests on no unresolved role, is not a conclusion '
         'across conditions while the projection is unresolved (from controlled_response_difference onward), '
         'holds a value (available, bounded or partial), and every way gives for that component an equal '
         'triple: the same cell, the same dependency record (the same readings by role and reading key, the '
         'same fields of them, the same covariance entries), and readings of the same meaning, context, '
         'arrangement, kind of source and method of measurement under the same relationships. So the same '
         'number read from text in one way and off a bar in another does not leave the cell unaffected. A '
         "second pass adds each primary reading's raw cell from the local sheet by the same test, so a real "
         'reading stays usable when no whole projection can be made.\n'
         '(7) What a cell rests on is what its arithmetic uses (_dependencies, also used by the store for '
         "the rows it hands a parent). An arm's response rests on that reading with all its fields; a "
         "condition's difference on its two arms; the effect on all four as scientific readings but only on "
         'the active ones as numbers, so a canceled control is a scientific and not a numeric dependency; '
         "the variance, standard uncertainty and precision on no reading's value, only on each active "
         "reading's relation, approximate flag, unit, status, origin and whether it has a digitization "
         'interval, with the covariance document, the measurements the active terms require and their '
         "variables' positions; the score and index on the active readings with all their fields, the "
         "covariance and the model's readings (the same active readings). The record also lists the readings "
         'it rests on that are missing or have a meaning not known. A variance does not move when a value '
         'moves, and a record that listed the value would say it does.\n'
         '(8) Every saved piece is checked by rebuilding it. validate_controlled_response_extraction checks '
         'the saved roster of sources, the images and every witness against the nomination, re-derives each '
         'text number and unit, recomputes each bar from its retained pixel runs in exact fractions, and '
         "then validate_controlled_response_saved_science runs the reader's own stages again over a context "
         'that serves only retained passages and covariance text (hashed against its source) and holds no '
         'provider and no decoded picture; any difference raises with a code that names the field. It '
         'confirms that what was saved is what that reading of that nomination gives; it does not compare '
         'the quotations with the bytes again. populate_controlled_response runs it first; the store runs it '
         'every time a saved sheet is read. validate_controlled_response_local_sheet and '
         'validate_controlled_response_population check a saved sheet or population against its closed form '
         'and rebuild it, requiring the same sorted JSON. This works because the saved record keeps '
         'everything the rebuild needs and every step is deterministic; where only a sheet is read back and '
         'the arithmetic must not be repeated, the other design is a check field by field. In the library as '
         'it stands no file calls validate_controlled_response_population, and no file reads '
         'unaffected_components: the store keeps the whole population in its saved payload, checks it on '
         'reading back against its closed form only, and hands a parent rows made from the local sheet, the '
         "final sheet and the ways' conditional cells.\n"
         'Two kinds of evidence. The evolutionary-history and experimental-activity copies of the reader, '
         'its stages and the population are the same code statement for statement, each binding its own '
         "kind's sibling modules. The one difference in what they do reaches through the figure reader each "
         'binds: the experimental-activity one reads an axis tick quoted with an approximation word directly '
         "before the number ('about 9') at the number and calibrates the axis on it, and its extraction "
         'check accepts that, while the evolutionary-history one records the tick as unsupported and the bar '
         'gets no number; that choice and when a designer wants it are taught with the figure reader.\n'
         "Fixed numbers: none takes a decision of an Episode. Four roles are the contrast's arms; the "
         "positions in the calculator's twelve cells where a dependency changes kind (the first four arms, "
         'the next two conditions, the cross-condition cells from the seventh, the covariance from the '
         'eighth, the model from the eleventh) are what those cells are made from; a relation stated as '
         'conflicting needs two distinct passages, one that asserts needs one, and unknown needs none, which '
         "is what those words mean; a bar's edge is taken at the middle of its terminal pixel row, the "
         'geometry of a pixel, widened by the tolerance the Episode nominated.',
 'shows': 'from '
          'function_library.literature.evolutionary_history_evidence_literature_controlled_response_source_inputs '
          'import read_controlled_response_inputs\n'
          'from '
          'function_library.literature.evolutionary_history_evidence_literature_controlled_response_population '
          'import populate_controlled_response\n'
          'def selection_for(legend_rate):\n'
          '    text = ("Enzyme E at 25 C, rate per mg. Protein present: 5.0 umol/min. Empty vector: 1.0 '
          'umol/min. "\n'
          '            "Legend: protein present " + legend_rate + " umol/min.")\n'
          '    def at(part, after=0, kind=True):\n'
          '        start = text.index(part, after)\n'
          "        found = dict(source_ref='@paper', representation='original', start=start, end=start + "
          'len(part), quote=part)\n'
          "        return dict(found, kind='text') if kind else found\n"
          "    unknown = {'value': 'unknown', 'witnesses': []}\n"
          '    def known(part):\n'
          "        return {'status': 'known', 'label': part, 'witnesses': [at(part)], 'canonical_witness': "
          'at(part),\n'
          "                'canonical_correspondence': {'value': 'same', 'witnesses': [at(part)]}}\n"
          '    def reading(arrangement, observation, number, after):\n'
          "        return {'source_kind': 'primary_source', 'context': dict.fromkeys(('subject', 'organism', "
          "'genotype', 'construct', 'preparation', 'experimental_system')),\n"
          "            'protein_arrangement': {'value': arrangement, 'witnesses': [at(number + ' umol/min', "
          'after)]},\n'
          "            'subject_construct': known('Enzyme E'), 'condition': known('25 C'), 'endpoint': "
          "known('rate'),\n"
          "            'normalization': known('per mg'), 'physical_observation': known(observation), "
          "'intended_factor_level': None,\n"
          "            'measurement': {'kind': 'source_literal', 'unit': at('umol/min', after, False),\n"
          "                'literal': {'status': 'exact', 'candidates': [{'witness': at(number + ' "
          "umol/min', after, False), 'number_start': 0, 'number_end': 3}], 'fragments': []}},\n"
          "            'reported_uncertainty': {'statistic': {'value': 'unreported', 'witnesses': []}, "
          "'magnitude': None, 'interval': None,\n"
          "                'unit': None, 'unit_relationship': unknown, 'confidence_level': None, 'count': "
          "None, 'repetition_basis': unknown, 'estimate_basis': unknown}}\n"
          "    no_target = {'status': 'unknown', 'label': None, 'witnesses': [], 'canonical_witness': None, "
          "'canonical_correspondence': unknown}\n"
          "    same = {'value': 'same', 'witnesses': [at('Enzyme E')]}\n"
          "    selection = {'version': 'controlled_response_source_selection', 'source_ref': '@paper', "
          "'images': [],\n"
          "        'arms': {'protein_condition1': reading('protein_present', 'Protein present', '5.0', 0),\n"
          "                 'empty_condition1': reading('empty_vector_control', 'Empty vector', '1.0', "
          "text.index('Empty')),\n"
          "                 'protein_condition0': None, 'empty_condition0': None},\n"
          "        'relationships': {'condition1_target': known('25 C'), 'condition0_target': no_target, "
          "'condition_levels_relation': unknown,\n"
          "            'subject_construct_across_conditions': unknown, 'condition1_control_application': "
          "{'value': 'matched_condition_control', 'witnesses': [at('Empty vector')]},\n"
          "            'condition0_control_application': unknown, 'control_reference_reuse': unknown, "
          "'nonintended_conditions': unknown, 'intended_factor': None},\n"
          "        'covariance': None, 'variance_status': unknown, 'model_kind': {'value': 'none', "
          "'witnesses': []},\n"
          "        'companion_readings': [{'reading_key': 'legend', 'primary_role': 'protein_condition1', "
          "'reading': reading('protein_present', 'Protein present', legend_rate, text.index('Legend'))}],\n"
          "        'joint_reading_assignments': [], 'joint_scopes': [],\n"
          "        'reading_reconciliations': [{'role': 'protein_condition1', 'relationship': {'value': "
          "'exact_duplicate', 'witnesses': [at('Legend: protein present')]},\n"
          "            'authority': {'status': 'not_established', 'reading': None, 'witnesses': []},\n"
          "            'normalization': same, 'calibration': same, 'revision': same, 'model_scope': same}],\n"
          "        'local_pair_assignments': [{'pair_key': 'p1', 'condition': 'condition1', 'protein': "
          "{'role': 'protein_condition1', 'reading_key': None},\n"
          "            'control': {'role': 'empty_condition1', 'reading_key': None}, 'admissibility': "
          "{'value': 'compatible', 'witnesses': [at('Empty vector')]},\n"
          "            'scope': same, 'covariance_selection': None, 'variance_status': unknown}]}\n"
          "    return selection, (lambda ref, representation: {'artifact_ref': 'artifact_paper', 'content': "
          'text.encode()})\n'
          "for legend in ('5.0', '6.0'):\n"
          '    selection, read_source = selection_for(legend)\n'
          '    extraction = read_controlled_response_inputs(selection, read_source=read_source)\n'
          "    decision = extraction['reconciliation_decisions'][0]\n"
          '    population = populate_controlled_response(extraction)\n'
          "    pair = population['local_sheet']['pairs'][0]\n"
          "    print(legend, decision['method'], decision['state'], extraction['projection_status'], "
          "population['unresolved_roles'],\n"
          "          sorted(row['component'] for row in population['unaffected_components']), "
          "pair['difference']['value'], pair['variance']['unavailable_reason'])",
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_controlled_response_population.py',
              'populate_controlled_response: the sheets side by side, the triple compared for each '
              'component, the second pass over the local raw readings; _dependencies cuts what a cell rests '
              'on by its position; _semantic is what each reading is; '
              'validate_controlled_response_population rebuilds and compares'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_source_inputs.py',
              '_schemas builds the form with its five lists (and the extraction, local and population forms, '
              'composed by embed); read_controlled_response_inputs drives the stages for every reading and '
              'scope; _reconcile decides which reading stands; _finish makes the final input, the partial '
              'input with _group_mask, each way through _owner_projection and each local pair; '
              'validate_controlled_response_extraction rebuilds a saved extraction'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'the stages: SourceContext and open_controlled_response_sources (sources opened once, passages '
              're-found at their spans, stage values stamped), read_controlled_response_arm_science, '
              'read_controlled_response_text_measurement, read_controlled_response_graph_measurement, '
              'finish_controlled_response_arm, read_controlled_response_covariance_document, '
              'bind_controlled_response_covariance_scope, finish_controlled_response_inputs, and '
              'validate_controlled_response_saved_science, which runs them again over retained facts'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_owner_calculations.py',
              'the calculator run for the final input, the partial input and each way; its _groups tells the '
              'reader which roles cancel and so need no reading settled'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_local_calculations.py',
              'the calculator of the local sheet; its _dependency is the base of every dependency record'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_calculations.py',
              'COMPONENTS: the order of the twelve cells the positions in _dependencies and in the sorting '
              'refer to'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_storage.py',
              'populate builds the read_source callback over its own sources (a representation it does not '
              'hold raises not found, so that source is recorded as unavailable), reads, populates and saves '
              'the whole population; read runs the extraction check; _component_rows hands up local, final '
              'and conditional rows with _dependencies'),
             ('literature/literature_controlled_response_prompt.py',
              'the instruction the Episode is given: identity, designation by the source, alternatives '
              'returned separately, local differences kept'),
             ('literature/experimental_activity_evidence_literature_controlled_response_population.py',
              'the same code for the other kind of evidence'),
             ('literature/experimental_activity_evidence_literature_controlled_response_source_inputs.py',
              'the same code for the other kind of evidence; the figure reader it binds is the one that '
              'reads a tick written with an approximation word at its number'),
             ('literature/experimental_activity_evidence_literature_controlled_response_inputs.py',
              "the same code for the other kind of evidence, joined to that kind's text and image custody, "
              'unit table and number, unit and spread readers'),
             ('literature/experimental_activity_evidence_literature_controlled_response_figure_inputs.py',
              '_literal accepts an axis tick quoted with an approximation word; the evolutionary-history '
              'copy does not')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_controlled_response_owner_calculations/populate_controlled_response_owner/a_controlled_response_is_summed_over_the_physical_measurements_its_arms_are_and_one_pair_of_arms_is_the_same_sum_cut_to_two.py',
               'the calculation every sheet here is made by, and the local pair as its cut-down variation'),
              ('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the plain reader of a family in one call, of which this reader is the staged form for a '
               'quantity printed more than once'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_source_inputs/validate_controlled_response_selection/a_form_whose_lists_name_one_another_is_checked_for_names_that_resolve_before_anything_is_read.py',
               'how the names between the five lists are checked before any source is read'),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_inputs/interpretation/a_meaning_becomes_an_identity_only_through_one_canonical_passage_that_is_stated_to_be_the_same.py',
               "how a meaning becomes the identity that 'one science' among readings is judged by"),
              ('literature/lessons/evolutionary_history_evidence_literature_controlled_response_source_inputs/embed/a_large_closed_form_is_built_from_smaller_closed_forms_embedded_under_a_prefix.py',
               'how a large closed form holds whole forms other modules define (the extraction holding a '
               'graph reading, calculator inputs and a sheet), each embedded under a prefix so the names of '
               'their definitions cannot collide'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               "the custody of images and quoted passages that this reader's source context takes from the "
               'reader of numbers printed in images'),
              ('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               "how a nominated bar becomes a reading, and the one line where the two kinds' readers differ "
               'and when a designer would make that choice'),
              ('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the other way to check a saved result: field by field with no rebuild, for where the '
               'arithmetic must not be repeated'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               'how the cells and what each rests on reach the parent as rows, with numbers nobody asked for '
               'kept out')]}
