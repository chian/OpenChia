LESSON = {'topic': 'The form that asks for a raw replicate comparison: the model names the table, the two groups and '
          'the statistical design from closed lists, and the cells that come back are a closed view whose '
          'references are never typed by the model',
 'use_when': 'building the request form and the returned view for a calculation whose result depends on a '
             "design choice (paired or independent groups, which model of the units) that the source's "
             'meaning decides and the numbers cannot',
 'files': ('task.py',),
 'with': ('rate_replicate_cells_schema',),
 'says': 'rate_replicate_population_schema is the form the model fills to have a raw table read and two of '
         'its groups compared. Every field is a reference, a text or a member of a closed list: the source '
         'reference, whether to use its original or its text representation, the kind of table, the '
         'delimiter, the subject and experiment the table is about, the reference and the test selection '
         "(each exactly arm, condition, endpoint and normalization, non-empty), the unit model ('none' or "
         "'iid_units') and the dependence ('unknown', 'independent' or 'paired_units'). There is no field in "
         "which a measured number could be written, so every number comes from the table's bytes.\n"
         'What the model decides here is the design, and it is what the instruction for this family asks it '
         'to decide: whether the units are matched pairs, independent groups or of unknown dependence, and '
         'whether the units may be taken as independent draws, from what the experiment means. The values '
         "'unknown' and 'none' are always allowed and leave the uncertainty cells empty with the reason "
         'named, while the descriptive cells are still filled; the instruction asks for IID-unit or IID-pair '
         'assumptions only when they are justified.\n'
         'rate_replicate_cells_schema is the form of what comes back: a list of cells, one per component '
         'asked, in which the sheet and evidence references are references to records of the store, the '
         "value is a number or null, the origin is always 'derived', the unavailable reason and the "
         'conditions are from closed lists, and a group is shown with whether it was observed. A reference '
         'in it is made by the store, never by the model.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/literature_rate_replicate_prompt.py',
              'the instruction that tells the model how to choose the dependence and the unit model, and '
              'what it may and may not claim from the cells'),),
 'leads_to': [('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'The request form every family of measurement builds, with places, quotes and meanings and no '
               'field where a number could be typed.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_calculations/summarize_rate_replicates/estimates_from_what_a_reader_kept_count_in_the_unit_the_design_names_and_use_only_a_whole_set.py',
               'What each choice of dependence and unit model gives: which standard errors are filled and '
               'which stay empty with their reason.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'How the table of individual measurements is read, including the unit and observation IDs '
               'against which a paired choice is checked.'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_replicate_storage/LiteratureRateReplicateRepository/a_saved_raw_rate_sheet_is_checked_against_its_table_by_counts_and_hashes_and_returns_only_the_requested_components.py',
               'The store that takes this request, saves the comparison and returns the cells in the closed '
               'form this lesson describes.'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "What every family's returned row carries beside its value, each family with its own closed "
               'form as this view is, and how numbers nobody asked for are kept out of a row.')]}
