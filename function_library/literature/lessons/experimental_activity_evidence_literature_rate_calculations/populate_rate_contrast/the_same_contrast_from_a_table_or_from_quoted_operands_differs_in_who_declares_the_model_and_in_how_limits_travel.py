LESSON = {'topic': 'One contrast of two reported rates, made from a table or from quoted operands: the table route '
          'lets the request pick the model and refuses mismatched arms, the quoted route takes the model the '
          'selection declared, reports pair problems as reasons, and carries printed limits on every cell',
 'use_when': 'a calculator of a measurement family is to serve two ways of reading the same experiment (a '
             'table whose columns are mapped, and passages quoted from the document with a meaning assigned '
             'to each) and the two must give one sheet of the same cells, while a printed limit, an '
             'approximate number or a missing unit on the quoted route must stay visible in the cells',
 'files': ('task.py',),
 'says': 'populate_rate_contrast turns an extraction into ten cells that compare a reference arm with a test '
         'arm of one experiment: each rate in a base unit, their difference, the retained fraction, the '
         'fractional decrease, a standard error for each arm and for the difference, and the signed profile '
         'log ratio with its bounded index. It is the rate of the endpoint that was measured on the '
         'preparation that was measured (oxygen consumption does not become product formation); the sheet '
         'holds no credit, no correspondence to the annotated target and no product-specific rate. This '
         'lesson says only how the two routes into it differ; what the cells are, and why an uncertainty '
         'cell is filled only under a declared assumption, is in the lessons it leads to.\n'
         'Table route (an extraction made by read_rate_table). The request names both arms and both '
         'conditions, and chooses dependence and observation_model. A row of a named arm under another '
         'condition, arms with different endpoints or normalizations, or rate units of different dimensions, '
         'raise (condition_mismatch, endpoint_mismatch, normalization_mismatch, '
         "incompatible_rate_dimensions): a table is mapped by the caller and a mismatch is the caller's "
         'error. Rows are found by their source identity, so the same row used under both arms, or two '
         'different rows with one identity, give conflicting_source_identity.\n'
         "Quoted route (an extraction of quoted operands; the store's populate_native calls it). The arms "
         "are the roles 'reference' and 'test', the condition is the one of the row itself, and there must "
         'be exactly one row for an arm (ambiguous_..._arm otherwise). Dependence and observation_model are '
         'not chosen here: the extraction carries the model its selection declared with the quoted passages, '
         "and a different value passed in is refused (native_model_selection_mismatch). The pair's problems "
         'are reasons on the cells instead of errors: an endpoint or normalization the source does not state '
         'to be the same, one quoted observation used for both arms (reused_source_observation), rate units '
         'of different dimensions (incompatible_rate_dimensions), and a number printed with no unit '
         '(source_rate_unit_unreported). A cell keeps the origin of its row only while the unit multiplier '
         "of the source is one, and is marked 'derived' otherwise.\n"
         'Printed limits and approximate numbers. On the quoted route every cell carries threshold, bound '
         '(none, lt, le, gt, ge) and approximate, whether or not native_bound_version is given: a rate '
         'printed as a limit keeps its limit in threshold and bound and has no value, a standard error is '
         'never approximate, and a derived cell is approximate when either rate is. native_bound_version '
         'names the version of the interval arithmetic (only the quoted route may name it; any other version '
         "is refused as unsupported_native_bound_version). When it is named, the pair's reason is taken "
         "first from the pair's relationship and afterwards from the arms (without it, the other way round), "
         'and the contrast cells are filled or bounded by native_domain_trace, which the result keeps as '
         'native_bound_arithmetic. Without that version the cell arithmetic infers no bound from a limit.\n'
         'Choosing between the routes: use the table route where a table exists whose columns map to the '
         'fields and the request should decide the model; use the quoted route where the numbers are taken '
         'from passages of the document, because there each number is tied to the exact passage it came from '
         'and the model is part of the selection that is saved with the sheet.\n'
         "Fixed numbers: none takes a decision. The unit multipliers are the units' definitions, and the "
         'cells are judged elsewhere.',
 'shows': 'from function_library.literature.experimental_activity_evidence_literature_rate_reader import '
          'read_rate_table\n'
          'from function_library.literature.experimental_activity_evidence_literature_rate_calculations '
          'import populate_rate_contrast\n'
          'head = '
          "'subject\\texperiment\\tarm\\tcondition\\tendpoint\\tnormalization\\tvalue\\tunit\\tuncertainty_kind\\tuncertainty_magnitude\\tcount\\tsampling_basis\\torigin'\n"
          "wild = 'E1\\tX1\\twild\\tpH7\\tNADH oxidation\\tper "
          "mg\\t10\\tumol/min\\tsd\\t1.0\\t4\\tunspecified\\tsynthetic'\n"
          "mutant = 'E1\\tX1\\tmutant\\tpH7\\tNADH oxidation\\tper "
          "mg\\t2500\\tnmol/min\\tsd\\t0.5\\t4\\tunspecified\\tsynthetic'\n"
          "table = {'source_ref': 's', 'artifact_ref': 'a', 'text': '\\n'.join([head, wild, mutant]), "
          "'representation': 'synthetic_fixture', 'delimiter': '\\t'}\n"
          "extraction = read_rate_table(table, expected_subject='E1', expected_experiment='X1')\n"
          "arms = dict(reference_arm='wild', test_arm='mutant', reference_condition='pH7', "
          "test_condition='pH7')\n"
          "cells = populate_rate_contrast(extraction, **arms)['cells']\n"
          "print(cells['rate_difference']['value'], cells['retained_fraction']['value'], "
          "cells['reference_mean_se']['unavailable_reason'])\n"
          "cells = populate_rate_contrast(extraction, dependence='independent', "
          "observation_model='independent_normal_groups', **arms)['cells']\n"
          "print(cells['difference_se']['value'], cells['source_signed_index']['conditional_on'])",
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_storage.py',
              "populate runs read_rate_table and then this function with the request's own dependence and "
              "model; populate_native passes the roles 'reference' and 'test', the row's own conditions, the "
              "selection's model and the bound version of the interval arithmetic"),
             ('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'native_pair_reason: the relationship of endpoint and normalization and the reuse of one '
              'quoted observation'),
             ('literature/experimental_activity_evidence_literature_rate_domains.py',
              'native_domain_trace and apply_native_domains, which this function ends with on the quoted '
              'route'),
             ('literature/experimental_activity_evidence_literature_rate_reader.py',
              "read_rate_table: the table route's reader, which filters nothing and averages no repeated "
              'arm')),
 'leads_to': [('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/a_rate_contrast_of_two_arms_keeps_every_assumption_it_was_not_given_as_an_explained_empty_cell.py',
               'what the ten cells are and what empties each of them, in the same calculator built for the '
               'other kind of evidence'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_calculations/populate_rate_contrast/the_evidence_that_two_rates_differ_is_a_profile_over_two_unknown_variances.py',
               'how the last two cells, the signed profile log ratio and its bounded index, are worked out '
               "from each arm's spread and count"),
              ('literature/lessons/experimental_activity_evidence_literature_rate_domains/native_domain_trace/a_printed_limit_stays_a_limit_through_the_arithmetic.py',
               'how a printed limit on an arm becomes an exact interval that gives the contrast cells a '
               'bound when native_bound_version is named'),
              ('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store whose populate_native calls the quoted route, saves the sheet once and hands up '
               'only the cells a parent asked for')]}
