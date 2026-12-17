LESSON = {'topic': 'The taxa of every sheet placed on one prepared taxonomy: a name turned into one id or said to be '
          'unknown or ambiguous, every taxon written as the same row, and the taxonomy named on the sheet',
 'use_when': 'several tools or searches report organisms differently (some as taxon ids, some as names) and '
             'scoring code must compare their taxa, see which lies inside which, and never guess a name it '
             'cannot place; reading a very large reference tree without holding it in memory',
 'files': ('credit.py', 'task.py'),
 'with': ('identity', 'lineage', 'load_taxonomy', 'resolve', 'taxon_row'),
 'says': 'Scoring code that compares taxa from several tools puts them all on ONE prepared taxonomy and '
         "writes every taxon as the same row, {'taxon_id', 'name', 'rank_code', 'parent_taxon_id', "
         "'lineage_taxon_ids'} (taxon_row; the lineage is the ids from just below the root, id 1, down to "
         "the taxon itself). Once every sheet's taxa are rows of one taxonomy, one rule compares them all: a "
         "taxon lies inside another when the other's id is in its lineage, which is how the scoring sheet of "
         'candidate taxa tells nested calls (support) from rivals without opening any taxonomy again, and '
         'why a claim kept elsewhere need carry nothing but a taxon id.\n'
         '\n'
         'The parts. The prepared taxonomy is named by a manifest (name, version, and its two files): '
         'nodes.tsv, sorted by taxon id (parent, NCBI rank, rank code, scientific name, the genetic code the '
         'taxonomy gives the taxon), and names.tsv, sorted by name (name, name class, taxon id; scientific '
         'names, synonyms and equivalent names). load_taxonomy(manifest_path) maps both files into memory '
         'and finds a line by halving, keeping each taxon once read, since the whole taxonomy has three '
         "million taxa; it gives {'manifest', 'nodes', 'names'}. resolve(taxonomy, name) turns a name a tool "
         "writes into (id, 'resolved') when it is the scientific name of exactly one taxon, or, failing "
         "that, a synonym or equivalent name of exactly one; (None, 'ambiguous') when the first of those two "
         "kinds that holds the name holds it for several taxa; (None, 'unknown') when the name is not held. "
         "The second kind matters where a tool's own reference is of an older release: a name since replaced "
         "is kept by NCBI as a synonym and still resolves. identity(taxonomy) is the manifest's {'name', "
         "'version'}, which the geNomad and VITAP sheets write as 'taxonomy' so each says which tree its ids "
         'and lineages come from.\n'
         '\n'
         'Two ways in, for two circumstances. Scoring code reaches the tree directly: prepared_taxonomy() '
         'loads the manifest at one fixed place (PREPARED_MANIFEST) the first time and keeps it for the life '
         'of the process, because the taxonomy is a fixed fact and not a property of a run. The scoring '
         "sheet of candidate taxa places each search's taxon claim on it (and only when a claim test is "
         "held), the value of a hit list reads the family of each hit's taxon from it, the sheet of feature "
         'calls reads the genetic code of the leading candidate taxon from it, and the sequence homology '
         "evidence Episode's forecast reads which kind of organism (viral, bacterial, archaeal, eukaryotic) "
         "the leading candidate's lineage lies in. A step that runs a tool reporting names (geNomad, VITAP) "
         "is instead handed the manifest's path by a run setting ('taxonomy' of the organism identification "
         'Episode; a tool whose settings are absent is not offered), loads it with load_taxonomy, and keeps '
         "the manifest's bytes among what its products used. The two meet only when that setting names the "
         "same prepared taxonomy as the fixed place: no code compares them, and the 'taxonomy' the geNomad "
         'and VITAP sheets record is the only place a mismatch would show.\n'
         '\n'
         "The k-mer classifier is the variation. Its index carries its own taxonomy (the index's "
         'ktaxonomy.tsv, read whole into a table), whose ids are the NCBI ids the prepared taxonomy holds, '
         "and its grader writes rows of the same form with its own lineage. The prepared taxonomy's rank "
         'codes are written as Kraken 2 writes them, so a rank code means the same in every row, whichever '
         'taxonomy gave it: the candidate rows the organism identification Episode reports up, from k-mer '
         "sheets and from the prepared taxonomy alike, are checked against one set of Kraken 2's codes, and "
         "the hit list's value finds a family by the code 'F'. A designer whose tool reports ids from a tree "
         'it carries reads that tree and writes the same row; a tool that reports names goes through '
         'resolve.\n'
         '\n'
         'Nothing is guessed. A name that does not resolve is kept on the sheet with its state (the geNomad '
         'grader resolves every name of its lineage and lists the rest; the VITAP grader takes the finest '
         'name that resolves and lists the finer ones that did not). A taxon the taxonomy does not hold '
         "makes lineage raise ValueError('taxon_not_in_the_prepared_taxonomy:<id>') and taxon_row raise "
         "KeyError, so code that may meet one asks 'taxon in nodes' first and says so: the scoring sheet "
         "lists such a claim as not placed ('taxon_not_in_taxonomy'), and the hit list's family is None. "
         'prepared_taxonomy raises as opening a missing file does where the taxonomy is not installed.\n'
         '\n'
         'Fixed numbers. The place of the prepared manifest is the taxonomy itself, a fact of the scoring '
         "and no decision of an Episode. ROOT (1) is the taxonomy's own root. lineage's walk of more than "
         '200 steps raising is a guard that ends the loop on a chain of parents that never reaches the root '
         "(the k-mer grader's walk guards with the size of the table it holds); no decision turns on either. "
         'The cache of the loaded taxonomy has no bound because there is one taxonomy.',
 'shows': 'from function_library.grading.ncbi_taxonomy import identity, resolve, taxon_row\n'
          '\n'
          '# a made-up taxonomy in the form load_taxonomy gives\n'
          "taxonomy = {'manifest': {'name': 'made-up taxonomy', 'version': '1'},\n"
          "            'nodes': {10239: {'parent': 1, 'name': 'Viruses', 'rank_code': 'D'},\n"
          "                      600: {'parent': 10239, 'name': 'Some family', 'rank_code': 'F'},\n"
          "                      601: {'parent': 600, 'name': 'Some virus', 'rank_code': 'S'}},\n"
          "            'names': {'Some family': {'scientific name': [600]},\n"
          "                      'An older family name': {'synonym': [600]},\n"
          "                      'Shared name': {'synonym': [600, 601]}}}\n"
          '# the names a tool writes: each one id, or said plainly to be unknown or ambiguous\n'
          "for name in ('Some family', 'An older family name', 'Shared name', 'Not held'):\n"
          '    print(name, resolve(taxonomy, name))\n'
          "# the row every sheet writes; a taxon lies inside another when the other's id is in its lineage\n"
          'row = taxon_row(taxonomy, 601)\n'
          "print(row, 600 in row['lineage_taxon_ids'])\n"
          'print(identity(taxonomy))\n',
 'runs': 'python',
 'seen_in': (('grading/ncbi_taxonomy.py',
              'the six parts of the one point: load_taxonomy reading the two sorted files in place, '
              "prepared_taxonomy at the fixed place loaded once, resolve's two kinds of name, lineage and "
              'taxon_row giving the one row, identity'),
             ('grading/genomad_grader.py',
              'a tool that reports a lineage as names: every name resolved, the resolved ones as rows in '
              "order, the rest in 'unresolved_names' with their state, the deepest resolved taxon kept, "
              "Viruses and cellular organisms placed as rows too, and the taxonomy's identity on the sheet"),
             ('grading/vitap_grader.py',
              'a tool whose reference is an older release: the finest name that resolves gives the taxon, '
              "the finer names that did not are listed with why, and the taxonomy's identity is on the "
              'sheet'),
             ('grading/kraken2_grader.py',
              'the variation: a tool that reports ids from the taxonomy its index carries; that taxonomy is '
              'read whole and its own lineage writes rows of the same form, guarded by the size of its '
              'table'),
             ('grading/taxon_candidates.py',
              "where the rows meet: every sheet's rows compared by lineage alone, and a claim's taxon placed "
              'on the prepared taxonomy only when the taxonomy holds it, otherwise listed as '
              "'taxon_not_in_taxonomy'"),
             ('grading/search_taxon_claims.py',
              'a claim carries only a taxon id; the scoring that reads it holds the tree'),
             ('episodes/gene_annotation/organism_identification/messages/final_to_parent.py',
              "RANK_CODES: Kraken 2's rank codes, the one set every candidate row's rank code is checked "
              'against, whichever taxonomy the row came from'),
             ('grading/hit_list_claim.py',
              "the family of a hit's taxon read from the prepared taxonomy by its rank code, None when the "
              'taxon is not held'),
             ('grading/feature_candidates.py',
              'expected_readings: the genetic code the prepared taxonomy gives the leading candidate taxon '
              'and its rival'),
             ('episodes/gene_annotation/sequence_homology_evidence/credit.py',
              "situations: the kind of organism the leading candidate's lineage lies in, read with lineage "
              'on the prepared taxonomy, for the forecast of a database search'),
             ('episodes/gene_annotation/organism_identification/task.py',
              "the 'taxonomy' setting: the manifest handed to the steps of the tools that report names; a "
              'tool whose settings are absent is not offered'),
             ('tools/genomad_classification.py',
              "the step loads the handed manifest with load_taxonomy for the grader and keeps the manifest's "
              'bytes among what its products used'),
             ('tools/vitap_assignment.py',
              'the same as the geNomad step: load_taxonomy on the handed manifest, the manifest kept among '
              'what was used')),
 'leads_to': (('grading/lessons/genomad_grader/grade_genomad_classification/a_classifier_run_graded_into_facts_per_taxon_on_one_taxonomy.py',
               'whole graders built on this: resolve and taxon_row for tools that report taxa as names, and '
               'the lineage of a tool that carries its own taxonomy, written in the same row'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               "where every sheet's rows meet: compared by lineage alone, and a claim whose taxon the "
               'taxonomy does not hold listed as not placed'),
              ('grading/lessons/hit_list_claim/claim_value/reading_a_ranked_hit_list_into_claims_and_valuing_each.py',
               "how the family of a hit's taxon, read from the tree by its rank code, sets the taxa share of "
               'a ranked list'),
              ('grading/lessons/feature_candidates/held_readings/one_reading_of_the_whole_sequence_weighed_by_the_organism.py',
               'how the genetic code the taxonomy gives the leading taxon and its rival weighs gene findings '
               'made under each code'))}
