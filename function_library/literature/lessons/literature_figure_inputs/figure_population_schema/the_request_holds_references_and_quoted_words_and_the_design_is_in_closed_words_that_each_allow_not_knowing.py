LESSON = {'topic': 'The request form of the bar reader holds references and quoted words and no number; the design of '
          'the experiment is stated in closed words, each list with a member for not knowing, and checked '
          'for agreement with itself',
 'use_when': 'designing the form an Episode fills to have a picture measured, where the Episode must say '
             'what the bars are, how they were repeated and what spread was printed, and must be able to say '
             'it does not know without being made to guess',
 'files': ('task.py',),
 'says': 'Point. figure_population_schema() is the closed form of one call to the bar reader: five fields, '
         'all required, no others. It holds where things are and what they are called, never how large '
         "anything is, and a design written in words from fixed lists that always include a way to say 'not "
         "known'.\n"
         'The request. source_ref (the paper), data_source_ref (the retained file that holds the picture '
         'selections), source_kind (primary_source, retained_extraction, graph_extraction or '
         'synthetic_fixture), literals (ten named places, each null or one quoted span: source, '
         'representation original or text, start, end and the quoted words) and interpretation_witnesses (a '
         "list of quoted spans that support the Episode's interpretations). There is no field for a pixel "
         'row, a colour, an axis point or a measured value: the selections are in the data file, and the '
         'value comes out of the picture. The reader checks each quote of the request against the bytes at '
         'its span and refuses one that differs.\n'
         'The design in the data file. Its words are checked by the reader and again by the store when it '
         'reads the sheet back. arrangement says how the catalysts of the two arms stand '
         '(coexisting_sequential_catalysts, coexisting_complex, single_molecule, unresolved); contrast_kind '
         'what the two bars differ in (source_representation, partner_swap, other, unreported); '
         'endpoint_scope what the endpoint is (coupled_final_product, direct_subject_step, binding, '
         'indirect_response, unreported); normalization_basis how the values were normalized '
         '(reported_relative_turnover, arbitrary_signal, concentration, unreported); measurement_relation '
         'whether the two bars are one physical measurement (same_physical_measurement, '
         'distinct_physical_measurements, unresolved). Each repeat holds the printed count, a kind '
         '(biological, technical, unknown), the count of independent preparations (a positive whole number '
         "or null), the kind of spread (SD, SEM, CI, unspecified, unreported) and a status for the spread's "
         'number that is not_extracted, or unreported when no spread was printed.\n'
         'Why built so. A design word is a meaning, and the quotes in a request show only that the words are '
         'in the source, not that the Episode read them right. So each list has its member for not knowing '
         '(unresolved, unreported, unknown, null), and an Episode that cannot tell says so; the bar is still '
         'measured, and the design travels with every row handed up, so whoever takes the cells sees what is '
         'unknown instead of a guess. Two agreement rules keep the file from contradicting itself: the '
         'second repeat is present exactly when the second picture is, and a spread printed or not decides '
         "what the number's status may be. The spread's number has no field at all, so a bar's pixel "
         'interval can never be read as a printed spread.\n'
         'A designer building another reader of a display takes the shape: references and quoted spans in '
         'the request, the picture selections in a retained file the request names, each meaning a closed '
         "list that includes 'cannot tell', and a check that the parts which must agree do.\n"
         'Fixed numbers: none.',
 'seen_in': (('literature/literature_figure_inputs.py',
              'read_figure_inputs checks the data file against these lists (_recipe, _repeat, _image); '
              'LITERAL_FIELDS and the enumerations are the words of the form'),
             ('literature/literature_figure_storage.py',
              '_design_schema and _repeat_schema write the same lists again for the rows the store hands up '
              'and for reading a sheet back'),
             ('literature/experimental_activity_evidence_literature_assay_inputs.py',
              '_witness_schema: the quoted span every quote of the request takes')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               "what the reader does with this request: reads the bar from the picture's bytes on the "
               "Episode's nominations and returns an interval conditional on them"),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the pattern of the request form of a family, of which this is the form for a display'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/relative_signal_source_arguments_schema/a_printed_figure_value_is_typed_by_the_episode_as_a_quote_of_a_region_of_its_own_view.py',
               'the other way to take a number from a picture: the Episode types the printed value as the '
               'quote of a region of its own view, kept as its interpretation'))}
