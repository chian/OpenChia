LESSON = {'topic': 'One call saves the sheet and each name the experiment quotes (the molecule, the arms, the '
          'endpoint, the condition) as records of their own, identified by where they were quoted, and one '
          'operation saves two kinds of sheet',
 'use_when': 'saving what was read from a paper about one experiment so that the things it names (what was '
             'assayed, the reference, perturbed and restored arms, the endpoint, the normalization, the '
             'condition) can be pointed to from other sheets and graders as records, the same quote giving '
             'the same record wherever it is read again',
 'files': ('task.py', 'episode.py'),
 'seen_in': (('literature/literature_perturbation_summary_storage.py',
              'the view that reads the sheet of the summary kind and the form of its cells; the base store '
              'hands it the sheet when its version is the summary one'),
             ('literature/literature_perturbation_inputs.py',
              'read_perturbation_inputs: the reader populate calls, with the literals each binding is made '
              'from'),
             ('literature/literature_perturbation_calculations.py',
              'populate_source_restoration and populate_source_summary_restoration: the two calculations '
              'populate chooses between by the version of what was read'),
             ('literature/literature_perturbation_operands.py',
              'where the saved sheets are read again and their cells handed to a grader as operands')),
 'says': "LiteraturePerturbationRepository is this family's subclass of the rate store: it sets the "
         'provider, the components, the binding fields and the record version, and writes populate, read and '
         'project_cells. What is particular to it is below; the shared rules (a source must lie in the '
         "Episode's scope, an Episode assigned a page may read only sources that descend from it, a saved "
         'sheet is read back without recomputing) are those of the store lessons; this copy of the store '
         "keeps no ledger of its own, custody being the scoped store's.\n"
         'Two kinds of sheet from one operation. populate reads the request (the reader refuses a bad one), '
         'then calculates by the version of what was read: a point reading gives the point sheet, saved '
         'under the point record version; a reading with summary statistics gives the summary sheet, saved '
         'under the summary record version. The origin of the numbers is what the reader found or, if it did '
         'not say, follows from the kind of source (a primary source reported, a retained extraction '
         'derived, a graph extraction graph-derived, a synthetic fixture synthetic). read of a summary '
         "record is handed to the summary view; the point store's own projection refuses a sheet of the "
         'other version, so each view serves one version.\n'
         'Every name becomes a record. For each of twelve binding fields the quote that names it (or null) '
         'is saved, in one transaction with the sheet: the molecule, the recipient and donor, the '
         'experiment, the three arms and the partner as references; the endpoint, the normalization and the '
         'intended change as terms; the condition as a context. Each carries its quote as its label and an '
         'accession made from the field and the exact place of the quote (source, artifact, start, end), so '
         'quoting the same words in the same place twice gives one record, and a null quote gives a null '
         'binding, never a default. When an assessment of the experiment is supplied, it names the '
         "experiment: the assay's identity then stays the same across alternate representations of the "
         'source, and the quoted label is kept in the extraction. The assessment is checked before anything '
         "is saved and recorded after, and the sheet it revises is added to the sheet's parents.\n"
         'The sheet itself is saved as one source record whose artifact is the canonical payload (the '
         'extraction, the cells, the bindings, the data source reference) with the request kept beside it, '
         'and whose parents are the sources read, their own parent sources (each checked to lie in scope), '
         "the experiment's source and the revised sheet. The result returned has the sheet's reference, its "
         'cells, the quoted interpretation of the assay and the design metadata. Reading back checks the '
         'saved sheet against its request and its input source, and the assessment where there is one, '
         'without reading a source again.\n'
         'Fixed numbers: none.',
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_rate_storage/LiteratureRateRepository/the_store_of_a_family_saves_once_reads_back_without_recomputing_and_hands_up_only_what_was_asked.py',
               'the store every family subclasses: scope, saving once, reading back without recomputing, '
               'handing up only what was asked'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'how the copy of the store this one subclasses differs: no ledgers of its own'),
              ('literature/lessons/evolutionary_history_evidence_literature_active_site_storage/LiteratureActiveSiteRepository/what_a_returned_row_carries_beside_its_value_and_how_numbers_nobody_asked_for_are_kept_out_of_it.py',
               "what a row handed up from a family's store carries beside its value, and how numbers nobody "
               'asked for are kept out of it'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'the returned form of the summary sheet, which widens the point form so that sheets saved '
               'earlier keep their meaning'),
              ('literature/lessons/literature_perturbation_assessments/current_assessments/a_judgement_of_one_experiment_rides_inside_the_sheet_it_was_made_with_and_only_the_current_head_of_its_revisions_counts.py',
               'the judgement of the experiment that populate checks before saving and records after, and '
               'how a revision names the sheet it revises'))}
