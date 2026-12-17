LESSON = {'topic': 'Nested candidates never compete: their support adds up along the nesting (down a lineage to finer '
          'taxa, up from parts to the whole feature), and evidence that fits no candidate waits, never '
          'opening one, until a candidate it fits is listed',
 'use_when': 'scoring candidates that nest inside one another (a family holds its genera and species, a gene '
             'holds its coding sequence, a coding sequence its peptides) so that agreeing evidence at '
             'different depths adds up instead of competing; deciding whether two calls of a hierarchy '
             'disagree or only differ in depth; evidence that comes as a by-product or states only part of a '
             "thing (the taxa a search's hits name, a local alignment that finds part of a gene) and should "
             'add to the candidates other tools found without opening its own',
 'files': ('credit.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'Where candidates nest, a candidate and one inside it are never rivals: they are different '
         'supporting bits of information, and rivals are calls that differ and are not nested. Their support '
         'adds up along the nesting, and a partial statement (a claim) adds to every candidate it fits, '
         'never opens a candidate, and, where it fits none, waits in view with its support. The two nested '
         'sheets apply this in opposite directions, and their claims are paid in two ways.\n'
         '\n'
         "TAXA: SUPPORT FLOWS DOWN (taxon_candidates.target_table). A candidate's score is, summed over the "
         "tests, the sheet's weight times the test's bits along its lineage: at the candidate and at each of "
         'its ancestors. A bit at a family counts for the family and for every listed genus, species or '
         'strain inside it, and for nothing above it, so the finest candidate the signals agree on has the '
         "most score. This is a simple example of coherence: a k-mer classifier's call at a species and a "
         "protein classifier's call at its family add up in the species' score, because together they make "
         "one picture. A candidate admitted after earlier tests starts from its deepest listed ancestor's "
         'score, which already holds those bits, plus its own and the claims held before it on its lineage, '
         "so its score does not depend on the order the tests came in; 'sheets' keeps per candidate how much "
         "each sheet gave. nested(first, second) is true when either taxon is on the other's lineage (a "
         'lineage holds the ids from below the root down to the taxon itself).\n'
         "Claims of taxa: a claim test (the taxa a database search's hits name, sheet family 'search_hits') "
         'carries only a taxon id and a bit per claim; the table places each on the one prepared taxonomy, '
         'loaded only when a claim test is held, so the search that made it needs to know nothing of the '
         'tree. A claim at taxon T adds its weighted bit to every listed candidate that is T or lies inside '
         'T, whenever it was held, and never admits one. A claim no listed candidate is or lies inside '
         "waits, listed in 'waiting' with its reason: 'finer_than_its_candidate' (a listed candidate is on "
         'its lineage: it agrees as far as the candidate goes and says more), which earns once half its '
         'weighted bit when, at the moment it is held, a listed candidate is on its lineage and none is it '
         'or inside it, and it is the first claim held at its taxon (the reason is read from the candidates '
         'listed at the end, so a claim held before its candidate was listed shows this reason with no '
         "half); 'no_candidate_on_its_lineage' (it disagrees with what is listed, or nothing is listed), "
         "which earns nothing; 'taxon_not_in_taxonomy', which cannot be placed, earns nothing and is listed "
         "so that the gap is visible: it is never guessed. A claim's weighted bit is paid at most once in "
         "all, through its half and any entry it later counts in ('outstanding_claim_support' is what the "
         "placed claims can still earn). A claim also moves the leading pair's scores and its test is paid "
         'that differential, so a claim that makes another candidate take the lead is paid by the gain it '
         'caused. With no claim test held the table is exactly what it is without claims. The half is a '
         'weight inside the scoring: what an agreeing but unchecked finer statement is worth.\n'
         '\n'
         'FEATURE CALLS: SUPPORT FLOWS UP (feature_candidates.target_table). Nesting is by TYPE, not by '
         "size: within(inner, outer) is true when outer's type is above inner's in the type hierarchy "
         '(feature_types.ABOVE: a mature peptide or a domain under a coding sequence, a coding sequence '
         'under a gene, a gene under a transcription unit), their strands agree, every letter of inner is '
         "inside outer, and, both read in codons on named strands, inner is in outer's frame. Two coding "
         'sequences never nest however much one covers the other; a motif or a protein region within a gene '
         'is nested in it; two proteins are not. The support S of one slot (the weighted bits of its calls '
         'and of the claims in it) is worth support_value(S) = S / (S + 1): one half at one test of full '
         'strength, nearing 1, each further support of the same call adding less, so piling one kind of '
         'evidence on one call does not grow without bound. That is for similar support of one call at one '
         "level; support across levels is not put into one S: a slot's score is the value of its own support "
         'plus the value at every slot within it, so a coding sequence whose mature peptides are called '
         'scores higher than the same coding sequence alone, and each part keeps its own score. The credit '
         "pays a part's support once, at the part: a slot's entry is the value of its OWN support, and what "
         "that adds to the whole's score is not paid again, though a test that supports a part moves the "
         "whole's score and so its differential.\n"
         'Claims of features: an interior statement (a local alignment finds a part of a feature with its '
         'strand and frame, and claims an end only where it reaches the first or last position of what it '
         'aligned to) sits in a slot (sits_in) when the slot is of its type, their strands agree, and for at '
         'least one version of the slot (each position ever called for it) it lies wholly inside that '
         "version, every end it claims is at that version's end, and, read in codons, it is in the slot's "
         'frame. Every version is tried, so a claim that fit an earlier call still sits after a better '
         "supported call moves the slot; a claim that reaches past a slot's end does not sit in it; a claim "
         'can sit in several slots and adds its bit to each. Claims are never joined with each other and no '
         'positions are made up from them. A claim in no slot waits and is listed, the same statement held '
         'twice as one row. A waiting claim earns when it is found, because otherwise there is no reason to '
         'find it: the rise of S / (S + 1) over the earlier claims of the same reading on its letters (so a '
         'second claim saying the same of the same letters earns less), and what it earned is taken off the '
         'entry of the first slot that counts it, so a call and a claim that sits in it earn the same '
         'together in either order. An entry is never below 0. Within one test the outer types are entered '
         'first and claims are counted strongest first; in the taxa table likewise the coarser candidates of '
         'a test are admitted first and claims counted strongest first: orders of the arithmetic, no choice '
         'of an Episode.\n'
         '\n'
         'Which direction: support flows down to finer candidates where the candidates are one answer at '
         'different depths (which organism, at family, genus or species), so the finest agreed call leads; '
         'support flows up where a whole is supported by finding its parts (a coding sequence by its '
         "peptides). Where candidates do not nest and any two differ (names of functions), a candidate's "
         "score is the plain sum of its own values. The saturating S / (S + 1) is the feature sheet's choice "
         'for repeated support of one located call; the taxa sheet sums its weighted bits plainly.',
 'shows': 'from function_library.grading import prodigal_calls, blast_claims  # a converter enters its '
          "family's weight\n"
          'from function_library.grading.feature_candidates import target_table as feature_target_table\n'
          'from function_library.grading.taxon_candidates import SHEET_WEIGHT, target_table as '
          'taxon_target_table\n'
          '\n'
          '# Taxa: support at a taxon counts for every listed candidate inside it; a claim never opens a '
          'candidate.\n'
          'def taxa(test, claim, *rows):\n'
          "    return {'test': test, 'target': 's1', 'covers': [10239], 'claim': claim, 'unplaced': [],\n"
          "            'rows': [{'taxon_id': lineage[-1], 'name': '', 'rank_code': '', 'lineage_taxon_ids': "
          "lineage, 'bit': bit}\n"
          '                     for lineage, bit in rows]}\n'
          'family, species = [10239, 100], [10239, 100, 200, 300]\n'
          "w = SHEET_WEIGHT['kraken2:viral']\n"
          "table = taxon_target_table([taxa('kraken2:viral@s1', False, (family, 0.6)),\n"
          "                            taxa('search_hits:blastp:refseq@q1', True, (species, 0.8))])\n"
          '# The claim at a species inside the listed family waits, finer than its candidate, and earns half '
          'its weighted bit.\n'
          "(waiting,) = table['waiting']\n"
          "assert waiting['reason'] == 'finer_than_its_candidate' and "
          "table['waiting_credits']['search_hits:blastp:refseq@q1'] == 0.4\n"
          "table = taxon_target_table([taxa('kraken2:viral@s1', False, (family, 0.6)),\n"
          "                            taxa('search_hits:blastp:refseq@q1', True, (species, 0.8)),\n"
          "                            taxa('kraken2:viral@s2', False, (species, 0.1))])\n"
          "# Once the species is listed, the family's bits and the claim's are in its score; the claim's "
          'half is not paid again.\n'
          "assert abs(table['scores'][300] - (w * 0.6 + 0.8 + w * 0.1)) < 1e-12\n"
          "assert abs(table['entries'][300]['credit'] - (0.8 - 0.4 + w * 0.1)) < 1e-12\n"
          '\n'
          '# Feature calls: support of one call is worth S / (S + 1), and a whole has the value of its parts '
          'too.\n'
          'def features(test, *rows):\n'
          "    return {'test': test, 'target': 's1', 'covers': ['CDS'], 'alternative': None,\n"
          "            'rows': [{'kind': kind, 'strand': '+', 'segments': [{'start': start, 'end': end}],\n"
          "                      'claims_start': ends, 'claims_end': ends, 'bit': 1.0} for kind, start, end, "
          'ends in rows]}\n'
          "call = features('sequence_signal:prodigal:11:single@a', ('CDS', 0, 300, True))\n"
          "claim = features('protein_similarity:blastp:refseq@b', ('CDS', 30, 150, False))\n"
          "peptide = features('protein_similarity:blastp:peptides@c', ('mature_peptide', 0, 90, True))\n"
          '# The call opens its slot (1/2); the claim inside it is more support: 2/3 - 1/2.\n'
          "assert abs(feature_target_table([call, claim], {})['credit'] - 2 / 3) < 1e-12\n"
          "# The other way round the claim waits and earns 1/2 first, which is taken off the call's entry: "
          'the same in all.\n'
          "assert abs(feature_target_table([claim, call], {})['credit'] - 2 / 3) < 1e-12\n"
          'whole = feature_target_table([call, claim, peptide], {})\n'
          "(cds,) = [number for number, slot in whole['slots'].items() if slot['kind'] == 'CDS']\n"
          "(part,) = [number for number, slot in whole['slots'].items() if slot['kind'] == "
          "'mature_peptide']\n"
          "# The coding sequence's score holds the value of the peptide called inside it; the peptide keeps "
          'its own.\n'
          "assert abs(whole['score'][cds] - (2 / 3 + 1 / 2)) < 1e-12 and abs(whole['score'][part] - 1 / 2) < "
          '1e-12\n',
 'runs': 'python',
 'seen_in': (('grading/taxon_candidates.py',
              'target_table: bits along a lineage, a late candidate starting from its deepest listed '
              'ancestor, claims placed (_placed), added, waiting with their reasons (_waiting_row, '
              'WAITING_REASONS) and paid half once; nested'),
             ('grading/feature_candidates.py',
              "target_table: a slot's own S / (S + 1) plus that at every slot within it, waiting claims paid "
              'the rise over earlier claims of their reading and taken off a later entry; within, nested, '
              'support_value, sits_in'),
             ('grading/feature_types.py',
              'ABOVE, the hierarchy of types that nesting of features is read from'),
             ('grading/search_taxon_claims.py',
              'the claim sheet of a search: a taxon id and a bit per claim'),
             ('grading/blast_claims.py',
              'the claims a search makes about features, interior statements with the ends they claim'),
             ('episodes/gene_annotation/messages/internal_summary.py',
              "the root computes the taxa table over the organism Episode's classifications and the claims "
              'kept by the searches of the other Episodes'),
             ('episodes/gene_annotation/organism_identification/messages/final_to_parent.py',
              'the waiting claims reported with their reasons')),
 'leads_to': (('episodes/lessons/gene_annotation/organism_identification/nested_candidates_add_up_on_one_lineage.py',
               'The Episode that scores organisms this way: which candidates on a tree are rivals, the '
               'separation its credit pays, and what its answer names.'),
              ('episodes/lessons/gene_annotation/organism_identification/claims_passed_in_add_support_but_never_make_a_candidate.py',
               "How taxon claims from other Episodes' searches are passed into the organism Episode as "
               'evidence with no new commission, and how its model is shown the claims that wait.'),
              ('episodes/lessons/gene_annotation/feature_calling/partial_evidence_waits_for_a_candidate.py',
               'The Episode in which partial evidence of a feature waits for a call, and how its model and '
               'its parent are shown the waiting claims.'),
              ('grading/lessons/ncbi_taxonomy/prepared_taxonomy/the_taxa_of_every_sheet_placed_on_one_prepared_taxonomy.py',
               'Why a claim need carry only a taxon id: every sheet writes its taxa as rows of one prepared '
               'taxonomy, and a name that cannot be placed is said to be unknown or ambiguous, never '
               'guessed.'),
              ('grading/lessons/feature_candidates/same_slot/one_candidate_nested_or_rivals_from_located_statements.py',
               'The yes-or-no rules this lesson takes as given: when two located statements are one slot, a '
               'whole and its part, or rivals.'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               "The credit these tables pay in full: each candidate's entry once, each later test the "
               'difference of its moves of the two leaders, and why one pair and not every pair.'),
              ('episodes/lessons/gene_annotation/evidence_one_child_finds_counted_on_another_childs_part.py',
               "How the taxon claims kept by other Episodes' searches reach this table at the root: each "
               "search keeps them by code, they go up among the graded records, and the root's own code "
               "scores them on the organism's sheet with no new commission."))}
