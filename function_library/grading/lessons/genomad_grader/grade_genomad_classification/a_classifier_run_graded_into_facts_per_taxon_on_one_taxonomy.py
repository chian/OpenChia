LESSON = {'topic': "The grader of a taxon classifier: one run on one sequence kept as the facts of the tool's own "
          'tables, per taxon and on one taxonomy, with no threshold; names turned into ids, and a name that '
          'does not resolve listed with why, never guessed',
 'use_when': 'grading what a classification tool says about one sequence (which organism, which lineage, '
             'which kind of DNA) on the go that ran it; putting several classifiers, some reporting taxon '
             'ids and some reporting names, on one taxonomy so that nested calls and rival calls can be told '
             'apart; keeping a name that cannot be placed visible instead of dropping or guessing it; '
             'deciding what a grader of a classifier keeps and what it leaves to the scoring sheet',
 'files': ('episode.py', 'task.py', 'credit.py'),
 'says': "A grader of a classifier turns one run on one sequence into a sheet of what the tool's own tables "
         'state, taxon by taxon, with every taxon written as an id of one taxonomy and as the same row on '
         'every sheet: taxon_id, name, rank_code, parent_taxon_id and lineage_taxon_ids (the ids from just '
         'below the root down to the taxon). The prepared taxonomy writes its rank codes as Kraken 2 writes '
         'them, so a rank code means the same on every sheet. It holds no threshold and no weight. Counts, '
         'scores and confidence levels are kept as the tool wrote them, and what they are worth is decided '
         'later by the scoring sheet of candidate taxa (taxon_candidates), which turns each sheet into bits '
         'at taxa and sees from the lineages that a family one tool names holds the genus another names '
         '(nested, so supporting) or does not (rivals). Three graders are built this way: Kraken 2 (k-mers '
         'against an index), geNomad (the kind of DNA, and a virus lineage from marker genes) and VITAP '
         '(virus lineages from protein hits).\n'
         '\n'
         "What all three share. Each is a pure function handed the text of the tool's native tables, the "
         'name of the sequence and the taxonomy to read against: it reads no file and runs nothing. The '
         "library's tool for each program calls it right after a completed run, adds which database made the "
         "tables (the grader, handed only text, cannot know: geNomad and VITAP get grading['database'] with "
         "name and version, Kraken 2 grading['index'] with the index's name, version and the taxa it "
         'covers), and keeps the grading; the scoring sheet names each test by that database. geNomad and '
         'VITAP keep only the rows of the named sequence; Kraken 2 does not pick its line out but refuses a '
         "line of another sequence. Each refuses input it cannot read as the tool's format (an empty table, "
         'a missing column, a Kraken 2 line without its five fields, a VITAP lineage without its eight '
         'ranks) or that holds a row too many (Kraken 2 exactly one output line, of the named sequence and '
         'length; geNomad exactly one row of the kind of DNA and at most one of the gene taxonomy; VITAP at '
         "most one settled lineage). 'Nothing found' is a fact on the sheet, not an error: an unclassified "
         "Kraken 2 line has assigned_taxon_id None, geNomad's gene_taxonomy is None when no gene matched a "
         "marker with a taxonomy, and VITAP's 'best' is None when it assigned nothing. Where the tool "
         'considered more than its call, the grader keeps all of it: Kraken 2 every taxon with a k-mer of '
         'its own or below it, not only the taxon it assigned; VITAP every lineage it considered beside the '
         'one it settled on (its table of them holds the same lineage cut at different depths, so the reader '
         'of the sheet must not count those twice). The scoring sheet then decides how much each counts.\n'
         '\n'
         'Adjusted by how the tool names taxa. (1) A tool that writes ids of a taxonomy it carries itself '
         "(Kraken 2: the index's ktaxonomy.tsv, which is NCBI's): the grader reads that taxonomy "
         '(read_taxonomy) and walks its lineages (lineage, the same walk as ncbi_taxonomy.lineage, so its '
         "rows read like the others'). Because the taxonomy is the one that made the output, every id of the "
         'output must be in it, and an id that is not raises: here a missing id is broken input, not a fact. '
         '(2) A tool that writes names (geNomad, VITAP): the grader is handed the prepared NCBI taxonomy and '
         'turns each name into an id with ncbi_taxonomy.resolve (the scientific name of exactly one taxon, '
         'failing that a synonym or equivalent name of exactly one), writes the row with taxon_row, and '
         "records the taxonomy's name and version on the sheet ('taxonomy'). A name that does not resolve "
         "goes to 'unresolved_names' with its state, 'unknown' or 'ambiguous', adds nothing to the scoring, "
         'and stays visible. This is the design for a tool whose names may come from another release of the '
         "taxonomy: VITAP's database is of an earlier release of the virus taxonomy, NCBI keeps many earlier "
         'names as synonyms and those resolve, and a name it does not keep is reported, never matched by '
         "guess. Use (1) when the tool ships the taxonomy its ids come from, (2) whenever the tool's taxa "
         'must cross onto a taxonomy it did not write.\n'
         '\n'
         'Within (2), two ways to resolve a lineage. geNomad writes one lineage from the realm down (never '
         "below family): every name is resolved, each that resolves gives a row in 'taxa' in the lineage's "
         "order, 'deepest_taxon_id' is the last of them (None when none resolved), and an unresolved name at "
         "any depth is listed. VITAP writes eight names from species up to realm for each lineage, '-' where "
         'it settled on none and a bracketed placeholder where the taxonomy has no name; those two are not '
         "names and are passed over. It stops at the finest name that resolves: one 'taxon' row per lineage, "
         "whose lineage_taxon_ids carry the coarser taxa, and 'unresolved_names' holds only the finer names "
         'that did not resolve, each with its rank. The scoring sheet reads only the deepest (finest) '
         'resolved taxon of a lineage in either case.\n'
         '\n'
         'Adjusted by what the tool states. Kraken 2 states counts per taxon: the k-mers of the sequence '
         '(all, without a taxon, ambiguous, with a taxon) and, per taxon, kmers_direct (mapped to the taxon '
         'itself) and kmers_clade (to it or anything below it). A k-mer the index maps to a family counts in '
         "the family's clade and every clade above it and in no genus row, since it says nothing of which "
         'genus; a k-mer mapped to the root counts among those with a taxon and stands in no row. Rows are '
         'ordered by depth, then most k-mers in the clade, then id. geNomad states besides its lineage a '
         "kind of DNA: three scores (chromosome, plasmid, virus) that sum to 1, the genes' count and "
         'agreement (the share of their weight that agrees on the lineage); the sheet also carries '
         "'kind_taxa', the rows of Viruses and of cellular organisms, so that the scores of the kind have "
         'taxa to sit at (a chromosome or a plasmid is of a cell). VITAP states for each lineage its '
         'lineage_score, and for the settled one a confidence level, kept as written and refused when it is '
         "not one of VITAP's three. A designer grading another classifier copies the adjustment that matches "
         'what that tool states: counts per taxon kept both own and with everything below; a kind stated '
         'beside the taxa given taxa to sit at; a pick and its alternatives both kept.\n'
         '\n'
         'Fixed values. The NCBI ids of Viruses (VIRUSES, 10239) and cellular organisms (CELLULAR, 131567) '
         "and the root's id 1 are facts of the taxonomy; Kraken 2's five tab-separated fields, '0' for a "
         "k-mer with no taxon, 'A' for an ambiguous one and '|:|' between mates (refused for one sequence), "
         "the five '|'-separated fields of ktaxonomy.tsv, VITAP's eight ranks and its three confidence "
         "levels are the tools' formats. Kraken 2's lineage walk raises when it runs longer than the "
         'taxonomy has taxa, a guard against a parent chain that loops. No decision of an Episode turns on '
         'any of these.\n'
         '\n'
         'In the library the organism identification Episode binds the three tools in its task (TOOLS); a go '
         "runs one, the tool grades the run at once, and the Episode's credit scores the sheets through "
         'taxon_candidates.',
 'shows': 'from function_library.grading.genomad_grader import CELLULAR, VIRUSES, '
          'grade_genomad_classification\n'
          'from function_library.grading.kraken2_grader import grade_kraken2_classification\n'
          'from function_library.grading.vitap_grader import grade_vitap_assignment\n'
          '\n'
          '# a made-up taxonomy, in the form ncbi_taxonomy.load_taxonomy gives, and the same taxa as a '
          'Kraken 2 index carries them\n'
          "nodes = {1: ('root', 1, 'R'), VIRUSES: ('Viruses', 1, 'D'), CELLULAR: ('cellular organisms', 1, "
          "'R1'),\n"
          "         500: ('Some realm', VIRUSES, 'D1'), 11000: ('Some family', 500, 'F'), 12000: ('Some "
          "genus', 11000, 'G')}\n"
          "taxonomy = {'manifest': {'name': 'made-up taxonomy', 'version': '1'},\n"
          "            'nodes': {taxon: {'parent': parent, 'rank_code': code, 'name': name} for taxon, "
          '(name, parent, code) in nodes.items()},\n'
          "            'names': {name: {'scientific name': [taxon]} for taxon, (name, _, _) in "
          'nodes.items()}}\n'
          "index_taxonomy = ''.join(f'{taxon}\\t|\\t{parent}\\t|\\t{code}\\t|\\t0\\t|\\t{name}\\n' for "
          'taxon, (name, parent, code) in nodes.items()\n'
          '                         if taxon != CELLULAR)\n'
          '\n'
          "# Kraken 2 states ids of its index's own taxonomy: k-mer counts per taxon, every taxon with a "
          'k-mer kept\n'
          'kraken2 = grade_kraken2_classification(\n'
          "    output_text='C\\tquery\\t12000\\t60\\t0:5 12000:20 11000:10 A:2 0:3 12000:5\\n', "
          'taxonomy_text=index_taxonomy,\n'
          "    sequence_name='query', sequence_length=60)['sheet']\n"
          '# geNomad states the kind of DNA and a lineage by name, realm down; VITAP the lineage it settled '
          'on and all it considered\n'
          'genomad = grade_genomad_classification(\n'
          '    '
          "aggregated_text='seq_name\\tchromosome_score\\tplasmid_score\\tvirus_score\\nquery\\t0.02\\t0.01\\t0.97\\n',\n"
          '    '
          "taxonomy_text='seq_name\\tn_genes_with_taxonomy\\tagreement\\ttaxid\\tlineage\\nquery\\t4\\t0.9\\t11000\\tViruses;Some "
          "realm;Some family\\n',\n"
          "    sequence_name='query', taxonomy=taxonomy)['sheet']\n"
          "lineage = 'Old species name;Some genus;Some family;[unnamed order];-;-;-;Some realm'\n"
          'vitap = grade_vitap_assignment(\n'
          "    best_text='Genome_ID\\tlineage\\tlineage_score\\tConfidence_level\\nquery\\t' + lineage + "
          "'\\t3.19\\tHigh-confidence\\n',\n"
          "    all_text='Genome_ID\\tlineage\\tlineage_score\\nquery\\t' + lineage + '\\t3.19\\n', "
          "sequence_name='query', taxonomy=taxonomy)['sheet']\n"
          '\n'
          '# the three sheets meet on one taxonomy: the same ids and the same lineages, so nested calls can '
          'be seen as nested\n'
          "genus = [row for row in kraken2['taxa'] if row['taxon_id'] == 12000][0]\n"
          "assert genus['lineage_taxon_ids'] == vitap['best']['taxon']['lineage_taxon_ids'] == [VIRUSES, "
          '500, 11000, 12000]\n'
          "assert genomad['deepest_taxon_id'] == 11000 and genomad['taxa'][-1]['lineage_taxon_ids'] == "
          '[VIRUSES, 500, 11000]\n'
          '# facts with no judgement: counts, scores and the confidence as the tool wrote them\n'
          "assert (genus['kmers_direct'], genus['kmers_clade']) == (25, 25) and kraken2['kmers']['all'] == "
          '45\n'
          "assert genomad['kind']['virus_score'] == 0.97 and vitap['best']['confidence_level'] == "
          "'High-confidence'\n"
          '# a name that does not resolve is listed with why, never guessed\n'
          "assert vitap['best']['unresolved_names'] == [{'rank': 'species', 'name': 'Old species name', "
          "'state': 'unknown'}]\n"
          "# an id that is not in the index's own taxonomy is broken input, refused\n"
          'try:\n'
          "    grade_kraken2_classification(output_text='C\\tquery\\t99\\t60\\t99:45\\n', "
          'taxonomy_text=index_taxonomy,\n'
          "                                 sequence_name='query', sequence_length=60)\n"
          "    raise AssertionError('an id outside the index taxonomy was taken')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'kraken2_taxon_not_in_the_index_taxonomy:99'\n",
 'runs': 'python',
 'seen_in': (('grading/genomad_grader.py',
              'grade_genomad_classification: names resolved one by one on the prepared taxonomy, a row for '
              'each that resolves, deepest_taxon_id the last; the kind of DNA as three scores; kind_taxa, '
              "the rows of Viruses and cellular organisms (VIRUSES, CELLULAR) that the kind's scores sit at"),
             ('grading/vitap_grader.py',
              "grade_vitap_assignment and _lineage: eight names finest first, '-' and bracketed placeholders "
              "passed over, the finest name that resolves taken as the lineage's one taxon and only the "
              'finer unresolved names listed; the settled lineage with its confidence level '
              '(CONFIDENCE_LEVELS) and every lineage considered'),
             ('grading/kraken2_grader.py',
              "grade_kraken2_classification with read_taxonomy and lineage: ids of the index's own taxonomy "
              'read from its ktaxonomy.tsv, so an id not held raises; kmers_direct and kmers_clade per '
              "taxon; the walk's guard is the number of taxa held"),
             ('grading/ncbi_taxonomy.py',
              'resolve, taxon_row and identity, shared by the geNomad and VITAP graders; lineage is the walk '
              "Kraken 2's own lineage repeats on the index's taxonomy"),
             ('grading/taxon_candidates.py',
              'READERS (_kraken2, _genomad, _vitap): where the judgement the graders leave out is made, each '
              'sheet turned into bits at taxa'),
             ('tools/kraken2_classification.py',
              "calls the grader right after a completed run with the text of the index's ktaxonomy.tsv and "
              "adds grading['index'] with the taxa the index covers"),
             ('tools/genomad_classification.py',
              'loads the prepared taxonomy from its manifest, calls the grader right after a completed run '
              "and adds grading['database']"),
             ('tools/vitap_assignment.py',
              'loads the prepared taxonomy from its manifest, calls the grader right after a completed run '
              "and adds grading['database']"),
             ('episodes/gene_annotation/organism_identification/task.py',
              'TOOLS binds kraken2_classify, genomad_classify and vitap_assign; each go chooses one run'),
             ('episodes/gene_annotation/organism_identification/credit.py',
              'the Episode that runs the three tools scores their sheets through taxon_candidates')),
 'leads_to': (('grading/lessons/ncbi_taxonomy/prepared_taxonomy/the_taxa_of_every_sheet_placed_on_one_prepared_taxonomy.py',
               'the rule by which a name becomes one id or is reported unknown or ambiguous, and the row '
               'every classification sheet writes for a taxon'),
              ('grading/lessons/differential_credit/sheet_weight/one_scale_for_every_kind_of_test.py',
               "what the scoring side makes of these facts: each classifier's sheet read into bits of at "
               'most 1 at taxa, and weighed so a strong result of any tool counts about 1'),
              ('grading/lessons/taxon_candidates/target_table/nested_candidates_add_up_and_claims_wait.py',
               "how the sheets' taxa are then compared by lineage alone, so nested calls add up and only "
               'calls on different branches are rivals'),
              ('episodes/lessons/gene_annotation/organism_identification/grader_subscoring_sheet_scoring_sheet.py',
               'the Episode that runs the three tools: each run graded on the go that made it and counted at '
               'once'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/a_grader_for_each_kind_records_facts_and_judges_no_number.py',
               'the same rule for graders built for each kind of experiment: record what the source states, '
               'judge no number'))}
