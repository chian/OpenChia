LESSON = {'topic': "A tool's whole grading is kept as one artifact beside the output it grades, on the go that graded "
          'it, and read back by source, checked but never graded again (three copies: two label it as a data '
          'product, one checks a kept correspondence once per process)',
 'use_when': "a tool's raw output is graded by code when the tool runs, and the whole graded sheet must be "
             'kept with that output so that summaries, credit and later steps all read the same numbers, '
             "found by the result they belong to, without grading again; an alignment's grading whose "
             'residue pairs must be kept beside its counts; a kept grading that later steps should find by '
             'kind and reuse instead of making it twice',
 'files': ('episode.py', 'credit.py', 'messages/internal_summary.py'),
 'with': ('source_tool_grading_entries', 'source_tool_gradings', 'validate_tool_correspondence'),
 'says': "Keep the whole grading of a tool's output as one artifact beside that output, and read it back by "
         'the result it belongs to. retain_tool_grading(store, provider=..., native_artifact_ref=..., '
         'grading=...) writes one canonical JSON artifact of MEDIA_TYPE under SCHEMA, holding the provider, '
         'the reference of the raw output it grades (which must already be an artifact record) and the '
         'grading, and returns its reference; it writes no other record. The caller names that reference in '
         'the auxiliary_artifact_refs of the source record it writes for the output. From then on every '
         'reader goes through the source: source_tool_grading_entries(store, source_ref) returns '
         "[{'artifact_ref', 'grading'}], every kept grading named in that source's auxiliary_artifact_refs, "
         'in that order, checked as it is read and never graded again; source_tool_gradings returns the same '
         'gradings without their references. Other artifacts kept with the source (a request, a log, a '
         'report) are passed over, and a source with no kept grading gives an empty list.\n'
         '\n'
         'The circumstance is a tool whose output is graded by code on the go that produced it. Every tool '
         'has a grader; grading follows every completed run with no further call and is never a choice of '
         "the Episode's model, so task.py never calls this: the tool or publication an Episode binds in "
         'episode.py calls it right after its grader, on the store the system hands that tool. The example '
         'tools keep the grading, write the source record that names it and, where they label it, its '
         'data-product row inside one store transaction, so one is never kept without the other. The grading '
         'is kept whole, not cut to what the current go reads, because the grader only extracts the facts of '
         'the run and judges nothing: the subscoring and scoring sheets above it make the judgements, and '
         'each of them, the summary a decision sees, the credit and a later tool all read the one sheet kept '
         'at grading; a sheet that judges can be changed and read the same kept facts again with no tool run '
         'or graded again. Take source_tool_grading_entries when a reader must name the kept artifact a '
         "number came from (the credit's candidate measurements keep a search's hits by the artifact they "
         'came from); take source_tool_gradings when the numbers alone are needed (the alignment-site reader '
         "picks a source's kept sheet by its schema). Later tools that build on an earlier result pick the "
         'earlier sheet the same way, by its schema.\n'
         '\n'
         "Reading checks custody, not science: a kept artifact's fields must be exactly those of its schema, "
         "and its provider and graded artifact must be the source's own (else ContractError "
         'tool_grading_source_custody_mismatch); a correspondence kept with a grading that should have none '
         'raises tool_grading_unexpected_correspondence, anything else that does not read '
         'invalid_tool_grading_artifact, and a reference that is not a source record '
         'tool_grading_source_required. Reading grants nothing: the caller has already established that the '
         "Episode holds the source, and 'Neither a source handle nor this function grants a child access to "
         "new data.'\n"
         '\n'
         "An alignment's grading is kept only together with its residue correspondence. When the grading's "
         'sheet schema is one of the alignment sheets (biopython_pairwise_sheet, blast_pairwise_sheet, '
         'blast_database_sheet, blast_database_sheet_record_locator, blast_database_sheet_population), the '
         "grading must carry a 'correspondence' (the common residue-correspondence sheet and its calculated "
         'components, which the graders return when called with _retain_correspondence=True). '
         'retain_tool_grading takes it out of the grading, checks it with validate_tool_correspondence(..., '
         'admission=True), which calculates the components again from the kept common sheet and compares '
         "them with those given and with the grading's own sheet and scores, and keeps it beside the grading "
         'under SCHEMA_WITH_CORRESPONDENCE. Without one it raises tool_grading_correspondence_required, one '
         'that does not agree tool_grading_correspondence_conflict, one given with any other kind of sheet '
         "tool_grading_unexpected_correspondence: a tool that keeps an alignment's grading grades it with "
         'the correspondence kept, and a tool of any other kind gives none. The calculation is made once, '
         'when the grading is kept; a reader compares the kept cells and the scores projected from the kept '
         "components and never calculates the alignment again ('admission alone evaluates the saved "
         'numerical sheet. Frozen readers compare stored facts and legacy projections in their source '
         "adapters.'). The correspondence is checked on reading but not returned. "
         'validate_tool_correspondence needs one instance for a Biopython pairwise alignment (at the empty '
         "pointer, with axis basis 'direct'), one at '/sheet' for a pairwise BLAST sheet and one per hit at "
         "'/sheet/hits/<i>' for a database sheet, each of the BLAST ones with axis basis 'reported'; the "
         'BLAST comparison checks the stored inputs and projections without calculating the HSPs again. Both '
         'callers turn its errors into ContractError, so a designer rarely calls it directly. In the example '
         'Episodes only tools keeping through the sequence-homology copy reach this part (among them the '
         'pairwise BLAST comparison, the BV-BRC BLAST search, and the Biopython alignment and the NCBI BLAST '
         'import of tools/sequence_homology_evidence_tools.py, which grade with the correspondence kept); '
         "the gene-context copy's caller keeps a grading with no sheet and the structural-homology copy's "
         'caller a scan sheet, which is no alignment sheet.\n'
         '\n'
         'The variation. Three copies keep one form: the same SCHEMA, SCHEMA_WITH_CORRESPONDENCE and '
         'MEDIA_TYPE strings, the same fields, the same keeping and the same reading, so a grading kept '
         "through one copy reads back through another (the Infernal call keeping reads the RNA family scan's "
         'grading, kept through the structural-homology copy, through the sequence-homology copy). Two '
         'adjustments were made.\n'
         '1. Labelling the kept grading as a data product (the sequence-homology and structural-homology '
         'copies): record_grading_product(store, grading_ref=..., grading=..., provider=..., source_ref=..., '
         "used=..., derived_from=()) writes its row as kind GRADING_KIND ('tool_grading_sheet') through "
         'records/data_products: generated by the source record, made from the artifacts the grader read '
         '(used, the graded artifact first), derived from their data-product rows, with the provider and the '
         "sheet's schema as settings. Its reuse key is a digest of the kind, the set of what was used and "
         'those settings, so the same artifacts graded by the same grader give the same key whichever source '
         'record made it, and a later step finds a held grading by kind (products, find_reusable) instead of '
         'making it again. A designer wants this when a kept grading is the input of another step: the '
         "Infernal call keeping finds the scan's gradings by kind and generating source and names them in "
         "derived_from of the call sheet it keeps. It reads grading['sheet']['schema'], so it labels only a "
         'grading that has a sheet; the gene-context copy, whose caller (the BV-BRC Data publication) keeps '
         'a grading with no sheet, has no such function. Not every caller labels: the native BLAST and HMMER '
         'publications keep through the sequence-homology copy without it.\n'
         '2. Checking a kept correspondence once per process (the sequence-homology copy): the module keeps '
         'the references already compared in a set and compares a kept correspondence only the first time '
         "that artifact is read; its comment gives why that holds: 'an artifact is addressed by its content, "
         "so its validation is the same every time it is read.' Every read still parses the artifact and "
         'checks its fields and custody. The other two copies compare on every read. A designer wants this '
         'when the same kept gradings are read many times in one process: the sequence-homology copy is the '
         "one the example Episodes' credit, summaries and later tools read through (the RNA family scan's "
         'own reader of its scans is the one that reads through the structural-homology copy).\n'
         'The copies also differ in which copies of the pairwise graders they compare a correspondence '
         "through (each evidence's own, the gene-context copy the similarity-search BLAST grader, the "
         'sequence-homology copy the standalone pairwise_source_correspondence for a Biopython sheet); the '
         'BLAST comparison is the same code in each, and the Biopython comparison rebuilds the same common '
         'sheet from the same kept cells, so nothing a designer builds turns on it.\n'
         '\n'
         'Fixed numbers: none. The list of alignment sheet schemas names the sheets that have a common '
         'correspondence, and the instance counts are what those sheets are; they are definitions, and no '
         'decision of an Episode turns on them.',
 'shows': 'import hashlib\n'
          'from function_library.grading.gene_context_evidence_tool_grading_artifacts import (\n'
          '    retain_tool_grading, source_tool_grading_entries, source_tool_gradings)\n'
          'from function_library.grading.gene_context_evidence_biopython_pairwise_grader import '
          'grade_biopython_pairwise\n'
          'from function_library.grading import sequence_homology_evidence_tool_grading_artifacts as '
          'labelling_copy\n'
          '\n'
          'class Rows:  # a stand-in for a work table: put returns the row it was given\n'
          '    def put(self, row):\n'
          '        return row\n'
          '\n'
          'class Store:  # a stand-in with the calls the module makes\n'
          '    def __init__(self):\n'
          '        self.rows, self.data = {}, {}\n'
          '    def artifact(self, content, media_type):\n'
          '        data = content.encode() if isinstance(content, str) else content\n'
          "        ref = 'artifact_' + hashlib.sha256(data).hexdigest()\n"
          "        self.rows[ref], self.data[ref] = {'record_type': 'artifact', 'media_type': media_type}, "
          'data\n'
          '        return ref\n'
          '    def get(self, ref):\n'
          '        return self.rows[ref]\n'
          '    def get_artifact(self, ref):\n'
          '        return self.data[ref]\n'
          '    def table(self, declaration):\n'
          '        return Rows()\n'
          '\n'
          'store = Store()\n'
          "raw = store.artifact(b'the raw output of a tool', 'text/plain')\n"
          "log = store.artifact(b'a log kept with it', 'text/plain')\n"
          "grading = {'sheet': {'schema': 'some_scan_sheet', 'hits': [3, 4]}}\n"
          "kept = retain_tool_grading(store, provider='tool_a', native_artifact_ref=raw, grading=grading)\n"
          '# the caller names the kept grading in the source record it writes for that output\n'
          "store.rows['source_1'] = {'record_type': 'source', 'provider': 'tool_a', 'artifact_ref': raw,\n"
          "                          'auxiliary_artifact_refs': [log, kept]}\n"
          "assert source_tool_grading_entries(store, 'source_1') == [{'artifact_ref': kept, 'grading': "
          'grading}]\n'
          "assert source_tool_gradings(store, 'source_1') == [grading]\n"
          '# the copies keep one form, so a grading kept through one reads back through another\n'
          "assert labelling_copy.source_tool_grading_entries(store, 'source_1') == [{'artifact_ref': kept, "
          "'grading': grading}]\n"
          '# a kept grading is read back only from a source of its own provider and output\n'
          "store.rows['source_2'] = {'record_type': 'source', 'provider': 'tool_b', 'artifact_ref': raw,\n"
          "                          'auxiliary_artifact_refs': [kept]}\n"
          'try:\n'
          "    source_tool_grading_entries(store, 'source_2')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'tool_grading_source_custody_mismatch'\n"
          'else:\n'
          "    raise AssertionError('a grading was read back from a source that did not make it')\n"
          '\n'
          "# an alignment's grading is kept only with its residue correspondence\n"
          "native = {'native_format': 'biopython_pairwise_native', 'aligned': True, 'mode': 'local',\n"
          "          'matrix': 'BLOSUM62', 'gap_open': -10.0, 'gap_extend': -0.5, 'native_score': 20.0,\n"
          "          'query_length': 6, 'reference_length': 5, 'aligned_query': 'ACDE', 'aligned_reference': "
          "'AC-E',\n"
          "          'coordinates': [[1, 3, 4, 5], [0, 2, 2, 3]], 'query_interval': [1, 5], "
          "'reference_interval': [0, 3]}\n"
          'try:\n'
          "    retain_tool_grading(store, provider='aligner', native_artifact_ref=raw,\n"
          "                        grading=grade_biopython_pairwise(native, molecule='protein'))\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'tool_grading_correspondence_required'\n"
          'else:\n'
          "    raise AssertionError('a pairwise grading was kept without its correspondence')\n"
          "aligned = retain_tool_grading(store, provider='aligner', native_artifact_ref=raw,\n"
          "    grading=grade_biopython_pairwise(native, molecule='protein', _retain_correspondence=True))\n"
          "store.rows['source_3'] = {'record_type': 'source', 'provider': 'aligner', 'artifact_ref': raw,\n"
          "                          'auxiliary_artifact_refs': [aligned]}\n"
          "(entry,) = source_tool_grading_entries(store, 'source_3')\n"
          "assert 'correspondence' not in entry['grading'] and entry['grading']['scores']['paired_identity'] "
          '== 1.0\n'
          '\n'
          '# the labelling copies: the same artifact graded by the same grader gives the same reuse key\n'
          'first = labelling_copy.record_grading_product(store, grading_ref=kept, grading=grading, '
          "provider='tool_a',\n"
          "                                              source_ref='source_1', used=[raw])\n"
          'again = labelling_copy.record_grading_product(store, grading_ref=kept, grading=grading, '
          "provider='tool_a',\n"
          "                                              source_ref='source_4', used=[raw])\n"
          "assert first['kind'] == 'tool_grading_sheet' and first['reuse_key'] == again['reuse_key']",
 'runs': 'python',
 'seen_in': (('grading/gene_context_evidence_tool_grading_artifacts.py',
              'the plainest copy: retain_tool_grading, source_tool_grading_entries, source_tool_gradings and '
              'validate_tool_correspondence, with no labelling and a kept correspondence compared on every '
              'read; it compares a Biopython correspondence through the gene-context Biopython grader and a '
              'BLAST one through the similarity-search BLAST grader'),
             ('grading/sequence_homology_evidence_tool_grading_artifacts.py',
              'the copy the example Episodes keep and read through: adds record_grading_product and '
              'GRADING_KIND, and the _VALIDATED set with its comment, by which a kept correspondence is '
              'compared once per artifact in a process; compares a Biopython correspondence through '
              'pairwise_source_correspondence and a BLAST one through the sequence-homology BLAST pairwise '
              'grader'),
             ('grading/structural_homology_evidence_tool_grading_artifacts.py',
              'adds record_grading_product as the sequence-homology copy does, but compares a kept '
              'correspondence on every read; compares through the structural-homology copies of the two '
              'pairwise graders'),
             ('records/bvbrc_data_publication.py',
              "the gene-context copy's caller: inside one store transaction it keeps the snapshot bytes, "
              "keeps the full grading with provider 'bvbrc_data' and names it in the source record's "
              "auxiliary_artifact_refs; the grading has no 'sheet', so it carries no correspondence and "
              'could not be labelled by record_grading_product'),
             ('tools/pairwise_blast_comparison.py',
              'a sequence-homology caller that reaches the correspondence part: grades with '
              '_retain_correspondence=True, then in one transaction keeps the grading, writes the source '
              'naming it, projects observations from the graded sheet and labels the grading'),
             ('tools/rna_family_scan.py',
              "the structural-homology copy's caller: keeps and labels the graded cmscan table in one "
              "transaction, with the table, its report, the query's sequence and the database's manifest as "
              "what the grading used and the table's and the report's own product rows as what it is derived "
              "from; rna_scan_inputs reads each held scan's kept sheet back through "
              'source_tool_grading_entries for the feature-calling summary'),
             ('tools/infernal_call_keeping.py',
              "a grading made from an earlier one: reads the scan's kept sheet by its schema through the "
              "sequence-homology copy, finds the scan's labelled gradings by kind and generating source, and "
              'names them in derived_from of the call sheet it keeps'),
             ('records/data_products.py',
              'record_product, reuse_key, products and find_reusable: what record_grading_product writes and '
              "how a labelled grading is found again; the 'tool_grading_sheet' kind and its terms"),
             ('tools/alignment_correspondence.py',
              'validate_correspondence_artifacts: with admission it calculates the components again from the '
              'kept common sheet; without, readers compare stored facts only'),
             ('grading/pairwise_source_correspondence.py',
              'validate_biopython_correspondence as the sequence-homology copy imports it: rebuilds the '
              'common sheet from the kept cells and compares it and the projected scores without grading '
              'again'),
             ('grading/candidate_measurements.py',
              "a credit's reader: every held search, scan and comparison is read through "
              "source_tool_grading_entries, a search's hits kept by the artifact they came from"),
             ('episodes/gene_annotation/feature_calling/messages/internal_summary.py',
              "a summary's reader: for each Prodigal source held it shows the searched sequence, genetic "
              'code, mode and gene count from the kept call sheet'),
             ('tools/alignment_site_native.py',
              "source_tool_gradings: the numbers alone, a held source's kept sheet picked by its schema"),
             ('literature/literature_pairwise_grading.py',
              "an Episode's own trimmed copy for one pairwise BLAST report: retain_grading keeps the grading "
              'with its correspondence in the same schema, media type and fields, and its '
              'record_grading_product labels it the same way')),
 'leads_to': (('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'why grading and keeping are code on the go that brings the result, never a choice of the '
               'model'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/graders_add_into_subscoring_sheets_that_add_into_the_score.py',
               'the sheets that read the kept gradings and make the judgements the grader leaves out'),
              ('records/lessons/data_products/record_product/a_made_thing_is_one_typed_row_with_its_provenance_passed_and_asked_for_by_reference.py',
               'the labelling adjustment: why a result others may use is labelled as a typed row where it is '
               'made'),
              ('records/lessons/data_products/find_reusable/a_held_product_of_the_same_kind_inputs_and_settings_is_found_before_a_job_makes_it_again.py',
               'what to put in used and settings so that a labelled grading is found again instead of made '
               'twice'),
              ('literature/lessons/literature_pairwise_grading/graded_report/one_report_is_graded_at_once_kept_whole_beside_its_native_report_and_labelled_as_a_product.py',
               'the same keeping and labelling made for the report of one pairwise comparison, graded at '
               'once and kept only after its correspondence is checked against the sheet'))}
