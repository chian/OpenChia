LESSON = {'topic': 'Checking a saved extraction of rates without reading any source: every derived field is worked '
          'out again from the saved spans and must equal what is stored, and the saved extraction must match '
          "the model's original selection exactly",
 'use_when': 'accepting a saved record of read operands from storage, where every value, status, unit and '
             "location must be the one the saved spans give and the record must be the one the model's "
             'selection produced',
 'with': ('validate_native_selection',),
 'files': ('task.py',),
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the same functions'),
             ('literature/evolutionary_history_evidence_literature_rate_storage.py',
              'the store calls both when a saved sheet is read back: the saved selection must equal the '
              "request's arguments, then both checks run"),
             ('literature/evolutionary_history_evidence_literature_experimental_contracts.py',
              'the validator of a rate extraction hands a native extraction (by its version) to '
              'validate_native_extraction'),
             ('literature/evolutionary_history_evidence_literature_completion_time_inputs.py',
              'uses the saved-number and saved-witness checks of this file for its own record'),
             ('literature/evolutionary_history_evidence_literature_active_site_inputs.py', 'the same')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the check of a saved sheet in general: what a check against saved material is and is not'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/the_rate_reader_reads_a_reference_and_a_test_arm_from_selected_spans_and_keeps_what_it_cannot_read.py',
               'the reader whose output these checks work out again'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'what a store checks when it reads a saved sheet back, and how deep each family made that '
               'read, from parts checked against parts to the calculator run again')),
 'says': 'A saved extraction carries both what the reader read and what was derived from it (value, unit, '
         'status, bound, locations, spread, count). The check does not trust the derived part: it works each '
         'field out again from the saved spans and refuses the record if one differs. No source is acquired '
         'and no model is called; the bytes were checked when the extraction was made.\n'
         'validate_native_extraction: the record has exactly its fields and the version of this reader; the '
         'roster of sources is non-empty, has no repeats and holds the main source; each saved witness has a '
         "span whose length equals its quote's bytes; an interpretation other than unknown, none or "
         'unspecified has a witness; each arm appears once; every row of a synthetic fixture has the '
         'synthetic origin; the meaning text in a row equals the quote of its witness; the location of the '
         "rate's number equals the position worked out from its selector; the value, unit, status, bound and "
         "approximate flag equal what the saved number and unit give; the uncertainty's magnitude and count "
         'are plain points, the spread and count worked out again equal the stored ones, a kind is '
         'unreported exactly when there is no magnitude, sd and sem have their quotes, and the unavailable '
         'reason of a spread is set exactly when a magnitude has no converted value; and the subject equals '
         'that of the first row only when the subject relation is same. It returns a copy.\n'
         "validate_native_selection: the model's original arguments are compared with what the saved "
         'extraction gives back once only what the model supplied is kept (the artifact reference the host '
         'added is dropped): the same input mode, source and kind of source; the same experiment, '
         'comparison, dependence and observation model with their quotes (each span with its quote); for '
         'each arm, each meaning, the identity, the number selector, the unit (a source-defined unit by its '
         'original definition), the uncertainty with its kind, magnitude, count, quotes and sampling basis; '
         'an arm the model left out must have no row; and the roster of sources must equal the main source '
         'plus every source the selection names. A difference is native_saved_selection_mismatch.\n'
         'Why both: the first says the record is consistent with itself; the second says it is the record of '
         'this selection, so a stored extraction cannot be swapped for another and still pass.\n'
         'Fixed numbers: none takes a decision of an Episode.'}
