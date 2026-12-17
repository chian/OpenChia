LESSON = {'topic': 'A number worked out from a saved sheet carries what it was made from (numerator, denominator, '
          'unit, the population it is over, its formula) and, when it cannot be made, is empty with a word '
          'saying why, never zero; each calculator is a variation in what it divides over and in how it '
          'names an empty number',
 'use_when': 'turning saved counts into fractions or counts that a later step will score or decide from (an '
             'identity, a coverage, a GC share, the share of a category among search results, how many rows '
             'were received): deciding what each number carries, what it is divided by, and what it says '
             'when an input is unknown, cut short, in conflict, or there is nothing to divide by, so that a '
             'measured zero is never confused with a number that could not be made',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'The point. A number a calculation works out from saved data is handed on with what it was made '
         'from, and when it cannot be made it is empty with a word saying why, never a zero. Every fraction '
         'keeps its numerator and its denominator beside its value, even when there is no value; every '
         'number names what it is over and in what unit; and a value is present exactly when its state says '
         'it is available. So a measured zero (a value, available) can never be read as an unknown, a part '
         'that could not be read, a conflict, or a fraction with nothing to divide by, a later step can '
         'treat each of those its own way, and anyone can recompute a fraction from what it carries.\n'
         '\n'
         'What every calculator of this family does the same way.\n'
         '- It checks the saved sheet before any arithmetic and refuses rather than repairs. The '
         'alignment-site, column-window and composition calculators make the sheet again from the inputs it '
         'carries and require the result to equal the saved sheet (for the composition sheet, its summary), '
         "so an edited sheet gives no number at all. The search-service calculators run the sheet's own "
         "check first. Then the page counts compare the fields that state the population's size and "
         'exactness and raise, rather than choose one, when they disagree; the facet shares instead leave '
         'the shares of that facet empty with the reason population_conflict; the join counts check the join '
         'against its pages and raise when they disagree.\n'
         '- It reads nothing but the sheet: no network, no program, no model. The same sheet always gives '
         'the same result, and calculating again changes nothing that was acquired.\n'
         "- A fraction's value is None unless its numerator is known and its denominator is known and not "
         'zero. A count made by adding counts is unknown as soon as one of its parts is unknown (the '
         'composition summary; the alignment-identity denominator, which needs three counts at once), never '
         'filled with a zero.\n'
         '- The denominator is a count of the population itself, never a sum of parts that might overlap or '
         'repeat: the distinct requested positions, the realized columns of a window, the whole length of '
         'the original sequence, every supplied symbol, the total of matching documents the source '
         'reported.\n'
         '- Two fractions of the same counts each get their own named denominator, so they answer different '
         'questions and cannot be taken for one another.\n'
         '- Nothing is weighted, thresholded or turned into a confidence. A number here is a literal '
         'measurement; what it means for an answer is for the step that reads it.\n'
         '\n'
         'What was adjusted in each, and when a designer wants that adjustment.\n'
         '\n'
         '1. The shared record (phylogeny_calculation_contracts: quantity, ratio, unavailable_state). '
         'quantity returns one closed record: value, state, unit, origin, numerator, denominator, '
         "population_ref, method, evidence and requirement_ids. The state is 'available' exactly when the "
         "value is present; for an empty value it is the state the caller passes ('missing' unless said). "
         "The module's list STATES holds six: available, missing, not_measured, failed, truncated, "
         'incompatible; quantity takes the word as given, and the checks that read the number '
         '(validate_literal_site_conservation_components, the stored-tree form) hold it to that list. ratio '
         "divides and keeps both parts whatever comes out. unavailable_state(completeness) gives 'truncated' "
         "when the population was cut short and 'missing' otherwise. This form does not give a zero "
         'denominator a word of its own: the caller names it. requirement_ids name the gaps that explain an '
         'empty value. Use this form when the numbers of many calculations must travel in one shape and be '
         'checked by one rule: the forms that read these numbers require exactly this (the conservation '
         'value checks population, unit, method, origin and that a value is present exactly when available; '
         'the stored tree checks population and the same value-and-state rule on every quantity).\n'
         '\n'
         '2. Chosen positions of an alignment '
         '(alignment_site_calculators.calculate_reference_site_components): six ratios whose denominators '
         'differ on purpose. selected_paired_identity is identical over paired positions, so gaps do not '
         'enter it. selected_alignment_identity is identical over paired plus query-gap positions plus the '
         'query symbols inserted beside the selection, so a gap or an insertion at the chosen place lowers '
         'it; a reference position the native path jumps over has no column and is left out. '
         'selected_reference_aligned_fraction and selected_reference_paired_fraction are aligned (paired '
         'plus query gap) or paired positions over the distinct requested positions, so a position outside '
         'the alignment stays in the denominator and the fraction says how much of the request the alignment '
         'answered. The two coverages divide the union length of the paired intervals by the whole query or '
         'reference length, so they stay small for a small selection even when every chosen position '
         "matches. Four states: 'available'; 'not_applicable' (known numerator, zero denominator); "
         "'incompatible', decided for the whole sheet: when its issues hold a native-geometry or "
         'operand-identity conflict, every empty quantity is incompatible, except a ratio with a known '
         "numerator over zero, which stays 'not_applicable'; 'unavailable' otherwise. Adjusted here: "
         'observed_subset_counts keeps the counts of the rows that could be read, so what was observed stays '
         'visible while the full-request quantities are empty. Want this when part of a request may be '
         'unreadable and the reader should still see the part that was read.\n'
         '\n'
         '3. A window of columns of one pairwise alignment '
         '(blast_hsp_site_calculators.calculate_blast_hsp_column_components): the same design on four '
         'fractions: paired identity, alignment identity over every column of the window (gaps included), '
         'and the two coverages over the whole original sequence, not the window. Adjusted here: '
         "'incompatible' is decided per part from the sheet's own availability record: a unit or a coverage "
         'is incompatible when the geometry was found not to hold together, any other entry when the '
         'traceback was; so a coverage can be incompatible while an identity is only unavailable. Want the '
         'per-part test when the sheet keeps availability per part; a sheet that keeps only a list of issues '
         'for the whole supports only the whole-sheet test of the alignment-site calculator. The unit of the '
         'paired counts is read from the program the sheet names (nucleotides for a blastx query, amino '
         'acids for a blastp one), so the same name is never read in the wrong unit. No subset counts are '
         "kept. Both alignment calculators leave the program's whole-alignment scores in the sheet and use "
         'none of them in these numbers, as their module docstrings say.\n'
         "Both alignment calculators return 'definitions' with the numbers: for every count and ratio its "
         'formula written out, unit, population, denominator, coordinate convention (zero-based, half-open), '
         'what happens when an input is missing, its kind, and an uncertainty that is always None because '
         "none is estimated; the alignment-site definitions also list each one's inputs, and the "
         'column-window ones give a coordinate convention only for the units and coverages. The definitions '
         "are built by code from the names and the operands' or program's units, not typed per result.\n"
         '\n'
         '4. Composition of a sequence (sequence_composition_counts). populate_composition_count_sheet fills '
         'one summary of five cells (unambiguous nucleotides, ambiguous symbols, G plus C, the GC '
         'denominator, invalid symbols) from one of three bases: literal symbol counts, where an absent key '
         'of a complete table is an observed zero, a key given as None is unknown, and a molecule declared '
         "'unspecified' makes every cell None so that a sequence never acquires a biological identity from "
         'its alphabet, while a declared protein leaves the three nucleotide cells None and counts B, X, Z '
         'and J as ambiguous, with U, O and the stop symbol * valid; a DNA partition, which must hold '
         'exactly its seven keys; or summary cells already validated and saved, copied as they are and never '
         'repaired from another representation. Whatever the basis, the next step reads the same five cells. '
         'calculate_composition_count_components then gives two fractions over different denominators: '
         'gc_fraction over the unambiguous nucleotides (ambiguous and invalid symbols left out), '
         'ambiguity_fraction over every supplied symbol; three N give an ambiguity of 1.0 and a GC fraction '
         'with nothing to divide by. Adjusted here: a reason instead of a state, the first that applies '
         "('not_requested', 'missing_count', 'zero_denominator'); and the caller names which fractions to "
         "divide (requested_fractions), because, as the module says, choosing a fraction is the caller's "
         'decision after its own qualification; a fraction not asked for is not divided and still keeps its '
         'operands. Want the request when the same counts feed several decisions and only the caller knows '
         'which fraction is fit to use; want the three bases when the same numbers are reached from '
         'different kinds of evidence and the next step should not care which. composition_count_definitions '
         "gives each quantity's inputs, calculation in words and unit as plain data that nothing executes, "
         'returned with every result; the grader that adds quality figures unpacks it and adds its own '
         'entries, so a shared quantity is defined once.\n'
         '\n'
         '5. Shares and counts of a page from a search service (bvbrc_data_calculators). '
         "calculate_facet_fractions gives each bucket's count over the total of matching documents reported "
         'in the same response, never over the sum of the buckets, because a field with several values per '
         'document puts one document in several buckets. The one denominator policy accepted is '
         "'same_response_exact_document_count'. Whether the total is fit to divide by is settled once per "
         'facet by a fixed order of questions, the first that fails giving the reason (population_conflict, '
         "the count's own reason when the population metadata is not valid, incompatible_input, "
         "transport_incomplete, native_partial_results, native_value_invalid, the count's own reason or "
         'unknown_denominator when no total is available, inexact_population, and empty_population: a zero '
         'total is unavailable, not a share of zero); then each bucket on its own (native_value_invalid for '
         "a bucket without a valid count or term, which replaces the facet's reason for that bucket; then, "
         'only when there is no reason yet, population_conflict for a count above the total and '
         'unrepresentable_numeric_value when the quotient is not finite or rounds a non-zero count to zero). '
         'calculate_page_counts keeps what was received apart from what the source says exists: rows on the '
         'page, valid and invalid rows (a partial row counts among the invalid), and the population size as '
         'the source reported it with its exactness. It never takes the number of rows for the population, '
         'and keeps the reported size even when that size is unfit to be a denominator, because it is what '
         'the source said. Adjusted here: no definitions travel with the result; each result is instead '
         'validated against a closed form (PageComponents, FacetComponents) before it is returned, and the '
         'module says these quantities describe acquired documents, not confidence in an answer. Want this '
         "when the population's total comes from an outside source that may be inexact, cut short or "
         'contradicted by its own parts, and the question is how a field is spread over it.\n'
         '\n'
         "The calculator of a model-building program's run (hmmer_alignment_preparation_calculations) "
         'carries the same design with six states (present, missing, incomplete, incompatible, nonfinite, '
         'failed), and a ratio there takes its state also from whether the two records it divides belong to '
         "one run: want that when a fraction's two parts come from different saved records that may "
         'disagree.\n'
         '\n'
         'Fixed numbers: none takes a decision from an Episode. The formulas, the denominators, the state '
         'and reason words, the alphabets and the single denominator policy are the definitions of the '
         'numbers. The zero test on a share guards only against a non-zero count being rounded to zero by '
         'the division.',
 'with': ('ratio', 'unavailable_state'),
 'shows': 'from function_library.calculations import phylogeny_calculation_contracts as c\n'
          'from function_library.calculations.sequence_composition_counts import (\n'
          '    populate_composition_count_sheet, calculate_composition_count_components)\n'
          'from function_library.readers.alignment_site_inputs import extract_phmmer_reference_sites\n'
          'from function_library.calculations.alignment_site_calculators import '
          'calculate_reference_site_components\n'
          '\n'
          "zero = c.ratio(0, 5, population='p1', method='share')\n"
          "assert zero['value'] == 0.0 and zero['state'] == 'available'\n"
          "cut = c.ratio(3, None, population='p1', method='share', state=c.unavailable_state('truncated'))\n"
          "assert cut['value'] is None and cut['state'] == 'truncated' and cut['numerator'] == 3\n"
          '\n'
          "all_n = populate_composition_count_sheet(molecule='dna', length=3, basis='literal_symbol_counts', "
          "counts={'N': 3})\n"
          "fractions = calculate_composition_count_components(all_n)['fractions']\n"
          "assert fractions['ambiguity_fraction']['value'] == 1.0\n"
          "assert fractions['gc_fraction'] == {'numerator': 0, 'denominator': 0, 'value': None, 'reason': "
          "'zero_denominator'}\n"
          '\n'
          "native = {'query_aligned': 'MKV-LQ', 'reference_aligned': 'MKVALE', 'query_length': 10, "
          "'reference_length': 20,\n"
          "    'query_interval_aa_zero_based_half_open': [0, 5], "
          "'reference_interval_aa_zero_based_half_open': [10, 16]}\n"
          "operands = {'query': {'subject_ref': 'q1', 'length': 10, 'unit': 'aa', 'alignment_unit': 'aa', "
          "'molecule': 'protein'},\n"
          "    'reference': {'subject_ref': 'r1', 'length': 20, 'unit': 'aa', 'alignment_unit': 'aa', "
          "'molecule': 'protein'}}\n"
          "source = {'alignment_ref': 'a1', 'source_ref': 's1', 'native_artifact_ref': 'n1', 'provider': "
          "'native.phmmer.alignment',\n"
          "    'format': 'native_phmmer_alignment_json', 'native_version': None, 'native_locator': {}}\n"
          'outside = calculate_reference_site_components(extract_phmmer_reference_sites(native,\n'
          "    selection={'kind': 'reference_positions', 'positions': [17]}, operands=operands, "
          'source=source))\n'
          "assert outside['summary']['selected_paired_identity'] is None\n"
          "assert outside['component_status']['selected_paired_identity'] == 'not_applicable'\n"
          "assert outside['summary']['selected_reference_paired_coverage'] == 0.0\n"
          "assert outside['component_status']['selected_reference_paired_coverage'] == 'available'\n"
          '\n'
          'some = calculate_reference_site_components(extract_phmmer_reference_sites(native,\n'
          "    selection={'kind': 'reference_positions', 'positions': [10, 13, 13, 17]}, operands=operands, "
          'source=source))\n'
          "assert some['ratios']['selected_reference_aligned_fraction']['denominator'] == 3\n"
          "assert some['ratios']['selected_query_paired_coverage']['denominator'] == 10",
 'runs': 'python',
 'seen_in': (('calculations/phylogeny_calculation_contracts.py',
              'quantity, ratio and unavailable_state: the shared closed record of a number, its six states, '
              'and a state taken from the caller for an empty value'),
             ('calculations/alignment_site_calculators.py',
              'calculate_reference_site_components: `inputs` gives each of six ratios its own numerator and '
              'denominator; `states` with the whole-sheet incompatible test and the not_applicable override; '
              'observed_subset_counts; _definitions names each population'),
             ('calculations/blast_hsp_site_calculators.py',
              'calculate_blast_hsp_column_components: four fractions; the incompatible state taken per part '
              "from sheet['availability'] (geometry or traceback); units from PROGRAM_UNITS; _definitions"),
             ('calculations/sequence_composition_counts.py',
              'populate_composition_count_sheet (three bases into one summary, _sum leaves a sum unknown '
              'when a part is), calculate_composition_count_components (rebuild check, requested_fractions, '
              'the three reasons in order), composition_count_definitions'),
             ('calculations/bvbrc_data_calculators.py',
              'calculate_facet_fractions and _denominator_reason (the one policy, the ordered reasons, the '
              'per-bucket reasons); calculate_page_counts (received rows kept apart from the reported '
              'population; inconsistent population fields refused)'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              "_component and _ratio: six states and a ratio's state from the agreement of the records it "
              'divides'),
             ('readers/alignment_site_inputs.py',
              '_validate_saved_sheet is run before any ratio; _observed_counts makes the counts the ratios '
              'divide; _counts empties every full-request count but the request counts and '
              'unavailable_positions as soon as one requested row could not be read, which is when '
              'observed_subset_counts is the only place the read rows are counted'),
             ('tools/alignment_site_native.py',
              'each alignment calculator is called on the sheet just extracted, and the sheet and the scores '
              'are kept together'),
             ('readers/blast_hsp_site_inputs.py',
              "validate_blast_hsp_column_sheet is run before any fraction; the sheet's availability record "
              'is made here'),
             ('readers/bvbrc_data_readers.py',
              'validate_data_sheet is the check the page and facet calculators open with'),
             ('forms/bvbrc_data_schema.py',
              'PageComponents, FacetFraction and FacetComponents: the closed forms the search-service '
              'results are validated against before they are returned'),
             ('forms/protein_conservation_result_contracts.py',
              '_quantity requires the population, unit, method, origin and the value-and-state rule of every '
              'number that goes up'),
             ('forms/protein_phylogeny_result_contracts.py',
              "_quantities requires the tree's population and the value-and-state rule of every quantity of "
              'a stored tree'),
             ('grading/sequence_composition_grader.py',
              '_definitions unpacks composition_count_definitions and adds its own; '
              'calculate_sequence_composition_scores passes the saved summary back on the validated-saved '
              "basis and keeps only the two fractions' values, with their denominators in a block of its "
              'own; the reasons are not carried there'),
             ('records/bvbrc_data_publication.py',
              "publish_bvbrc_data keeps the page and facet results as the grading's components")),
 'leads_to': (('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/the_counts_of_chosen_positions_count_each_once_and_an_unknown_count_is_empty_never_zero.py',
               'how the counts the alignment fractions divide are made: each position once, and an unknown '
               'count left empty'),
              ('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_page_or_a_list_of_categories_says_what_it_tells_of_the_whole_population_and_whether_it_can_be_a_denominator.py',
               "how a search service's total and its exactness are read, and when it may serve as a "
               'denominator, before anything is divided by it'),
              ('calculations/lessons/phylogeny_calculation_contracts/composition_population/a_number_is_over_a_named_population_whose_completeness_is_stated_where_each_member_counts_once_and_joined_counts_are_relations.py',
               'the population a number names, and why each member of it counts once'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/a_fraction_is_over_the_real_width_or_count_and_says_why_it_is_empty_in_six_states.py',
               "the six-state variation, where a ratio's parts come from saved records that may not belong "
               'to one run'),
              ('grading/lessons/sequence_composition_grader/grade_sequence_composition/a_tools_output_is_graded_in_two_steps_a_kept_sheet_then_scores_that_measure_and_judge_nothing.py',
               "where a calculator like these sits in grading a tool's output: the second step, after a "
               'sheet kept whole, with no threshold or verdict in it'))}
