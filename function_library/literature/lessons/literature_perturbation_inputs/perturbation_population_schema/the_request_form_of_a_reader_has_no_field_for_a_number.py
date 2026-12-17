LESSON = {'topic': 'The form a model fills to have a reader run holds places, quotes and meanings from fixed lists, '
          'and no field where a measured number could be typed',
 'use_when': 'designing the closed form a model fills when it asks code to read measurements from a '
             'document, so that the model can say where a number is and what it means but never how much it '
             'is',
 'files': ('task.py', 'episode.py'),
 'says': 'perturbation_population_schema() is the closed form of one reader call, and every family has its '
         'own of the same shape (<family>_arguments_schema or <family>_population_schema in its _inputs.py). '
         'No field may be added, and the base fields are all required (this one adds two optional parts: an '
         'assessment of the experiment, and arm summaries read from printed number spans in place of a data '
         'file). What it holds: the source reference and, where the numbers sit in a retained data file, '
         "that file's reference; the kind of source (a primary source, a retained extraction, a graph "
         'extraction, a synthetic fixture); each literal the experiment needs (the molecule, the arms, the '
         'endpoint, the normalization, the condition and so on) as a quote with its exact place, or null; '
         "each interpretation as one value of a fixed list in which 'unknown' is always a choice; and the "
         'quotes that support those interpretations. Where a number is printed in text, the form takes a '
         'selector, never a value: the passage that holds it, the character positions of the numeral inside '
         'it, and the place of its unit. The kinetic form shows how far this goes: the count of repeats is '
         'selected as the printed numeral (digits or an English cardinal); the spread keeps apart its '
         'statistic (sd, sem, ci, unspecified, unreported), its unit, its confidence level, its count, what '
         'was repeated (biological preparations, technical measurements, unspecified) and what the estimate '
         'summarizes (a fit to an averaged curve, a spread between fitted parameters, unknown), each with '
         'its own quotes; and the relationships a comparison needs (same molecule and construct, same '
         'parameter definition, separately assayed substrates, conditions reported or common) are stated '
         'meanings with quotes, which the calculator later requires before it compares anything.\n'
         "Why: the form is where the model's part ends. It can say where and what; it has no way to say how "
         'much, so a number reaches a calculation only from the bytes of a source. A missing arm or a '
         "missing meaning is a null or an 'unknown', which the calculator turns into an empty cell with its "
         'reason, never a default.\n'
         'Fixed numbers: none.',
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader that takes this form: each witness checked against the source bytes and each '
               'number read from them'),
              ('literature/lessons/literature_perturbation_summary/populate_summary_restoration/the_summary_form_of_an_intervention_adds_what_spreads_counts_and_covariances_support_read_from_text_a_raw_table_or_a_figure.py',
               'the optional part of this form that selects printed means, spreads and counts arm by arm, '
               'and what each selected number must be'),
              ('literature/lessons/literature_perturbation_assessments/current_assessments/a_judgement_of_one_experiment_rides_inside_the_sheet_it_was_made_with_and_only_the_current_head_of_its_revisions_counts.py',
               'the optional judgement of the experiment this form carries, and how it is checked, saved and '
               'revised'),
              ('literature/lessons/literature_figure_inputs/figure_population_schema/the_request_holds_references_and_quoted_words_and_the_design_is_in_closed_words_that_each_allow_not_knowing.py',
               'the same kind of request form for a reader of a picture, with the selections in a retained '
               'file and every meaning a closed list that can say it is not known'))}
