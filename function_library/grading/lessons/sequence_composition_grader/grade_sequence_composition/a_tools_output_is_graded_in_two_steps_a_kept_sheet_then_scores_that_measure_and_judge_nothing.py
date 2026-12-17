LESSON = {'topic': "Grading one tool's output in two steps: a sheet that keeps the result whole with literal counted "
          'cells and every issue named, then a calculator that works out the scores from that saved sheet '
          'alone; it measures and judges nothing, and what changes from tool to tool is the unit measured '
          'and how much a bad cell costs',
 'use_when': 'a step runs a tool (a search, a mapping, a translation, a cut of a sequence, a count of its '
             'letters, a remote similarity search) and its output must become numbers automatically, kept so '
             'that the same numbers can be worked out again later from what was kept; deciding what a grader '
             "of a tool's output holds, where a cut-off, a minimum or a confidence belongs, and what a "
             'grader does with a damaged cell',
 'files': ('task.py', 'credit.py'),
 'says': "Grade a tool's output in two steps. The first builds a sheet: the tool's own result kept whole as "
         'it came (the native row, response or product, the input strings, the request as it ran), beside '
         'literal counted cells and every issue named at its place; the sheet holds no fraction and no '
         'verdict. The second, a separate calculator, works out the scores from that sheet alone, as it was '
         'saved: it runs nothing again and fetches nothing, writes beside each fraction its numerator and '
         'denominator and beside each number a definition (inputs, formula, unit, population, what makes it '
         "null), and gives every null its reason; the MinHash calculator alone keeps each row's inputs but "
         'returns no definitions table, its module pointing to an outside document. Where there is a '
         "grade_<tool> function it does both in one call and returns {'sheet', 'scores'}; the caller keeps "
         'both beside the native result. Why two steps: the sheet is what is kept, and the scores can be '
         'calculated again from the kept copy, by anyone and at any later time (the minimap2 sheet module: '
         "'Full supplied data is retained for independent recalculation'; the extraction grader: 'The "
         "calculator uses only that saved sheet'). The library does this for real: the read-mapping action "
         "writes every placement's sheet to an index and calculates each query's summary from the sheets "
         "read back from it; the native HMMER result job rebuilds the sheet's rows for each query of a "
         'search of several queries and calculates the scores again from the rebuilt sheet. The grader '
         'measures and judges nothing. A grader extracts information about what the tool did; how good that '
         'is, and any threshold that says so, belongs to a later subscoring sheet that reads these numbers. '
         'Every member keeps to this in the form its tool calls for: no settings (the three HMMER '
         'calculators take parameters only as None or {} and raise naming any setting given, so a setting is '
         'refused loudly and never quietly ignored; the others take no setting, only the inputs they measure '
         'and points of measurement); a margin, never a pass (the protein and nucleotide search graders '
         "report the score minus the model's own GA, TC or NC cutoff in bits, negative below it, and the "
         "locus is still measured); a bound, never a probability (a printed posterior character is HMMER's "
         "bin, '0' from 0 to 0.05, d from (d-0.5)/10 to (d+0.5)/10, '*' from 0.95 to 1, so a mean is a lower "
         "and an upper bound with its residue counts, the upper end closed only when every character is '*', "
         "and a '.' is missing, never zero); measurement points, never gates (the composition grader "
         'reports, at each Phred level asked, default 20 and 30, how many quality observations reach it and '
         "what share, any integers, in the caller's order, duplicates included); the tool's own numbers kept "
         'as printed with what they mean only in (E-values with their search statistics Z and domZ, a '
         "service's reported distance and p-value beside the recomputed ones, minimap2's mapping quality 255 "
         'read as not available); and no combined score (the definitions say so: no function confidence, '
         "'combined_annotation_score': None, 'annotation_probability': "
         "'not_calculated_supporting_transformation'). Counts never claim more evidence than there is: "
         'positions are counted once in a union taken only inside an exactly identified group, dependent '
         'rounds, repeated placements and rows carried over from an earlier alignment are marked as not '
         'independent or not new, and an empty result is not a negative finding. Its fixed numbers are the '
         "tools' own encodings and formats (the posterior bins, mapping quality 0 to 255, the 12 PAF "
         'columns, four-field MinHash rows and eight request arguments, the IUPAC alphabets, the quality '
         "encodings' ranges, three letters a codon), and the default Phred levels are points of measurement "
         'any caller may change; none of them takes a decision from an Episode. What was adjusted from '
         'member to member, and why a designer would want each adjustment: (1) The unit measured, which is '
         "the tool's own unit: a domain, a hit, a query and a round for a protein search; a local locus on "
         'one strand for a nucleotide search, which reports loci rather than whole hits holding domains; a '
         'sequence row and an alignment column for a profile alignment; a placement and a query for a read '
         'mapping; a returned genome row for a similarity search; a segment for a cut of a sequence; a codon '
         'for a translation; the whole string for composition. Choose the unit the tool reports, so that a '
         'later sheet can read any row by itself. A tool that makes a new sequence from an old one (a cut, a '
         'translation) also traces each unit back through the parent mapping to the original positions, so '
         'that whatever is later found on the product can be placed on the original. (2) Where the sheet is '
         "built: in the grader's own file (composition, extraction, translation, MinHash), in a file of its "
         "own beside it when the tool's text format needs strict readers of its own (minimap2), or in the "
         'readers group when one family of programs shares readers and a dispatch (the HMMER programs). (3) '
         'What the calculator checks and how much a disagreement costs. Most members work every saved cell '
         "out again from the kept operands with the sheet's own code and compare (the minimap2 placement "
         'calculator only what the saved cg or cs path gives; its native facts it checks for type and range '
         "and uses as saved); the HMMER calculators instead take the sheet's parsed values as the authority, "
         'never read the native text again, and check type, range and internal sums (the lesson this one '
         'leads to on saved sheets says which and why). On a disagreement: one cell is lost, with the cells '
         'that depend on it, in the composition, extraction, translation, protein search and nucleotide '
         "search graders ('A damaged saved component cannot discard sound components or siblings'); one row "
         'is lost in the profile alignment grader (a row or column whose numbers do not add up comes back '
         "'invalid' with nulls) and the MinHash calculator (a row whose cells differ from its native row is "
         'not calculated); the whole sheet is refused by the minimap2 placement calculator, which raises, '
         "and its caller keeps the refusal as that placement's grading failure and grades the other "
         'placements. Choose the smallest loss the scores allow, so that sound parts survive. (4) Raising or '
         'reporting: the MinHash grader raises nothing; every problem is a diagnostic {code, path, '
         "severity}, 'error' or 'warning', from a closed list the readers of the saved grading accept "
         '(MINHASH_DIAGNOSTIC_CODES), and a status that says only how the record read. The others raise '
         'ValueError for a sheet of the wrong schema or a value strict JSON cannot store, and report '
         "everything else as issues. Where the refusal goes is the caller's: the sequence tools' step "
         '(tools/sequence_homology_evidence_tools._grade_supplied_result, for composition, extraction, '
         'translation, read mapping and the hosted protein search) catches a ValueError and keeps it as the '
         "grading's failure ({'sheet': None, 'scores': None, 'failure': {'code', 'category': "
         "'grading_input'}}), so the tool's result is kept and the failure reaches the record; "
         "tools/feature_translation catches nothing, so there the error is the unit's failure as the runner "
         "records it, and tools/hmmer_profile_scan returns it as the unit's failed outcome.",
 'shows': 'import copy, json\n'
          'from function_library.grading.sequence_composition_grader import grade_sequence_composition, '
          'calculate_sequence_composition_scores\n'
          'from function_library.grading.minimap2_grading_inputs import parse_minimap2_paf_row\n'
          'from function_library.grading.minimap2_grader import grade_minimap2_placement, '
          'calculate_minimap2_placement_scores\n'
          '\n'
          '# Step one keeps the strings and literal counts; step two calculates from the sheet as it was '
          'saved.\n'
          'graded = grade_sequence_composition("ACGTNacgtx", molecule="dna", quality="IIII5555##", '
          'quality_encoding="phred33")\n'
          'sheet, scores = graded["sheet"], graded["scores"]\n'
          'assert sheet["sequence"] == "ACGTNacgtx" and sheet["symbol_counts"]["G"] == 2 and "gc_fraction" '
          'not in sheet\n'
          'saved = json.loads(json.dumps(sheet))\n'
          'assert calculate_sequence_composition_scores(saved) == scores\n'
          'assert scores["gc_fraction"] == 0.5 and scores["denominators"]["gc_fraction"] == 8\n'
          '\n'
          '# Thresholds are measurement points: a count and a fraction at each, never a pass.\n'
          'assert [(row["phred_threshold"], row["count_at_or_above"]) for row in '
          'scores["quality_thresholds"]] == [(20, 8), (30, 4)]\n'
          '\n'
          '# A saved cell that no longer agrees with the kept strings is made unknown; the rest survives.\n'
          'changed = copy.deepcopy(saved)\n'
          'changed["symbol_counts"]["G"] = 5\n'
          'rescored = calculate_sequence_composition_scores(changed)\n'
          'assert rescored["gc_fraction"] is None and rescored["symbol_counts"]["A"] == 2 and '
          'rescored["status"] == "partial"\n'
          '\n'
          '# The variation: the placement calculator refuses the whole sheet instead.\n'
          'line = "read1\\t10\\t0\\t10\\t+\\tref1\\t20\\t5\\t16\\t9\\t11\\t255\\ttp:A:P\\tcg:Z:4M1D6M"\n'
          'placement = grade_minimap2_placement(parse_minimap2_paf_row(line), preset="map-ont", '
          'native_version="2.31")\n'
          'assert placement["scores"]["mapping_quality"] is None          # PAF\'s 255: not available\n'
          'tampered = copy.deepcopy(placement["sheet"])\n'
          'tampered["measured_counts"]["paired_positions"] = 11\n'
          'try:\n'
          '    calculate_minimap2_placement_scores(tampered)\n'
          '    raise AssertionError("a changed placement sheet was scored")\n'
          'except ValueError as error:\n'
          '    assert str(error) == "minimap2_sheet_components_invalid"\n',
 'runs': 'python',
 'seen_in': (('grading/sequence_composition_grader.py',
              'both steps in one file, the plainest member. build_sequence_composition_sheet keeps the '
              'sequence, the quality string and its encoding as given, with literal symbol counts (only '
              'ASCII letters upper-cased, nothing removed), the composition summary of '
              'calculations/sequence_composition_counts and the decoded quality distribution; an encoding is '
              "never guessed ('quality_encoding_not_declared') and a molecule declared 'unspecified' leaves "
              "the molecule's cells null. calculate_sequence_composition_scores makes GC over unambiguous "
              'nucleotides, ambiguity over all symbols, mean Phred, mean error probability and the expected '
              "error count, a sum that 'does not assume independence' of errors that are 'encoding-implied "
              "expectations, not observed errors'; quality figures only when the quality is complete (a "
              'supported encoding, every character inside it, as long as the sequence); Solexa scores '
              'converted as Bio.SeqIO gives, with no rounding before a threshold comparison. The '
              'sequence.inspect and reads.inspect actions grade every result with it; their observation '
              'takes the counts, fractions and mean figures, not the threshold rows, and no credit reads '
              'them'),
             ('grading/sequence_extraction_grader.py',
              'the unit is a requested segment, in request order and placed in reverse order for '
              "'reverse_complement', compared with the output symbol by symbol (a positional comparison, not "
              'an alignment) and traced through the parent mapping to original positions '
              "('verified_output_runs'); repeated and overlapping segments are kept as asked; a mapping of "
              'three units per symbol leads each protein symbol to three original letters. The scores group '
              'coverage of the original by exact subject and unit, never pooled, with distinct, occurrence '
              "and repeated counts; with no mapping, mapped is 0 and unmapped is the whole output ('missing "
              "mapping counts as unverified, not absent biology'). The molecule is the caller's processing "
              "model, not a finding about the input ('molecule_assignment': 'not_performed'). Graded by the "
              'sequence.view action on the go that makes the view'),
             ('grading/sequence_translation_grader.py',
              "the unit is a codon: one row each, with its original letters, the product's symbol, its "
              "intervals on the input and on the original, and its compatibility ('compatible', "
              "'incompatible', 'unknown' with a reason); the native settings and geometry are checked "
              'against the request; counts of stops, ambiguous and invalid symbols; '
              'mapped_output_symbol_count is null unless geometry, product, mapping and the cds setting are '
              "all verified; a codon is 'unknown' when the native settings or the product could not be "
              'verified, since then which symbol belongs to which codon is not known. Graded by the '
              'sequence.translate action and by tools/feature_translation for each coding feature call it '
              'translates, in frame 0 with cds false so that a call without a start or stop, or with a stop '
              'inside, is translated and measured, not refused'),
             ('grading/minimap2_grading_inputs.py',
              'the sheet step of the read mapping, in a file of its own: parse_minimap2_paf_row and '
              'build_minimap2_placement_sheet keep the native row whole, the checked facts, the typed tags, '
              'the path from cg or cs with a position-by-position correspondence, and the counts. The parsed '
              'row is written back into a PAF line and read again strictly; a row that fails still gives a '
              "sheet, 'invalid', with each sound fact and each valid, unrepeated tag kept and the rest null. "
              "'complete' says only that no issue was recorded: count_relationship says whether the block "
              'length could be checked against the path, and availability.native_identity_kind says what the '
              "identity rests on ('base_alignment', 'base_alignment_path_unavailable', "
              "'approximate_chaining'). The preset must be one of the six the mapping action offers "
              '(records/read_mapping_values.PRESETS) and is recorded, never calculated from; the reading is '
              'pinned to minimap2 2.31'),
             ('grading/minimap2_grader.py',
              'two units: a placement and a query. calculate_minimap2_placement_scores keeps three coverages '
              "of each operand apart (span, paired, and paired plus that operand's gaps, each over the whole "
              'length, so span coverage can exceed paired coverage), the native identity as matching bases '
              'over block length (ambiguous columns excluded), and reads mapping quality 255 as null; it is '
              "the member that refuses the whole sheet on any disagreement. The mapping action's observation "
              'publishes query_span_coverage and reference_span_coverage as its query and target coverage '
              'and native_alignment_identity as its identity. calculate_minimap2_query_scores sums one '
              "query's saved sheets, read back from the action's index, and says how the count may be read "
              'from whether the output was complete'),
             ('grading/hmmer_search_grader.py',
              'per domain, hit, query and round of a protein search; identity fractions kept apart so a '
              "model's consensus is never read as a sequence; margins to GA, TC and NC in bits for the "
              'sequence and the domain score; native E-values kept with Z, domZ and the search counts; a '
              "bias given in nats divided by ln 2; the hosted service's identity checked against the count "
              'from its match line (relative 1e-6, absolute 1e-9) and a disagreement recorded as an issue, '
              'not corrected. A badly typed saved cell becomes null with an issue; its siblings stay'),
             ('grading/nhmmer_grader.py',
              'per local locus on either strand, in zero-based half-open coordinates, the minus strand '
              "walked downward; margins only to the per-hit cutoff (its 'sequence_bits'; 'domain_bits' "
              'unused), since a locus carries one score; a coverage whose numerator exceeds the full length '
              "is null rather than above 1; the metadata it passes over is named ('unused_metadata'); "
              'removing the retained native text changes no number'),
             ('grading/hmmalign_grader.py',
              'per sequence row and per alignment column of a profile alignment; rows newly aligned, '
              'inherited from an earlier alignment and of unknown origin are counted apart '
              "('inherited_rows_are_not_new_support'), column occupancy by each population, insert-column "
              'occupancy describing rendering only; posterior sums kept as whole hundredths and checked '
              'exactly against the bin counts; a row or column whose saved counts or posterior sums do not '
              "add up comes back 'invalid' and the others are graded"),
             ('grading/bvbrc_minhash_grader.py',
              'a whole genome, or a FASTA file, compared with known genomes, so it bears on which organism a '
              'sequence comes from, not on what one gene does; per returned genome row in response order '
              '(the row index is order, not a rank). parse_minhash_result is the sheet step: mode, request, '
              'provenance and the whole native result copied unchanged, the six search fields the response '
              "does not report always null, the request's own max_pvalue, max_distance and max_hits checked "
              "for type and range only, no row dropped or reordered, and an empty list 'ok' with the warning "
              "'empty_result_completeness_unknown', not a verified negative. calculate_minhash_components is "
              'the calculator, with explicit per-pair inputs and the reported values kept beside the '
              'recomputed ones. Nothing raises; every problem is a diagnostic'),
             ('grading/hmmer_graders.py',
              'the dispatch that builds the sheet with the readers group and calls the protein, nucleotide '
              'or alignment calculator for each HMMER program, passing one parameters value to all three; '
              'tools/hmmer_profile_scan and the native HMMER result job grade through it'),
             ('forms/native_hmmer_contracts.py',
              'the native HMMER job form allows grading_parameters only as an empty object, so that job '
              'gives the calculators no setting'),
             ('tools/feature_translation.py',
              'translate_feature_call grades each translation with grade_translation and catches nothing'),
             ('tools/hmmer_profile_scan.py',
              "a grader's ValueError is returned as the scan's failed outcome, category 'grading'"),
             ('tools/sequence_homology_evidence_tools.py',
              "_grade_supplied_result: a grader's ValueError kept as the grading's failure; the mapping "
              "grading writes each placement's sheet and calculates each query's summary from the sheets "
              'read back')),
 'leads_to': (('grading/lessons/sequence_translation_grader/calculate_translation_scores/a_saved_sheet_checks_the_same_later_its_rule_kept_with_it_and_a_changed_cell_made_unknown.py',
               'The second step in full: how a calculator checks a saved sheet so that checking it later '
               "gives the same answer, and when the HMMER calculators' way of taking the saved values as the "
               'authority is the right one.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'Where the judgement this grader leaves out is made: a converter per kind of evidence puts '
               'the facts on one scale and holds every threshold, and a scoring sheet adds the kinds so that '
               'a kind not measured erases nothing.'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               "Where a grader like this runs: as code on the go that brings the tool's result, never as a "
               "model's choice, and how the credit then reads what was graded."),
              ('readers/lessons/hmmer_search_inputs/build_hmmer_search_sheet/from_the_program_s_text_to_scores_each_stage_does_one_kind_of_work.py',
               "The HMMER members' path in full: the program's text read into rows, the rows joined to the "
               'supplied inputs in a sheet, the sheet turned into scores, and the dispatch that runs the '
               'three stages for each program.'),
              ('grading/lessons/minimap2_grader/calculate_minimap2_query_scores/one_query_summed_up_without_reading_absence_or_independence_into_it.py',
               "Counts that claim no more than there is, worked out for one member: a query's placements "
               'summed with each position once, repeated correspondences kept apart from independent ones, '
               'and complete output with nothing in it kept apart from partial output.'))}
