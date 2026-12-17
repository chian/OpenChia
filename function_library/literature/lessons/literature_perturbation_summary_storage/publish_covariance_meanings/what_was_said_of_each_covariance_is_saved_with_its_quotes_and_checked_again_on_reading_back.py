LESSON = {'topic': 'What the source said of each covariance is saved as a snapshot with its quotes as records, kept '
          'beside the cells that depend on it, and checked again on reading back with no source read and no '
          'arithmetic',
 'use_when': 'a number depends on a statement the source made about how two estimates relate (a printed '
             'covariance, a stated absence of correlation, or nothing), and the reader of the number must be '
             'able to see which statement was used, what supports it, and that nothing was added after the '
             'calculation',
 'files': ('task.py', 'episode.py'),
 'with': ('validate_covariance_meanings',),
 'seen_in': (('literature/literature_perturbation_source.py',
              'the first step: a covariance is a selection of a pair, its kind, its printed number and '
              'squared unit (or neither) and quotes that support it, with an optional basis for its '
              'interpretation'),
             ('literature/literature_perturbation_summary.py',
              'covariance_descriptors: the snapshot of the three pairs, made only when some covariance was '
              'deliberately qualified; populate_summary_restoration puts it on the sheet as '
              'covariance_descriptors'),
             ('literature/literature_perturbation_storage.py',
              'populate: where the support is published inside the one transaction that saves the sheet, and '
              'the bindings are kept on the saved payload'),
             ('literature/literature_perturbation_summary_storage.py',
              'perturbation_summary_cells_schema: the returned form allows a covariance interpretation only '
              'on the cells that use that pair (and forbids it on every other), and '
              'LiteraturePerturbationSummaryProjection.read calls the check')),
 'says': 'The path. A covariance is read as a selection of one pair of arms: its kind (a covariance of the '
         'means, uncorrelated, unknown), its number and squared unit where it is printed, its quotes, and '
         'optionally a basis for how it is to be interpreted (as the source reported, an inference the '
         'source supports, a conditional assumption, unresolved). covariance_descriptors(summary) makes of '
         'these, for each of the three pairs (reference with perturbed, reference with restored, perturbed '
         'with restored), one snapshot: whether the pair was selected or unreported, its kind (unknown if '
         'unreported), its basis, its variance status and its quotes. It makes the snapshot only when at '
         'least one covariance was given a basis; an input that qualified none acquires none, so a sheet '
         'made without it is unchanged. The snapshot holds meanings and never a numerical value.\n'
         'publish_covariance_meanings(extraction, sheet, publish) is called inside the transaction that '
         'saves the sheet. It checks that the snapshot on the sheet is the one the saved extraction gives, '
         'then saves each quote of each pair as a record of its own (a reference to a literature result, '
         "anchored on the quote's exact place and named by it, so the same quote is the same record) and "
         'writes onto each cell that depends on a pair, the variance of a difference, its two enclosure '
         'ends, and the shared-control covariance, a qualifier for each pair it uses: the snapshot of that '
         "pair, the references of its support and how the pair was used. The use is 'component unavailable' "
         "when the cell is empty, 'unknown covariance enclosure' when the pair's kind is unknown (the cell "
         "then holds an enclosure and no covariance was applied), and 'used selected covariance' otherwise. "
         'No arithmetic is done here.\n'
         'validate_covariance_meanings(saved, store), run when a saved sheet is read back, derives the '
         'snapshot again from the saved extraction, finds each support record in the store and compares it '
         "with the record the quote makes, and requires the bindings on the payload and every cell's "
         'qualifiers to equal what follows from them. A sheet saved without a snapshot must carry no '
         'snapshot, no bindings and no qualifier. A difference is refused with a named code. No source is '
         'reread and nothing is fitted.\n'
         'The cells say what the arithmetic used, and these records say what the source said and where; on '
         'reading back, a snapshot, binding or qualifier that differs from what the saved extraction gives '
         'fails the check.\n'
         'Fixed numbers: none.',
 'leads_to': (('literature/lessons/literature_perturbation_summary/populate_summary_restoration/the_summary_form_of_an_intervention_adds_what_spreads_counts_and_covariances_support_read_from_text_a_raw_table_or_a_figure.py',
               'where each covariance is used: the variance of a difference only as far as its covariance is '
               'known, else an enclosure'),
              ('literature/lessons/literature_perturbation_storage/LiteraturePerturbationRepository/one_call_saves_the_sheet_and_every_name_the_experiment_quotes_as_records_identified_by_where_they_were_quoted.py',
               'the one call whose transaction saves the sheet and these records together'),
              ('literature/lessons/literature_perturbation_summary_storage/perturbation_summary_cells_schema/a_closed_return_form_grows_beside_the_old_one_so_that_saved_sheets_keep_their_meaning.py',
               'the returned form, which allows a covariance interpretation only on the cells that use that '
               'pair'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'how deep the stores of other families make the checks of a saved sheet read back, beside '
               'this one, which derives everything again from the saved extraction'))}
