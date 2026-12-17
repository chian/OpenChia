LESSON = {'topic': 'A saved extraction is checked by deriving again from what it kept, reading no source and doing no '
          'fitting',
 'use_when': 'checking later that a saved reading of a document still agrees with what the model selected '
             'and with the calculation inputs made from it, so that a result can be trusted without '
             'rereading the document or recalculating the science',
 'files': ('task.py',),
 'with': ('amount_selection_from_extraction', 'validate_amount_selection'),
 'says': 'Point: the reader of the amount family saves a rich extraction (each quote with its place, each '
         'number with its unit and keys, each meaning with its quotes, the covariance source and the roster '
         "of sources used) beside the model's own selection. validate_amount_extraction, "
         'amount_selection_from_extraction and validate_amount_selection check later that these three still '
         'belong together, with no source read and no cell calculated. The pattern, a saved sheet checked '
         'against what it answers, is in the lesson on the check of a saved sheet.\n'
         'validate_amount_extraction: the fields are exactly those of a closed list; each quote, meaning and '
         "number is checked as the reader's own saved form; for each amount the unit is parsed again from "
         'its raw text and must give the saved canonical unit, multiplier and reason; the value, status, '
         'bound, approximation, origin, measurement key, physical observation key, owner key and unavailable '
         'reason are derived again from the saved number and unit and must equal what is saved; a statement '
         'is required for every reported uncertainty that is not unknown or unreported; a covariance source '
         'must be whole and needs both amounts. The calculation inputs are then rebuilt from the extraction '
         '(the covariance converted again from the saved data) and must equal the saved ones, and must pass '
         "the calculator's own input check. The source roster must hold distinct non-empty references. It "
         'returns a detached copy.\n'
         'amount_selection_from_extraction recovers, from the saved extraction, the arguments the model '
         'originally filled; validate_amount_selection checks that those equal the selection saved with the '
         'request and that the set of sources named anywhere in the selection (including the covariance '
         'source) is exactly the saved roster. So what the model selected, what the reader derived from it '
         'and what the calculator was given cannot drift apart.\n'
         'Saved selections keep their original classifications, and unknown identities are never treated as '
         'aliases. Nothing here reads a source or fits a cell; each mismatch raises with a code and the '
         'field.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_amount_storage.py',
              'LiteratureAmountRepository.read calls both checks first when a saved sheet is read back, then '
              'checks the saved quotes against the sources held and every binding record against its '
              'quote'),),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_kinetic_validation/validate_saved_kinetic/a_saved_sheet_is_checked_against_what_it_answers_without_rereading_or_recomputing.py',
               'the pattern of a check of a saved sheet'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/a_saved_sheet_is_taken_again_on_a_replay_and_on_a_read_by_checks_each_family_chose_how_deep_to_make.py',
               'the store that calls these checks when it reads a sheet back'))}
