LESSON = {'topic': 'A view copies the numbers asked for from the stored rows and computes none; a number that could '
          'not be had is null or listed with a reason from a closed list, never a zero; a request that could '
          'not be filled becomes a typed entry, never a gap; and code works out the state of the whole reply',
 'use_when': 'a receiver is handed part of an already graded or calculated result, and must be able to tell '
             'a measured zero from a number that could not be measured, a request that found nothing from '
             'one that was never made, and a reply that is complete from one that is partial, without '
             'reading any free text',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'A view is a choice among numbers the grading or calculation already made: it copies the stored '
         'value, so the same row gives the same number to every receiver and nothing can differ between what '
         "was graded and what was shown ('select stored scalars and stored missingness; never recompute a "
         "number'). Three things are never allowed to look alike: a measured zero, a number that could not "
         'be had (it keeps a reason from a closed list), and something that was asked for and could not be '
         'delivered (it becomes an entry of its own that code can count). Nothing is merged, ranked, sorted '
         'or filled in on the way. What a number could not be is decided where the row was made; the view '
         'carries it.\n'
         '\n'
         'Where the reason of a missing number lives: the adjustments.\n'
         '- Beside the values, in a second list (pairwise BLAST, HMMER). projected_measurements goes through '
         'the names asked, in the order asked: a plain finite int or float is copied as {name, value}; '
         "anything else (missing, a bool, a text, NaN) goes to an 'unavailable' list as {name, reason}, "
         'never coerced. The four reasons are invalid_native_row, missing_input, incompatible_input and '
         'not_measured. Pairwise rows store the closed reason when the row is made (invalid_native_row for '
         'an invalid row; missing_input when the number belongs to a query_ or reference_ operand the row '
         'lacks; incompatible_input when the native status is partial; not_measured otherwise), and the view '
         "copies it. HMMER's graders write the reason in their own words, in the row's 'unavailable' or (for "
         "loci) 'availability' map, and the view maps those words to the closed kind, the first that fits: "
         "an invalid row or 'row_invalid' gives invalid_native_row; invalid, mismatch, conflict, "
         'incompatible or ambiguous gives incompatible_input; input, length, denominator, operand, metadata '
         'or trim gives missing_input; anything else gives not_measured, and the number is still listed. '
         'Storing the closed kind where the row is made, as the pairwise rows do, is the form to copy: the '
         'code that makes the row knows why a number is missing, while the mapping sorts a reason by looking '
         'for parts of words in a text. In both, the stored observation is made from every measure of the '
         'family, projected from the same row (the HMMER grading process writes them beside the requested '
         'ones; the pairwise publication projects them again for an HSP row, and a union row makes no '
         'observation), so what is stored does not depend on what was asked; the pairwise process records a '
         'failure when a requested number is unavailable, the HMMER process only lists it.\n'
         '- In the cell itself (both database views, protein structure, masking quantities). A database cell '
         'holds its value, a status, a reason, an origin, a pointer to the stored component it came from, '
         'its unit, and numerator, denominator and complete fields that keep what a fraction is a fraction '
         'of; a protein-structure cell holds its value, a state, a reason, a unit and an origin; a masking '
         'count holds its value, unit and missing reason, and a masking fraction its numerator, denominator, '
         'value and missing reason. The form ties them: in a database cell a null value must say status '
         'unavailable or incompatible and give a reason, and a present value must say available and no '
         'reason; in a protein-structure cell the state is present exactly when there is a value and no '
         'reason, a count must be a whole number from 0, and a coverage has a numerator not above a non-zero '
         'denominator. Since every database cell carries its own status, a row cut down to the cell names '
         'asked for has exactly those cells, and what is reported as failed is a requested row, not a '
         'requested number.\n'
         "- A pointer and a reason beside every empty field (the utility view's VDB kind): each sequence "
         'fact and the VDB identity carry pairs of a JSON pointer to the empty value and a closed reason '
         '(not_supplied, not_applicable, native_not_reported, native_row_invalid, sequence_symbol_invalid, '
         'sequence_length_conflict, supplied_binding_conflict, member_unresolved); a null with no reason is '
         "refused. Use this where 'not supplied', 'not applicable' and 'not reported' must be told apart.\n"
         '- A status on the whole row with nulls in its cells (MinHash): one fact for each returned row in '
         "the service's order; duplicates stay two facts, 0 is a reported zero, null a cell that was absent "
         'or unreadable; the row is ok, or partial when its identifier is missing or an error was diagnosed '
         'but some cell holds a value, or invalid when none does. Its counts give only the returned length: '
         'population_size and truncated are null and the schema allows nothing else, because the service '
         'does not say how many genomes it searched or whether it cut the list; an empty reply is a count of '
         'zero with a warning, not a finding that nothing is similar. A recalculated number sits beside the '
         "reported one with native_parameter_equivalence 'unestablished', never called the same quantity.\n"
         '- A status and one reason on each fact (BV-BRC): complete, partial or unavailable; a query fact, '
         'and a fact for each requested row of a row selection, is built even when nothing could be read, so '
         'the receiver is told what it asked for and why it has nothing (a feature or molecular selection '
         'whose own sheet is missing is refused instead). The reason for a failed reading is one word taken '
         "from the reading's failure codes in a fixed order of precedence (transport_incomplete, "
         'native_partial_results, incompatible_input, native_format_unverified, population_conflict, then '
         'native_value_invalid). A missing value says how it is missing: not_selected, native_field_absent, '
         'native_null, unrepresentable_numeric_value, native_value_invalid; a named row that is not there '
         'gives requested_row_absent. A facet fraction exists only when the count is available and exact, '
         'the total positive and the bucket valid, else it is null with a reason; a unit no record supplies '
         "has basis 'unknown' and is not guessed.\n"
         '\n'
         'What becomes of a request that could not be filled.\n'
         '- A failure record (both database views): a named record key with no row does not stop the others; '
         'it is added to the failures with stage projection, the code ..._selector_unavailable, the detail '
         'explicit_row_missing and a pointer to the place in the selector that named it. A window reports '
         "the family's total rows and next_offset, null when the window reached the end, so a receiver can "
         'walk the rows. The pairwise and HMMER grading processes record a missing named key as a selection '
         'failure the same way.\n'
         "- A 'missing' entry (utility): the request as asked with a reason (result_unavailable, "
         'selection_unavailable, field_unavailable, artifact_unavailable, saved_data_unavailable, '
         'prepared_database_unavailable; the VDB kind adds its own request kinds). A reported empty is a '
         'delivered fact: a path section reported with no row, or an enumeration that came back with zero '
         'rows, fulfils the request; only a section never reported is missing. A failure is kept when it '
         'concerns no record, a selected record, or a row that never became a record because it failed to '
         'parse or to associate, so a failure that could not be selected by ordinal is still said; the '
         'masking view, below, keeps only failures about no record or a selected one.\n'
         '- A typed failure (masking): there is no missing list; each unfilled selection becomes a failure '
         'of a closed stage and a code naming it (requested_input_record_absent, '
         'saved_masking_sheet_unavailable, saved_masking_components_unavailable, '
         'requested_artifact_unavailable, requested_statistics_unavailable, '
         'requested_statistics_field_unavailable and others), with the file and record it concerns. failure '
         "builds each through the contract's own check, so a bad stage is refused when the failure is made; "
         'unique_failures keeps the first of equal rows, since one failure can arrive from several saved '
         'records; failures naming a record the receiver did not select are dropped. The parent reads one '
         'list for everything that went wrong, while reading the output or while answering.\n'
         '- A row that says so (protein structure): a member asked for and not there comes back as a row '
         'that counts as returned and not as matched. A requested evaluation site, unmapped position or '
         "sequence position comes back as a row whose identity is 'unresolved_request', holding no values, "
         'with the issue selected_field_unavailable; a row of another kind keeps its own identity and counts '
         "as not matched when it carries that issue on the field 'projection_members'. The reply's envelope "
         'gives four counts (asked, matched, returned, left out by the window). A failure to produce a '
         'result at all is one closed issue with the identity of what failed and, in the words given to the '
         'receiver, no model-authored finding.\n'
         '- Every failure, in every member, is a closed record (a stage, a code from a closed list, the keys '
         'of what it concerns), never a sentence, so it can be counted, grouped and filtered by code.\n'
         '\n'
         'The state of a reply. The utility and masking views compute one word: complete when nothing asked '
         'was left unfilled, partial when something is missing and something useful came, failed when '
         "nothing useful came and the program's own run failed, unavailable otherwise; the native outcome "
         'and the completeness of the capture are kept beside it as separate facts, so a view can be '
         'complete about a run that failed. The masking view adds expected absences: a quantity null with '
         'hard_mask_ambiguous or not_applicable, or a native interval count null with '
         'native_mask_record_not_emitted for a record the saved output lists as a known zero, does not make '
         'the view partial. hard_mask_ambiguous is what the saved records say of a hard-masked output whose '
         'input already held N, the letter the masking writes, so masked positions cannot be told from '
         'original ones; a known zero is an input for which a conversion run read complete and without '
         'failures emitted no mask record. For any other record the same reason is a shortfall. Use that '
         'where some numbers are empty by the nature of the input and the saved record already names why; '
         'where every number is always available, the state is only whether anything was left unfilled. The '
         "protein-structure envelope's state is checked against the visible cells only when nothing was left "
         'out, since hidden rows could change it. The database views say how far the work went in four '
         'yes-or-no facts.\n'
         '\n'
         'When the other design is right: where the receiver needs the whole retained result and nothing is '
         'to be chosen, it asks for the saved result or sheet itself and is given its reference and byte '
         'identity. Fixed numbers: none take a decision from an Episode; the reason lists, the precedence '
         'among them and the word lists are closed vocabularies of what these programs report, and the '
         "window is the receiver's own.",
 'shows': 'from function_library.readers.blast_pairwise_result_views import projected_measurements as '
          'copied\n'
          'from function_library.readers.hmmer_native_result_views import projected_measurements as '
          'read_from_text\n'
          '\n'
          "row = {'values': {'paired_identity': 0.0, 'native_evalue': None, 'query_paired_coverage': True},\n"
          "       'unavailable': {'native_evalue': 'missing_input'}}\n"
          "values, unavailable = copied(row, ['paired_identity', 'native_evalue', 'query_paired_coverage'])\n"
          "assert values == [{'name': 'paired_identity', 'value': 0.0}]\n"
          "assert unavailable == [{'name': 'native_evalue', 'reason': 'missing_input'},\n"
          "                       {'name': 'query_paired_coverage', 'reason': 'not_measured'}]\n"
          "score = {'native_accuracy': 0.0, 'model_length': None, 'native_domain_score_bits': None,\n"
          "         'unavailable': {'model_length': 'validated_profile_length_unavailable',\n"
          "                         'native_domain_score_bits': 'full_length_unavailable_or_conflicting'}}\n"
          "values, unavailable = read_from_text(score, ['native_accuracy', 'model_length', "
          "'native_domain_score_bits'])\n"
          "assert values == [{'name': 'native_accuracy', 'value': 0.0}]\n"
          "assert unavailable == [{'name': 'model_length', 'reason': 'missing_input'},\n"
          "                       {'name': 'native_domain_score_bits', 'reason': 'incompatible_input'}]\n"
          "assert read_from_text({'status': 'invalid'}, ['native_accuracy'])[1] == [\n"
          "    {'name': 'native_accuracy', 'reason': 'invalid_native_row'}]",
 'runs': 'python',
 'seen_in': (('readers/blast_pairwise_result_views.py',
              'projected_measurements copies the stored value and the stored reason; the meaning sentence '
              'says unavailable numbers are not zero'),
             ('readers/hmmer_native_result_views.py',
              "projected_measurements maps the grader's own reason words to the four closed kinds"),
             ('readers/*_evidence_native_blast_database_result_views.py',
              'the cell schema with status and reason, and project_native_blast_database_rows: copies only '
              'the cells asked, in the asked order, with total_rows, next_offset and an explicit_row_missing '
              'failure'),
             ('readers/*_evidence_native_blast_standard_database_result_views.py',
              'the same cell and projection; FAILURE_SCHEMA is the closed failure record'),
             ('readers/*_evidence_blast_utility_result_views.py',
              "project_blast_utility_result: the 'missing' entries and _state; the VDB kind's field "
              'qualifications and reported-empty sections'),
             ('readers/sequence_homology_evidence_sequence_masking_result_views.py',
              'project_masking_result: a typed failure for each unfilled selection and the state with its '
              'expected absences; failure and unique_failures'),
             ('readers/evolutionary_history_evidence_sequence_masking_result_views.py', 'the same view'),
             ('readers/gene_context_evidence_sequence_masking_result_views.py',
              'failure and unique_failures only'),
             ('readers/*_evidence_bvbrc_minhash_views.py',
              'project_minhash_facts: native order, duplicates, zero and null kept; a status on each row; '
              'counts whose population and truncation are null'),
             ('readers/bvbrc_data_views.py',
              'project_bvbrc_data_facts: a fact for every query and row request, its status and a reason '
              'chosen by precedence'),
             ('readers/protein_structure_result_views.py',
              'unresolved_request rows, the four counts of the envelope, the state checked only when nothing '
              'was left out, and validate_protein_structure_failure_return'),
             ('readers/fluorescence_return_views.py',
              'the failures kind: code, stage and where, as a closed row'),
             ('jobs/native_blast_result_*.py',
              'records a failure for a requested number that is unavailable and for a named key not found'),
             ('jobs/native_hmmer_result_*.py',
              'records a failure for a named key not found; projects every measure of the family for the '
              'observation'),
             ('records/native_blast_result_publication.py',
              'the observation of an HSP is made from every measure of its family, whatever was asked'),
             ('records/native_blast_pairwise_*_values.py',
              "_row: where each pairwise row's closed reason for a missing number is decided as the row is "
              'made'),
             ('grading/hmmer_search_grader.py',
              "a domain row's 'unavailable' map: the grader's own reason words"),
             ('grading/nhmmer_grader.py', "a locus row's 'availability' map"),
             ('grading/hmmalign_grader.py', "a placed sequence's 'unavailable' map"),
             ('readers/sequence_homology_evidence_sequence_masking_inputs.py',
              'where a hard-masked record whose input held N is measured as hard_mask_ambiguous'),
             ('readers/sequence_homology_evidence_blast_maskinfo_inputs.py',
              'known_zero_records: an omitted record is a known zero only when the conversion output was '
              'read complete and without failures')),
 'leads_to': [('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'The cell that keeps a number beside its state, its reason, its unit and its origin, and the '
               'rule that holds those parts to agree, for a designer who puts the reason of a missing number '
               'in the cell itself.'),
              ('readers/lessons/sequence_homology_evidence_blast_utility_result_views/validate_blast_utility_projection/a_view_is_trusted_only_after_what_it_may_hold_and_the_references_it_hands_on_are_derived_again.py',
               'How a view, once built, is checked against the request and the kept records, so that every '
               'request ends either as a fact or as a missing entry and never as silence.'),
              ('readers/lessons/hmmer_native_result_views/validate_native_hmmer_result_selector/a_receiver_picks_families_rows_and_measures_in_a_closed_selector_refused_unless_the_run_behind_it_could_hold_them.py',
               'How the receiver names the rows and measures a view copies, in a closed selector refused '
               'before any work when it asks for something the run could not hold.'),
              ('episodes/lessons/gene_annotation/reading_a_return_as_controlled_data.py',
               "Why a parent keeps of a child's return only numbers, flags and record references, and reads "
               "rows only through functions written against the child's own return form, so that nothing a "
               'model wrote reaches its decisions.')]}
