LESSON = {'topic': 'Grading a pairwise alignment from any aligner: its measured columns put into one common '
          "correspondence sheet that one calculator measures, the tool's own score fields picked back out of "
          'those cells, and a kept grading checked against its kept cells; one alignment with its path '
          '(Biopython) and several endpoint-placed alignments checked against the search (BLAST) as the two '
          'adjustments',
 'use_when': 'several tools report which positions of one sequence line up with which of another, and '
             "identity and coverage must mean the same whichever tool made the result; a tool's result is to "
             'be graded by code into measured numbers that a later scoring judges; a kept grading must be '
             'checked later without running the tool or grading its result again',
 'files': ('episode.py', 'task.py'),
 'says': 'A pairwise alignment, from whichever aligner, is graded in three steps, and only the first belongs '
         "to the aligner. (1) An adapter reads the tool's own result into measured cells: the column counts "
         'from the two aligned strings, and the residue pairs only where the coordinates check out. (2) '
         "Those cells go into the one common 'alignment_correspondence_sheet' "
         '(tools/alignment_correspondence.populate_correspondence_sheet), and one calculator '
         '(calculate_correspondence_components) works out every count, identity and coverage from it. (3) '
         "The tool's own score fields are picked back out of the calculated cells, never calculated a second "
         'way (project_biopython_scores; for BLAST project_alignment_component and project_blast_union). The '
         "common module says why it is built so: 'Native formats, program scores, coordinate decoding and "
         'source custody belong to their adapters. This module only evaluates explicit measured columns, '
         "validated intervals and population qualifications.' So a Biopython alignment and a BLAST alignment "
         "of the same residues give the same paired identity and coverage, and the tool's own score "
         "(Biopython's native_score; BLAST's bit score, score and E-value) never enters the common sheet: it "
         'is carried beside it, unchanged.\n'
         '\n'
         'The grader returns its own sheet and its scores together with the common sheet and its calculation '
         "(grade_biopython_pairwise(..., _retain_correspondence=True) gives them as 'correspondence'; "
         "BLAST's build_pairwise_artifacts returns the three). A store keeps the correspondence beside the "
         "grading, and a kept grading is then checked by rebuilding only the common sheet from the grading's "
         'own saved cells and picking the scores again from the kept calculation, compared by exact equality '
         "(validate_biopython_correspondence: 'Compare retained facts/projections without regrading a frozen "
         "source'; validate_blast_correspondence_instance: 'Compare stored common inputs and projections, "
         "without HSP recalculation'). No aligner runs and no aligned string is read again; a grading whose "
         'numbers were changed after the fact is refused. One custody check serves both kinds: the tool '
         "grading artifacts modules send a 'biopython_pairwise_sheet' to the Biopython check and a BLAST "
         'sheet to the BLAST one.\n'
         '\n'
         'Both adapters read alike, and a designer writing an adapter for another aligner keeps these rules. '
         'Nothing is filled in: counts from the strings stand when the coordinates are wrong, but pairs and '
         'paired coverage need the whole path or endpoints to agree with the strings and the sequence '
         'lengths, and are otherwise null with an issue. A number the tool reported about itself that '
         'disagrees with what the strings show stays as reported, an issue names both values, and the '
         'measured one is used. Symbols are compared after upper-casing, as literal letters with no reading '
         'of ambiguity codes. A single malformed value becomes an issue and a null; only a result that '
         'cannot be read as a whole raises ValueError. A comparison that ran and found nothing is told apart '
         'from one whose result could not be read. Two identities are kept apart because they answer '
         'different questions: paired identity (identical over paired columns) and alignment identity '
         '(identical over all columns, gaps included); every fraction comes with its denominator. And the '
         "grader judges nothing: no cut on identity, coverage or E-value is inside it ('These functions "
         "analyse already received results. They neither run BLAST nor assign annotation credit'; the "
         "Biopython module neither 'assigns annotation credit, or estimates functional confidence'). How "
         'good an alignment is belongs to the subscoring sheet that reads these numbers.\n'
         '\n'
         'What is adjusted in each adapter, and when a designer wants it:\n'
         '- One alignment with its whole path (the Biopython grader). The result holds one alignment, local '
         'or global, its two gapped strings and its coordinate path. The path is walked column by column and '
         'checked against the strings, the intervals, the lengths and the mode (a global alignment must span '
         'both sequences whole), and the sheet itself holds one residue_correspondence row per column. Its '
         'second coverage is the aligned coverage, which counts insertions on a side as well as paired '
         'positions. An aligned result without its strings gives no counts at all (status '
         "'alignment_data_unavailable': 'missing traceback for aligned=True supplies no zero measurements'). "
         "Both sides are in one unit (symbol width 1). The common sheet's population says the original rows "
         "are complete, and aligned False is written as an explicit zero result, so 'no_alignment' gives "
         'zero counts and coverage 0.0 in the scores (paired identity null, its denominator being zero). A '
         'reported identity or coverage fraction is checked against the measured one and called a conflict '
         'only beyond a relative 1e-12 (absolute 1e-15), so two floats equal but for their last digits are '
         'not called different. A kept sheet can also be checked whole against its own strings and path '
         'before its scores are calculated again (calculate_biopython_pairwise_scores). Want this form when '
         'the tool returns one chosen alignment with its full path.\n'
         '- Several alignments placed by their endpoints (the BLAST grader). A report holds HSPs, each with '
         'its endpoints and, when reported, its strings. Each HSP is measured on its own '
         '(alignment_components); the span between its endpoints gives a span coverage that needs no '
         'strings, kept apart from the paired coverage, which does. An HSP reported without strings still '
         "counts: BLAST's own counts stand (basis 'native_reported' in the common sheet), the spans are "
         'measured, and only the pairs, the gap columns of each side and the paired coverage are null. Units '
         'come from the program (PROGRAM_UNITS): a nucleotide side of a translated alignment is three '
         'positions per aligned residue, and frames and strands are checked against the direction. A JSON '
         "result is read under the 'blast_json2' convention, because 'JSON2/JSON15 translated negative "
         "frames can report ascending bounds'. Reported counts (align_len, identity, gaps) are checked "
         "against the strings; reported percentages are not, and BLAST's identity percent stands in only "
         'when the counts are unknown. An HSP from a database search can be checked against facts the caller '
         'holds about the search (alignment_component_artifacts with a qualification: the reference length '
         'BLAST reported, used when the full length is unknown, and the stretch of the query that was '
         'searched; an HSP outside it loses its pairs). A column-by-column view '
         '(blast_hsp_column_correspondence) is a separate function, stricter than the whole-HSP reading (an '
         'align_len or midline that does not match the strings makes positions unavailable; frame and strand '
         "are passed on only as BLAST gave them, and 'No unreported strand is inferred merely from endpoint "
         "equality'), and a caller that already measured the HSP passes its component in instead of "
         "measuring again. The pairwise sheet has four statuses: 'no_reported_alignment' (no hit, and the "
         "search says BLAST's hit array was there: compared, and nothing aligned), "
         "'alignment_report_unavailable' (no hit and no word that the hit array was there, or a hit whose "
         'HSP list is empty or missing; a missing issues or HSP list is read as empty, and only one of the '
         "wrong type raises), 'partial', 'complete'. Here the population is written as unknown unless the "
         "caller gives it, and a pairwise sheet with no hit has no rows, so 'no_reported_alignment' leaves "
         "the union's coverages null and says what happened only in its status: the reader turns it into "
         'zero itself (grading/blast_pairwise_features.grading_features and '
         'literature/literature_pairwise_grading.grading_features do). How several HSPs of one pair are '
         'joined is its own lesson (leads_to). Want this form when the tool reports several local pieces per '
         'pair, possibly translated or without strings, or when the results come from a search whose bounds '
         'are known.\n'
         '\n'
         'Copies, and why. The four Biopython grader files are byte for byte the same, and so are the four '
         'BLAST grader files, except that the similarity search copy writes the PROGRAM_UNITS table out '
         'where the others import it. Each kind of evidence imports its own copy (the gene context code and '
         'the literature comparison both use the similarity search copy), because tuning one Episode must '
         'not change any other. grading/pairwise_source_correspondence.py holds only the check-and-pick half '
         'of the Biopython grader (its _common_sheet, _definitions and project_biopython_scores are the same '
         'code, and its validate_biopython_correspondence makes the same comparison, calling _common_sheet '
         'directly); the sequence homology custody of tool gradings takes its Biopython check from it.\n'
         '\n'
         'The fixed values are descriptions of the result, and no decision of an Episode turns on them: '
         "symbol width 1, or 3 for a nucleotide side of an amino-acid alignment; BLAST's frames -3 to 3 and "
         'positions counted from 1; a fraction between 0 and 1, a percentage at most 100; the float '
         "tolerance above; the row key '' and basis 'direct' of a pairwise result's single instance.",
 'shows': 'import copy\n'
          'from function_library.grading.evolutionary_history_evidence_biopython_pairwise_grader import (\n'
          '    grade_biopython_pairwise, validate_biopython_correspondence)\n'
          'from function_library.grading.evolutionary_history_evidence_blast_pairwise_grader import (\n'
          '    build_pairwise_artifacts, validate_blast_correspondence_instance)\n'
          '\n'
          '# the same four columns, once as a Biopython alignment and once as one BLAST HSP\n'
          "native = {'native_format': 'biopython_pairwise_native', 'aligned': True, 'mode': 'local',\n"
          "          'matrix': 'BLOSUM62', 'gap_open': -10.0, 'gap_extend': -0.5, 'native_score': 20.0,\n"
          "          'query_length': 6, 'reference_length': 5, 'aligned_query': 'ACDE', 'aligned_reference': "
          "'AC-E',\n"
          "          'coordinates': [[1, 3, 4, 5], [0, 2, 2, 3]], 'query_interval': [1, 5], "
          "'reference_interval': [0, 3]}\n"
          "hsp = {'bit_score': 20.0, 'evalue': 1e-05, 'align_len': 4, 'identity': 3, 'gaps': 1, "
          "'query_from': 2,\n"
          "       'query_to': 5, 'hit_from': 1, 'hit_to': 3, 'qseq': 'ACDE', 'hseq': 'AC-E'}\n"
          "result = {'schema': 'blast_normalized_result', 'mode': 'pairwise', 'format': 'json2',\n"
          "          'query': {'length': 6}, 'search': {'program': 'blastp', 'hit_array_present': True},\n"
          "          'hits': [{'hit_index': 0, 'length': 5, 'descriptions': [], 'hsps': [hsp]}], 'issues': "
          '[]}\n'
          "graded = grade_biopython_pairwise(native, molecule='protein', _retain_correspondence=True)\n"
          "kept = graded['correspondence']['instances'][0]\n"
          'sheet, common_sheet, calculated = build_pairwise_artifacts(result)\n'
          '# one sheet form, one calculator: the same pairs give the same cells whichever tool reported '
          'them\n'
          "assert kept['sheet']['schema'] == common_sheet['schema'] == 'alignment_correspondence_sheet'\n"
          "assert kept['sheet']['rows'][0]['pairs'] == common_sheet['rows'][0]['pairs']\n"
          "assert graded['scores']['paired_identity'] == "
          "sheet['hsps'][0]['components']['fractions']['paired_identity'] == 1.0\n"
          "assert graded['scores']['query_paired_coverage'] == "
          "sheet['union']['fractions']['query_paired_coverage'] == 0.5\n"
          "# the tool's own score stays out of the common sheet and is carried beside it unchanged\n"
          "assert graded['scores']['native_score'] == 20.0\n"
          "assert sheet['hsps'][0]['components']['native_scores']['bit_score'] == 20.0\n"
          '# a kept grading is checked against its kept cells, with no aligner run and no strings read '
          'again\n'
          'assert validate_biopython_correspondence(graded, kept) is None\n'
          "assert validate_blast_correspondence_instance(sheet, {'sheet': common_sheet, 'components': "
          'calculated}) is None\n'
          'changed = copy.deepcopy(graded)\n'
          "changed['scores']['paired_identity'] = 0.9\n"
          'try:\n'
          '    validate_biopython_correspondence(changed, kept)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'biopython_saved_correspondence_conflict'\n"
          'else:\n'
          "    raise AssertionError('a changed grading was accepted')\n"
          '# looked and found nothing: Biopython writes coverage 0; BLAST leaves it null and says so in its '
          'status\n'
          "none = grade_biopython_pairwise({'native_format': 'biopython_pairwise_native', 'aligned': False,\n"
          "    'mode': 'local', 'matrix': 'BLOSUM62', 'native_score': None, 'query_length': 6, "
          "'reference_length': 5},\n"
          "    molecule='protein')\n"
          "assert none['scores']['status'] == 'no_alignment' and none['scores']['query_paired_coverage'] == "
          '0.0\n'
          'empty = build_pairwise_artifacts(dict(result, hits=[]))[0]\n'
          "assert empty['status'] == 'no_reported_alignment'\n"
          "assert empty['union']['fractions']['query_paired_coverage'] is None",
 'runs': 'python',
 'with': ('build_biopython_pairwise_sheet',
          'correspondence_sheet_from_biopython',
          'project_biopython_scores',
          'calculate_biopython_pairwise_scores',
          'validate_biopython_correspondence'),
 'seen_in': (('grading/evolutionary_history_evidence_biopython_pairwise_grader.py',
              'the plainest adapter: build_biopython_pairwise_sheet reads one alignment and walks its path; '
              "_common_sheet ('Adapt measured cells; never manufacture another producer's traceback') fills "
              'the common sheet with an explicit no-alignment and complete original rows; '
              'project_biopython_scores picks the named scores with their denominators and written '
              'definitions; grade_biopython_pairwise does all three once and, asked, returns the '
              'correspondence to keep; validate_biopython_correspondence checks a kept one'),
             ('grading/sequence_homology_evidence_biopython_pairwise_grader.py',
              'the same file; its grade_biopython_pairwise is the one called where an alignment is made '
              '(tools/sequence_homology_evidence_tools.py, _align_one, with _retain_correspondence=True), '
              'and its build_biopython_pairwise_sheet is what the reference-site readers rebuild a kept '
              'sheet with; a ValueError from the grader there is kept beside the native result as a grading '
              "failure (_grade_supplied_result: 'Preserve native evidence when a grading input contract "
              "rejects it'), so a refused grading loses no native evidence"),
             ('grading/gene_context_evidence_biopython_pairwise_grader.py',
              'the same file; the gene context custody of tool gradings checks kept Biopython gradings with '
              'its validate_biopython_correspondence'),
             ('grading/structural_homology_evidence_biopython_pairwise_grader.py',
              'the same file; the structural homology custody checks kept gradings with it, and the '
              "structure contracts rebuild a kept alignment's sheet with its build_biopython_pairwise_sheet"),
             ('grading/pairwise_source_correspondence.py',
              'only the check-and-pick half of the Biopython grader, the same code; the sequence homology '
              'custody of tool gradings imports its validate_biopython_correspondence, while it takes its '
              "BLAST check from the BLAST grader's own file"),
             ('grading/evolutionary_history_evidence_blast_pairwise_grader.py',
              'the BLAST adapter: alignment_components and alignment_component_artifacts read each HSP and '
              "apply the search's qualifications; correspondence_sheet_from_blast_components fills the same "
              'common sheet, one row per HSP, with symbol width 3 on a translated nucleotide side; '
              "project_alignment_component writes the calculated cells back into the HSP's own shape; "
              'validate_blast_correspondence_instance checks a kept pairwise sheet, a database hit or a '
              'single HSP'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py',
              'the same file; the one grading/blast_graders.grade_blast_result uses (build_pairwise_sheet '
              'when no correspondence is kept, build_pairwise_artifacts when it is), and the one the '
              'sequence homology custody checks BLAST gradings with'),
             ('grading/structural_homology_evidence_blast_pairwise_grader.py',
              'the same file; the structural homology custody checks BLAST gradings with it'),
             ('grading/similarity_search_blast_pairwise_grader.py',
              'the same code with PROGRAM_UNITS written out; the gene context database grader and '
              'calculators measure HSPs with it, the gene context custody checks with it, and the literature '
              'closeness comparison grades its one pairwise report with it'),
             ('tools/alignment_correspondence.py',
              'the one common sheet and calculator every adapter fills: populate_correspondence_sheet '
              'refuses pairs that disagree with the counts; calculate_correspondence_components gives each '
              "row's cells and the union; _same is the exact comparison the checks use"),
             ('grading/sequence_homology_evidence_tool_grading_artifacts.py',
              'validate_tool_correspondence: one custody check that sends a Biopython sheet to the Biopython '
              'check and a BLAST sheet, or each hit of a database sheet, to the BLAST check'),
             ('grading/*_evidence_tool_grading_artifacts.py',
              'the gene context and structural homology custody modules make the same check with their own '
              'copies'),
             ('forms/*_evidence_protein_structure_contracts.py',
              "_check_snapshot rebuilds a kept alignment's sheet from its kept native result and uses it "
              'only if it comes out the same, complete or no_alignment'),
             ('calculations/*_blast_sequence_database.py',
              'the database calculation that gives each hit the qualification (the reported reference length '
              'and the searched stretch of the query) and reports each diagnostic as an issue of the search; '
              "it sets a hit's full length to null when the full sequences bound to that reference do not "
              'agree on one (_qualify_references), which is when the reported length is used to check the '
              "hit's HSPs"),
             ('calculations/*_blast_vdb_calculators.py',
              'measures each HSP with alignment_component_artifacts and passes the component into '
              "blast_hsp_column_correspondence; counts an HSP's positions only when both say its geometry is "
              'available'),
             ('grading/blast_pairwise_features.py',
              "a reader of the BLAST pairwise sheet that turns 'no_reported_alignment' into zero coverage "
              'itself'),
             ('literature/literature_pairwise_grading.py',
              'grades its one pairwise report with the similarity search copy, and its grading_features '
              "turns 'no_reported_alignment' into zero coverage itself in the same way")),
 'leads_to': (('grading/lessons/evolutionary_history_evidence_blast_pairwise_grader/project_blast_union/several_alignments_of_one_pair_measured_alone_and_joined_by_position.py',
               'when an aligner reports several alignments for one pair: how they are joined without adding '
               'them up'),
              ('tools/lessons/alignment_correspondence/populate_correspondence_sheet/one_closed_sheet_of_supplied_facts.py',
               'the common sheet an adapter fills, its four kinds of measurement, and what it refuses'),
              ('tools/lessons/alignment_correspondence/calculate_correspondence_components/ratios_and_coverage_from_a_saved_sheet.py',
               'what the one calculator gives back, and the several coverages that differ by population'),
              ('grading/lessons/gene_context_evidence_tool_grading_artifacts/retain_tool_grading/a_tools_whole_grading_kept_beside_its_output_and_read_back_by_source.py',
               'where the correspondence a grader returns is required and kept, and the custody check that '
               "calls these graders' checks when a grading is kept and read back"),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               'where the judging these graders leave out is done: the subscoring and scoring sheets that '
               'read their numbers'))}
