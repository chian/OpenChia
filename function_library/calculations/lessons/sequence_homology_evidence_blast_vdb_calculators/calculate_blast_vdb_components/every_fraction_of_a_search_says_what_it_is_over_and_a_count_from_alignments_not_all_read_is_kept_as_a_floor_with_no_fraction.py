LESSON = {'topic': 'Every fraction worked out from a search says what it is over and keeps its numerator and '
          'denominator; a union from alignments not all read is kept as an observed floor with no fraction, '
          'a zero is said only when the alignments are complete, and a denominator is used only when it is a '
          'stated length or population that agrees with the search',
 'use_when': 'saying how much of a query, of a reference sequence, of an annotated region or of a known '
             'collection the hits of a search reach, where alignments overlap, the report may have been cut '
             'short or a row may be unreadable, the lengths and the collection are supplied by someone else, '
             'and a number that is only a floor, or a fraction over the wrong whole, would look as exact as '
             'a true one',
 'files': ('task.py',),
 'says': 'The point: a fraction is written with what it is over. Each is {numerator, denominator, value, '
         "unit 'fraction', complete_for_reported_hsps, unavailable_reason}, and each count is {value, unit, "
         'status, unavailable_reason} named by what it counts (subject, hsp, member, sequence_group, sample, '
         "nt, aa, codon). An empty value says why: 'incompatible_input' (what it rests on contradicts "
         "itself), 'missing_input' (it was not given), 'partial_output' (the numerator was observed but the "
         "alignments behind it are not all there) or 'not_measured' (its denominator is zero, or this kind "
         'of search does not measure it); a native hit or alignment that could not be read at all gives '
         "'invalid_native_row'. The archive module's docstring: all counts name their entity, all fractions "
         'keep numerator and denominator, and partial unions are observed subsets, never full-coverage '
         'estimates.\n'
         '\n'
         'Coverage is a union. On each alignment, the columns where a query position faces a reference '
         'position are taken (a gap column adds nothing); the intervals are merged into one set of half-open '
         'intervals on each side, touching ones joining, and coverage is the length of that union over a '
         "denominator, so two alignments over the same stretch count it once. A subject's geometry is "
         'complete only when it has alignments, none of its native HSPs was left unread, and every '
         "alignment's column correspondence was readable. When it is not, the union of what was read is "
         'still kept (the observed intervals and their lengths) as the numerator, and the fraction has no '
         "value ('partial_output'). Where nothing at all was readable and the geometry is not complete, the "
         'numerator is empty, not zero: a union of length zero is said only when the geometry is complete '
         'and nothing paired.\n'
         '\n'
         'The query side. The bound query is accepted as the axis only when it is the very operand bound to '
         'the search, in the query role, of the axis kind and coordinate unit the program gives, with a '
         "molecule that fits, a full length equal to the operand's, and a reported length equal to the full "
         "length or to the selection's; the sequence-database calculation also asks that the report's native "
         "title and identifier agree with the operand's (an identifier of the form Query_<number>, which the "
         'program makes itself, may differ when the titles agree). Otherwise an issue names the fields and '
         'every query coverage is empty. A query that is a profile master is always given the issue that its '
         "biological identity is unestablished (the sequence-database module's docstring: a profile master's "
         'length is a coordinate axis, not biology), and so is a plain sequence with no digest in the '
         'archive calculation. For a profile master the sequence-database calculation asks only that a '
         'master mapping be referenced (and that its profile key be the one the search binding names); the '
         'archive calculation asks for exactly one mapping in the bound metadata, with as many columns as '
         'the full length, numbered in order, each master position inside it. The selected stretch is never '
         "invented. In the sequence-database calculation it is the operand's own selected interval: with "
         "none, the selected coverage is empty with 'missing_input', so a designer who wants whole-query "
         'coverage binds a selection of the whole length; the numerator is the union cut to the selection, '
         "counted for each hit, over the selection's length. In the archive calculation it is the interval "
         "the dataset records state the search was run over: 'full' with no selection gives the whole query, "
         "'interval' must equal the operand's selection, and records that disagree, or a stated extent that "
         "does not fit, are a 'query_axis_conflict'; there, too, nothing stated gives no selection. An "
         "alignment whose query positions fall outside the selection gets 'coordinates_outside_selection': "
         "the sequence-database calculation then counts its hit as incomplete ('partial_output'); the "
         "archive calculation empties that subject's full and selected query coverages as "
         "'incompatible_input' and leaves its reference coverages alone.\n"
         '\n'
         'The reference side, a variation that matters. In the sequence-database calculation a hit has one '
         'length, the one handed to the grader. With no sequence binding offered, it is the length the '
         "program reported. When bindings are offered, each must pass the grader's link check (a sha256 "
         "digest of the full sequence, the program's reference molecule, a length above 0 and equal to the "
         'printed one, its provenance, an existing hit of this report) and all must name one identity; that '
         'length is then used, and supplies one the program did not print. If any offered binding fails, or '
         'they name more than one identity, the length is None, even the printed one, with '
         "'reference_length_unqualified'. The archive calculation keeps two lengths apart: the reported "
         "length, which always bounds the alignments (the code's comment: native bounds are authoritative "
         "even if a supplied member length conflicts), and the member's full length, known only from its "
         "bound metadata or its reference identity. Lengths that disagree across the hit's members, or with "
         "the reported one, give 'sequence_length_conflict' and an empty full length (lengths that disagree "
         'for one member leave it empty with no issue). Four fractions come out: over the whole bound query, '
         'over the selected stretch, over the reported reference length, and over the full member length. '
         'Where a hit carries one length, a doubtful binding withdraws it; where the reported and the full '
         'length are kept apart, a conflict empties only the full one.\n'
         '\n'
         'A named region (archive only). Overlap with an annotated feature is counted on paired columns '
         "inside the feature's own segments: per alignment, the paired and the aligned reference overlap in "
         'bases and the query overlap (bases, or whole codons for a translated search, with a codon cut by '
         "the feature's edge counted apart); over the feature, the union of paired overlap over the "
         "feature's length, and over all the paired reference positions of its hits (how much of what "
         'aligned in the member falls inside this feature). The location must be exact: segments not '
         "overlapping, in the strand's order, spreading to the stated interval, ending within every "
         "reporting subject's length. 'nonoverlap' is said only when the overlap is zero and every "
         "alignment's geometry is complete; otherwise an empty overlap is 'unavailable'. A feature whose "
         "binding names no valid member gets no component, only the issue 'feature_member_conflict'; one "
         "whose bindings do not tie to one member of this search is 'incompatible'; one with overlap is "
         "'translated_correspondence' only when at least one residue corresponds, its geometry is complete "
         "and no column conflicted (the lesson on stated links), and 'overlap_only' otherwise. Overlap is "
         'arithmetic on stated positions and says nothing about whether a function transfers.\n'
         '\n'
         "A known collection (archive only). 'observed_fraction_of_supplied_population' is the observed "
         'entities found in the enumerated population over the supplied total, and has a value only when: '
         'every dataset the record names is a dataset of this search, named once, with the same identifier, '
         'the same snapshot (at least one snapshot field known), the same read mode and filtered-reads '
         "setting, and no conflict between the dataset record and the search's own parameters "
         "('population_scope_mismatch', 'population_snapshot_unavailable', 'population_filter_mismatch', and "
         "the record is 'incompatible'); the enumeration holds as many distinct entities as the total, all "
         "of the record's unit and inside its datasets ('population_count_conflict'); and the search could "
         'have returned all of it: return code 0, producer complete, no limit on hits or HSPs requested, '
         'membership complete, no row left incomplete, and for unique sequences or samples those groups '
         'complete, and the record itself complete. With no enumeration there is no observed count '
         "('population_membership_unverified'), since a count needs both sides; with a search cut short the "
         'count is kept and the fraction is empty. Observed entities are counted by the unit: origin members '
         'of that kind, sequence groups, samples holding origin members, features with positive paired '
         "overlap. A function's count is valid when its scope fits the unit, it does not exceed the total "
         'and its enumeration is exact and inside the population; an entity counts for it only when the '
         "source's own metadata states the function. In the sequence-database calculation the population "
         "counts are the grader's, over population associations checked by "
         'validate_blast_database_population_context.\n'
         '\n'
         'Agreement of organisms (archive only) is kept as counts over distinct sequence groups at each '
         'rank: among k groups with one taxon, k(k-1)/2 comparable pairs and the pairs sharing a taxon, and '
         'against a target, matching over matching plus conflicting, so a group whose several taxa at that '
         "rank include the target's is on neither side (one whose taxa leave the target's out is "
         'conflicting) (which taxa may be counted: the lesson on stated links). These fractions carry no '
         "flag for a report cut short; the sequence groups' completeness says it and is read beside them.\n"
         '\n'
         'The circumstance: the alignments listed may be only part of what the program found (a limit on '
         'hits, a row that failed), and the whole a fraction is over is supplied by someone else. Merging '
         'whatever was read and dividing gives a number that looks like a coverage and is a floor; here the '
         'floor is shown as a floor and the fraction is withheld. Where the report is complete the '
         'withholding costs nothing.\n'
         '\n'
         'Fixed numbers: none that decides anything for an Episode. Coordinates are zero-based and '
         'half-open; three bases make a codon; k(k-1)/2 is the number of pairs among k groups, the '
         'definition of the measure.',
 'shows': 'import json\n'
          'from function_library.tools.blast_report_collection import parse_blast_report_collection\n'
          'from function_library.calculations.sequence_homology_evidence_blast_sequence_database import (\n'
          '    populate_blast_sequence_database_sheet, calculate_blast_sequence_database_components)\n'
          'from function_library.calculations.sequence_homology_evidence_blast_vdb_calculators import '
          '_ratio, _union\n'
          '\n'
          "# the archive module's own two small functions: touching intervals join, and a cut-short count "
          'keeps its numerator but no value\n'
          'assert _union([[5, 9], [0, 3], [3, 4], [8, 12]]) == [[0, 4], [5, 12]]\n'
          'cut_short = _ratio(7, 10, complete=False)\n'
          'assert cut_short["numerator"] == 7 and cut_short["value"] is None and '
          'cut_short["unavailable_reason"] == "partial_output"\n'
          'assert _ratio(7, 10)["value"] == 0.7 and _ratio(0, 0)["unavailable_reason"] == "not_measured"\n'
          '\n'
          'HIT = {"num": 1, "len": 20, "description": [{"id": "gnl|x|1", "accession": "P1", "title": "t", '
          '"taxid": 9606}],\n'
          '       "hsps": [{"num": 1, "bit_score": 30.0, "score": 60, "evalue": 1e-5, "identity": 5, '
          '"positive": 5, "gaps": 0,\n'
          '                 "align_len": 6, "query_from": 1, "query_to": 6, "hit_from": 3, "hit_to": 8,\n'
          '                 "qseq": "MKTAYI", "hseq": "MKTAYL", "midline": "MKTAY"}]}\n'
          '\n'
          'def selected_coverage(selected):\n'
          '    report = {"program": "blastp", "version": "BLASTP 2.15.0+", "search_target": {"db": "nr"}, '
          '"params": {},\n'
          '              "results": {"search": {"query_id": "Query_1", "query_title": "q", "query_len": 8, '
          '"hits": [HIT], "stat": {}}}}\n'
          '    operand = {"role": "query", "artifact_key": None, "record_ordinal": None, "native_id": '
          '"Query_1", "native_title": "q",\n'
          '               "subject_ref": None, "molecule": "protein", "length": 8, "selected_interval": '
          'selected, "identity": None}\n'
          '    invocation = {"execution_program": "blastp", "scientific_mode": "database", "resource_kind": '
          '"local",\n'
          '                  "query_kind": "sequence", "reference_kind": "sequence", "request": {},\n'
          '                  "effective_options": {"requested_hit_limit": 10, "requested_hsp_limit": None},\n'
          '                  "operands": [operand], "completion": {"native_returncode": 0, '
          '"producer_complete": True}}\n'
          '    collection = parse_blast_report_collection(\n'
          '        {"r": json.dumps({"BlastOutput2": [{"report": report}]}).encode()},\n'
          '        artifacts=[{"artifact_key": "r", "role": "primary_report", "format": "json2", "fields": '
          'None, "delimiter": None}],\n'
          '        invocation=invocation)\n'
          '    search = collection["searches"][0]\n'
          '    sheet = populate_blast_sequence_database_sheet(\n'
          '        search, report_source={"artifact_key": "r", "artifact_ref": "ref-r", "member_ordinal": '
          'None, "member_sha256": None},\n'
          '        search_binding={"search_key": search["search_key"], "stage": "sequence_database", '
          '"biological_round": None,\n'
          '                        "database_identity": None, "input_pssm_key": None, "provenance": '
          '{"source_ref": "s", "pointer": ""}},\n'
          '        query_binding={"operand": operand, "axis_kind": "sequence", "full_length": 8, '
          '"coordinate_unit": "aa",\n'
          '                       "sequence_sha256": None, "pssm_key": None, "master_mapping_ref": None},\n'
          '        reference_metadata=[], description_bindings=[], sequence_identity_bindings=[])\n'
          '    return '
          'calculate_blast_sequence_database_components(sheet)["components"]["selected_query_coverage"][0]\n'
          '\n'
          'whole = selected_coverage([0, 8])     # the hit pairs query residues 1 to 6, that is positions 0 '
          'to 5 of 8\n'
          'assert (whole["numerator"], whole["denominator"], whole["value"]) == (6, 8, 0.75)\n'
          'none_chosen = selected_coverage(None)  # no selection: no fraction, and none is invented\n'
          'assert none_chosen["value"] is None and none_chosen["unavailable_reason"] == "missing_input"\n'
          'outside = selected_coverage([0, 4])    # the alignment runs past the chosen stretch: not a '
          'complete count\n'
          'assert outside["value"] is None and outside["unavailable_reason"] == "partial_output"\n',
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              '_ratio, _measure and _union write every number; _query_axis takes the selected stretch from '
              "the dataset records' stated query extent; _full_member_length and _coverage give the four "
              'coverages; _features the overlap with a named region; _population the fraction of a known '
              'collection; _taxonomy the pair counts'),
             ('calculations/gene_context_evidence_blast_vdb_calculators.py',
              'the same arithmetic; it measures alignments with the shared similarity-search pairwise '
              'grader'),
             ('calculations/evolutionary_history_evidence_blast_vdb_calculators.py',
              "the same arithmetic; it measures alignments with the evolutionary history evidence's own "
              'pairwise grader'),
             ('calculations/sequence_homology_evidence_blast_sequence_database.py',
              '_query_axis accepts the query axis and takes the selection only from the operand; '
              '_qualify_references gives a hit one length or none; _selected_coverage writes the per-hit '
              'coverage and its empty reasons'),
             ('calculations/gene_context_evidence_blast_sequence_database.py',
              'the same query axis, reference length and selected coverage'),
             ('calculations/evolutionary_history_evidence_blast_sequence_database.py',
              'the same query axis, reference length and selected coverage'),
             ('tools/alignment_correspondence.py',
              'interval_union_length, interval_length and _ratio are the arithmetic under every fraction'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py',
              "alignment_component_artifacts gives each alignment's paired positions and endpoint spans and "
              'reports a coordinate outside the selection'),
             ('grading/sequence_homology_evidence_blast_database_grader.py',
              '_explicit_inputs and _sequence_links make the link check a sequence binding must pass before '
              'its length is used'),
             ('readers/sequence_homology_evidence_native_blast_database_result_views.py',
              'offers these measures as families, each with its units and denominators'),
             ('readers/blast_vdb_inputs.py',
              '_population fixes the form of a population record, and _dataset the stated query extent and '
              'filters of a dataset')),
 'leads_to': (('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               'the shared rule that every worked-out number keeps its numerator, denominator and population '
               'and is empty with a reason, and the other calculators built on it'),
              ('grading/lessons/evolutionary_history_evidence_biopython_pairwise_grader/grade_biopython_pairwise/every_aligner_graded_through_one_common_correspondence_sheet.py',
               'how each alignment is measured, and checked against the searched stretch, before its pairs '
               'are used'),
              ('tools/lessons/blast_database_population_associations/qualify_blast_database_population_context/does_the_database_stand_for_the_population.py',
               'how stated facts are checked before a searched sequence database may stand for a named '
               'population, with a reason for each way it cannot'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/a_hit_is_tied_to_a_member_a_sample_a_feature_a_sequence_or_an_organism_only_through_a_stated_link_and_a_tie_that_would_need_a_guess_is_reported_unavailable.py',
               'what is counted in these fractions: members, groups, samples, features and taxa, each tied '
               'only through a stated link'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/calculate_blast_sequence_database_components/a_saved_database_search_is_worked_out_again_from_its_sheet_alone_in_stages_and_a_stage_that_cannot_go_on_leaves_a_coded_issue_and_a_status_never_a_guess.py',
               'the whole path these measuring stages belong to'))}
