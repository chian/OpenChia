LESSON = {'topic': 'A made thing is kept as one typed row that says what it is, what it was made from, by what, with '
          "which settings and where it lies; code writes it through the tool's store, and others pass it and "
          'ask for it by its reference and kind: a label on held bytes, adjusted into the record of a build '
          'whose files stay where they were made',
 'use_when': 'a step makes or fetches something (an alignment, a search report, a built database, a masked '
             'input, a graded sheet) that another step, a child, a parent or a later go will use, and you '
             'must decide how it is kept, named, handed on, asked for and read back, so that nothing is '
             'lost, a step is sure it gets the right kind of thing, and a failed build stays on record with '
             'its reason',
 'files': ('task.py', 'credit.py', 'messages/internal_summary.py', 'messages/msg_to_child.py'),
 'with': ('products', 'require_product'),
 'says': 'Keep each made thing as one row of a declared work table, written in the unit that made it, by '
         'code, through the store the tool was handed. The row says what kind of thing it is, what it was '
         'made from, by which activity, with which settings, and where its bytes lie; it never carries the '
         'bytes. Every later use goes through the row: a child or a parent is handed its reference, a step '
         'asks for it by kind, a credit or a summary reads the rows back by a recorded column. The library '
         'has two forms: data_products, a label any tool puts on a result whose bytes the Episode holds, and '
         'prepared_data, the record of one preparation job, written whether the build succeeded or not, '
         'whose files stay on the resource that built them.\n'
         '\n'
         'What is the same in both.\n'
         '- One declared table (DATA_PRODUCTS, PREPARED_DATA): its columns, its key, and the columns that '
         'are record references. A row must have exactly the declared columns, and the store checks that '
         'every reference column names a record the writing unit can read (generated_by, used, derived_from '
         "and the artifact; or the input, the plan, the receipt, the job's handoff and closure rows). A row "
         'cannot claim a provenance the Episode does not hold.\n'
         "- Written through the tool's scoped store: record_product(ctx.store, ...) and put_prepared(ctx, "
         'values), which is ctx.store.table(PREPARED_DATA).put(values). The library function never opens the '
         'Store, so it cannot write for another Episode; the system fills the writing Episode, the unit and '
         'the operation key; a write outside a tool unit is refused (record_written_outside_a_tool_unit); '
         "what a unit that did not finish wrote is taken back when the run is resumed. A row's reference is "
         "a digest of the table, the run, the writing Episode and the row's declared key, so the same key "
         'written again is the next revision of the same row (equal values change nothing), never a second '
         'row; a row is never deleted.\n'
         "- Filled by code from what ran, never by a model's words: record_product takes the EDAM data type "
         "and format from the kind's entry in KINDS and computes the reuse key; prepared_values copies every "
         "column from the plan that ran and the evaluation of the job's receipt.\n"
         '- Passed by reference. A row can be read only by an Episode that holds it, and it goes to a child '
         'or up to a parent by naming its reference in a record_refs field, so handing the reference is '
         'handing the right to read it. products(reader, kind) and prepared_rows(reader, usable=...) take a '
         'reader, not ctx (reading needs no write rights, so the same call serves a tool, a credit and a '
         'summary), select by equality on a recorded column and return the held rows in receipt order. The '
         "readings the library makes, each for one decision: the sequence-homology head's internal summary "
         "lists each product by row reference, kind, EDAM terms, locations and settings, and the alignments' "
         'references apart, because its next choice turns on those; its message to a child hands down the '
         "rows of only the kinds that child's work reads; the all-against-all child's credit counts the "
         'kinds it holds, each once; a grader finds the product of a source by keeping the rows of a kind '
         'whose used or generated_by names it. Where the question is what the result says, read the graded '
         'sheet made from the artifact, not the row.\n'
         '- Asked for by kind, never by file name. require_product(reader, row_ref, kind) gives (row, None) '
         "when the row is held and of that kind, (None, 'data_product_not_held') or (row, "
         "'data_product_kind_mismatch') otherwise. It returns the problem instead of raising, so a check "
         'puts it in the list of things to fix with the field that named the row; a caller that cannot go on '
         "without the row raises it itself. Steps are chained this way: the all-against-all child's search "
         "needs a held 'blast_protein_database', its clustering a 'sequence_similarity_matrix', its commit a "
         "'sequence_clusters'; MetaCATS needs a 'multiple_sequence_alignment'. The check reads the row, "
         'never the bytes, so an Episode that holds the row but not the artifact can make it, and it checks '
         'only that the thing is held and of the kind: whether it is good is the work of its grading.\n'
         '\n'
         'What the label says (data_products). The kind is one entry of KINDS (a name, an EDAM data type, an '
         'EDAM format, a phrase); an unknown kind raises, so a new kind is added there. Several kinds may '
         'share EDAM terms; a requirement compares the kind, never the terms. The three links of W3C PROV '
         "each hold what their name says: generated_by is the record of the activity (the job's handoff row; "
         "the unit's source record for a result a local tool or a grader made); used lists what the activity "
         'read (it enters the reuse key); derived_from lists earlier product rows it was made from (lineage '
         "only, not in the key). settings is the closed JSON of the activity's parameters; locations lists "
         "{'service', 'path'} of other places the same bytes lie (the path in an outside service's "
         "workspace, which that service's applications take as an input without a second upload), and a "
         'location of any other shape raises. Three shapes recur: a graded sheet is itself a '
         "'tool_grading_sheet' product (used the graded artifacts, the graded one first; derived_from their "
         "product rows; settings the provider and the sheet's schema); one run that writes several files "
         'labels each as its own kind, with the same generated_by, used and settings, the main file first; a '
         'product made from a product names the earlier row in derived_from and, in used, what the activity '
         'read.\n'
         '\n'
         'What prepared_data adjusts, and why.\n'
         '- Identity. A data product is keyed by its artifact, whose reference is the digest of its bytes: '
         "the same bytes are always one row, and labelling them again with other values revises that row's "
         'label. So the all-against-all clustering looks for a held row of the same artifact before it '
         'records a try, and keeps the first label; when that partition was first made with another '
         'inflation or contrast, it reports the try as the same clustering (same_as_held). A prepared row is '
         "keyed by data_key, the plan's digest of the input's bytes, the kind and every option: the same "
         'build again is the next revision of one row.\n'
         '- Outcome. A data product has no state: only a thing that was made is labelled (the '
         'all-against-all search whose report fails its completeness check keeps nothing). A prepared row '
         "carries state ('usable', 'failed' or 'incomplete'), usable and the failure codes, and is written "
         'for every ended job whose listing was fetched (a launch the resource refused, or a fetch that '
         'failed, writes none), so a failed or half-finished build stays findable with its reason. Readers '
         'select by that column: a choice of which built thing to use reads the usable rows, a choice of '
         'what to do after a failure reads the others with their failure codes.\n'
         "- Where the bytes are. A data product's bytes are an artifact the Episode holds; locations only "
         'names other copies. A prepared row holds no files: it names the resource, the job, a placement '
         "prefix and each file's size and digest, and only the small records (plan, receipt, handoff, "
         "closure) are held. The prefix is the plan's output_prefix for a database build (a set of files "
         'under one prefix) and its output_name otherwise (one named file); the program is the last part of '
         "the first argument of the plan's first step, the build. Both read how the plan was written; no "
         'decision of an Episode turns on them.\n'
         '- Provenance. In a data product the caller decides what goes in used and settings. A prepared row '
         "has fixed columns for it: the input's reference, digest and record and residue counts, the program "
         'and the digest of the executable that ran.\n'
         '- Transaction. Every caller of record_product writes the row inside one store transaction with the '
         'records written beside it (the grading, the source record and, where the unit made the bytes '
         'itself, the artifact), so they commit together or not at all; establish_prepared holds none around '
         'put_prepared, so the prepared row commits in a transaction of its own.\n'
         '\n'
         "Circumstance. Label a data product where another step or Episode needs the thing's bytes, they are "
         'small enough to hold, and the step must be sure it is getting a thing of a certain kind. Keep a '
         'prepared row where the thing is large or lives on the resource that built it, where a later '
         'decision needs the evidence of how it was built (counts, digests, what the checks found) to decide '
         'whether to use it, and where a failed build must stay on record. The two work together in the '
         "all-against-all child: its database build writes the prepared row (the job's own record, which "
         "stays in the child), then packs the files into one archive kept as a 'blast_protein_database' "
         "product, generated by the build job's handoff row and derived from the sequence-set product; only "
         'the labelled products (their artifacts and rows) go up to the head.',
 'shows': 'from function_library.records.data_products import record_product, require_product\n'
          'from function_library.records.prepared_data import PREPARED_DATA, prepared_values\n'
          '\n'
          'class Table:\n'
          '    def __init__(self):\n'
          '        self.rows = []\n'
          '    def put(self, values):\n'
          "        row = {'id': 'row_' + str(len(self.rows) + 1), **values}\n"
          '        self.rows.append(row)\n'
          '        return row\n'
          '    def select(self, where=None):\n'
          '        return [r for r in self.rows if where is None or all(r[k] == v for k, v in '
          'where.items())]\n'
          'class Store:\n'
          '    def __init__(self):\n'
          '        self.tables = {}\n'
          '    def table(self, declaration):\n'
          '        return self.tables.setdefault(declaration.name, Table())\n'
          '\n'
          'store = Store()\n'
          "row = record_product(store, artifact_ref='artifact_aln', kind='multiple_sequence_alignment',\n"
          "                     generated_by='row_handoff', used=['artifact_seq', 'source_search'],\n"
          "                     settings={'candidates': ['a', 'b']})\n"
          "assert row['edam_data'] == 'http://edamontology.org/data_0863' and row['derived_from'] == []\n"
          "assert require_product(store, row['id'], 'multiple_sequence_alignment') == (row, None)\n"
          "assert require_product(store, row['id'], 'sequence_clusters')[1] == 'data_product_kind_mismatch'\n"
          "assert require_product(store, 'row_9', 'sequence_clusters') == (None, 'data_product_not_held')\n"
          '\n'
          "# a build that failed is recorded too, every column copied from the plan and the receipt's "
          'evaluation\n'
          "plan = {'key': 'abc123', 'kind': 'database_build', 'prepared_kind': 'protein_database',\n"
          "        'operation': {'molecule': 'protein', 'output_prefix': 'db/set'},\n"
          "        'input': {'artifact_ref': 'art_1', 'sha256': 'f0', 'records': 12, 'residues': 3400},\n"
          "        'steps': [{'argv': ['/opt/blast/bin/makeblastdb'], 'software': {'sha256': 'e1'}}]}\n"
          "evaluation = {'state': 'failed', 'usable': False, 'files': [], 'facts': {}, 'failure_codes': "
          "['output_missing']}\n"
          "prepared = prepared_values(plan, evaluation, resource_id='local', job='job_1', plan_ref='p', "
          'receipt_ref=None,\n'
          "                           handoff_ref='h', closure_ref=None)\n"
          "assert set(prepared) == set(PREPARED_DATA.columns) and prepared['data_key'] == 'abc123'\n"
          "assert prepared['usable'] is False and prepared['program'] == 'makeblastdb'",
 'runs': 'python',
 'seen_in': (('records/data_products.py',
              'DATA_PRODUCTS keyed by the artifact; record_product fills the EDAM terms from KINDS and the '
              'reuse key; products and require_product read rows the Episode holds, never bytes'),
             ('records/prepared_data.py',
              'the adjusted form: PREPARED_DATA keyed by data_key with state, usable, failure codes and '
              'placement columns; prepared_values copies only from plan and evaluation; put_prepared writes '
              'through ctx.store; prepared_rows selects by the usable column'),
             ('jobs/blast_preparation_run.py',
              'establish_prepared: the prepared row written for every ended job whose listing was fetched, '
              'usable or not, with no transaction held around it; prepare_locally writes none when the '
              'launch or the fetch is refused'),
             ('forms/blast_preparation_job.py',
              'compile_preparation: the plan and its key, the build as the first step'),
             ('tools/all_vs_all_run.py',
              'both forms on one path: prepare_database writes the prepared row, then the archive and its '
              "'blast_protein_database' row in one transaction; each later step requires the kind the one "
              'before kept; cluster looks for a held row of the same artifact before it records a try'),
             ('tools/bvbrc_msa_alignment.py',
              'the alignment and its grading kept as products, the workspace path in locations'),
             ('tools/bvbrc_metacats_search.py',
              'requirement_problems and plan: the alignment required by kind; the report derived from the '
              'alignment row'),
             ('tools/bvbrc_blast_search.py',
              'a report and the hit metadata named from it, the second derived from the first'),
             ('tools/hmmer_profile_scan.py',
              'record_scan_product: the texts of one scan labelled, each of its own kind'),
             ('tools/kraken2_classification.py',
              'several files of one run labelled together; the grading derived from all'),
             ('tools/rna_family_scan.py', 'the table and report of one scan, each its own kind'),
             ('tools/genomad_classification.py', 'the scores table and the taxonomy table of one run'),
             ('tools/vitap_assignment.py', 'the assignment and the lineages considered'),
             ('grading/sequence_homology_evidence_tool_grading_artifacts.py',
              'record_grading_product: a graded sheet as a product, provider and schema as settings'),
             ('grading/structural_homology_evidence_tool_grading_artifacts.py',
              'the same piece for structural evidence'),
             ('literature/literature_pairwise_grading.py', 'the same call for a graded literature sheet'),
             ('grading/candidate_measurements.py', 'products of a kind kept by what they used'),
             ('tools/infernal_call_keeping.py', 'grading products found by the source that generated them'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              'what the deciding model is shown of the held rows: reference, kind, EDAM terms, locations, '
              'settings'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/msg_to_child.py',
              'only the rows of the kinds the child reads go down, by reference'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/credit.py',
              'credit read from the kinds the Episode holds, not from what a tool said, each once'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/internal_summary.py',
              "the child's own account of the products it holds")),
 'leads_to': (('records/lessons/data_products/find_reusable/a_held_product_of_the_same_kind_inputs_and_settings_is_found_before_a_job_makes_it_again.py',
               'how a held thing is found by its key before a job makes it again, and what a repeat then '
               'costs and earns'),
              ('records/lessons/data_products/record_product/choosing_the_kind_and_its_edam_terms.py',
               'how a new kind is added and its EDAM data type and format chosen'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'the job path that writes the prepared row for every ended build, usable or not, and how a '
               'running job is come back to'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/who_writes_a_commission_and_what_travels_by_reference.py',
               'how a commission names every row a child reads by reference, so the child reads it from the '
               'store in custody and nothing is copied into the message'))}
