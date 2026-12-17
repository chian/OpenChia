LESSON = {'topic': "A hit is tied to an archive member, a sample, a feature's residues, a sequence counted once, or "
          'an organism only through a link that was stated and is checked against the report, and a tie that '
          'would need a guess is reported as unavailable or ambiguous and counted apart',
 'use_when': 'the rows of a search name things in other collections (reads, references, genomes, the samples '
             'they came from, annotated regions, organisms) and later counts are made by those things, where '
             'one hit can carry several descriptions, one sequence can be stored under several names, a '
             'record can list several samples, and a plausible join would put a wrong fact on the sheet as '
             'firmly as a right one',
 'files': ('task.py',),
 'says': 'The point: every tie from a hit to something else is a stated fact that the calculation checks '
         'against the report and the bound records, never an inference from names, similarity or position. A '
         'tie that fails is dropped with an issue naming why; a tie that would need choosing between '
         "candidates is 'ambiguous' or 'unavailable'; and those subjects are counted apart from the tied "
         'ones, so a count of tied things is never padded by a guess. The stages below are those of the '
         'archive calculation; each section is a fact sheet and judges nothing.\n'
         '\n'
         'The records the ties lean on. Each bound metadata row is read again from its kept text before use '
         '(the lesson on what is kept), and its entity must be what it names. A dataset record is used only '
         "when its search context names this search ('dataset_selection_unverified' otherwise), and the "
         "options it states (the subjects' genetic code, the read mode, whether filtered reads were "
         'included) are compared with the parameters the program itself recorded: a difference is '
         "'dataset_options_conflict' and the dataset's options are not trusted where they matter (a "
         "population's filters, a feature's genetic code).\n"
         '\n'
         'Hit to archive member. A supplied member binding is kept only if it is for this search, names a '
         'hit that exists and a dataset of the sheet; the description it points at, read again from the '
         "report, has the id, accession, title and taxon the binding copied; and the member's identifier is "
         "the description's id or accession, or that value with the archive's leading 'gnl|SRA|' removed (a "
         'read or reference identity it carries must name the same identifier). Otherwise it is dropped with '
         "'member_identifier_unlinked'. A reference bound on a search of reads, or a read on a search of "
         "references, is 'member_kind_conflict'; a member of kind 'unknown' is kept, with an issue. A hit's "
         "origin is the member bound to it as 'reported_origin': one distinct stated member makes it "
         "'available' whatever else the catalogue holds for that hit; several stated, or none stated with "
         "several bound, make it 'ambiguous'; else 'unavailable'. Only an available origin is an origin "
         'member; the catalogue of every bound member is kept beside the origins, and subjects with '
         'available, unavailable and ambiguous origins are counted apart. Membership is complete only when '
         'every subject has an available origin and the report is whole.\n'
         '\n'
         'Subjects that hold one sequence. A subject joins a sequence group only through the sequence '
         'identity bindings supplied for its hit: all offered must be for this search and report and name '
         "one (digest, length, molecule), the group named 'sha256:' and the digest, the length equal to the "
         "one the program reported; the members' own sequences, where their metadata has them, must agree. "
         "Otherwise it is ungrouped ('sequence_identity_conflict' when bindings were offered, "
         "'sequence_identity_unavailable' when none). A group lists only the members shown to hold the "
         'sequence. The counts: demonstrated groups, grouped and ungrouped subjects, and '
         "'duplicate_subject_representations' (grouped subjects minus groups). The number of groups is a "
         'number of demonstrated groups, not an estimate of distinct sequences. The groups are the unit '
         'later: organisms are compared over groups, so a sequence reported twice is one witness, and a '
         'population of unique sequences counts groups. The sequence-database calculation uses the same kind '
         "of binding: its grader counts each reference sequence once by a bound digest, and a hit's length "
         'is taken from the bindings only when all agree (the lesson on fractions).\n'
         '\n'
         'Member to sample, and to an assembly. A member joins a sample only when exactly one sample key is '
         "bound to it, exactly one of its dataset's sample links carries that key, the dataset's bound "
         "metadata holds that sample with the link's identifiers, one key is never given two identifiers, "
         "and the dataset has only one sample link. The code's comment gives the last condition: no "
         'member-specific demultiplexing adapter exists in this contract, so a dataset of several samples '
         'says nothing about which member came from which, and gives no sample groups. Anything else is '
         "'sample_link_unavailable' or 'sample_link_conflict', and the origin members left without a sample "
         "are counted. An assembly's quality record is kept for each bound assembly row linked to a "
         "catalogue member with its link's source named: completeness and contamination as fractions (a "
         "percent over 100, empty and 'incompatible' outside its meaning), contig count, N50 and total "
         'length with their units, the method as written. Members with no record are listed; no member is '
         'judged by its quality.\n'
         '\n'
         "Translated alignment to a feature's residues. For a protein query against nucleotide members and a "
         'coding feature, residues are tied only after the feature is checked and its translation rebuilt: '
         "one exact segment of kind CDS, no partial end, none of the qualifiers 'transl_except', "
         "'ribosomal_slippage' or 'exception'; its genetic code and codon start stated, the code equal to "
         "the one the search ran with (the dataset's, agreeing with the program's recorded parameter); the "
         "member's nucleotide sequence bound and agreeing with its reference identity; strand 1 or -1; the "
         "segment inside the sequence; and the bases hashing to the feature's digest when one is given. The "
         'codons are built from the bases (reverse-complemented on the minus strand, from the codon start), '
         "translated with the stated code, and must equal the annotation's translation: a final stop may be "
         "missing from the annotation, an internal stop or any other difference is 'feature_symbol_conflict' "
         "and the map is 'incompatible'; a first residue that differs only because the annotation gives "
         'methionine for an alternative start codon of the code is accepted and kept with an issue marked '
         "'alternative_start'. The map keeps every codon with its member positions, its triplet and both "
         'symbols, and the leading and trailing bases that belong to no codon. Then each column ties to a '
         "residue only if its reference interval is exactly one codon's three positions, its direction is "
         "the feature's strand, and its reference symbol is the rebuilt one; one failed column empties that "
         "alignment's residue counts (empty, not zero). A feature whose hit has a sequence identity conflict "
         'gets no map. A nucleotide search measures only the overlap in bases.\n'
         "A feature carries a function only when the feature's own bound metadata states it; a function only "
         'the binding states is left out, and none is taken from a hit. The bindings of one feature seen '
         'through several hits must agree in everything but the observing hit, the binding index, the '
         "provenance and the function (the code's comment: a hit ordinal is an observation; the location and "
         "translation are the feature's own).\n"
         '\n'
         "Organism. A subject's taxon ids come from its descriptions (a JSON description's taxid; for a "
         "table, a row's single 'staxid' when it is a plain positive integer; a plural 'staxids' column is "
         "deliberately not paired to a description) and from its members' metadata whose taxon scope is the "
         "organism of the entity or the reported subject. A taxon whose scope is the sample's context is "
         "never a subject's taxon and is listed under its sample. One id is 'available', several "
         "'ambiguous', none 'unavailable'. At each rank, groups are compared on the lineages of their "
         "subjects' linked metadata only; two taxa at one rank of one lineage is "
         "'taxonomy_lineage_conflict'. A target lineage is used only when it is stated for this very query "
         'operand, the query is a sequence of known length and digest, and the lineage is consistent; '
         "otherwise 'target_context_unbound'. Whether the target was chosen independently of the search is "
         'passed on as supplied and judged by no code here.\n'
         '\n'
         'The circumstance: later stages (samples, organisms, features, populations) count by the things the '
         'rows name, not by hits. A plausible join there would be counted as firmly as a stated one; here a '
         'join is a stated fact checked against the report, and what could not be joined stays visible '
         'beside what was. Where only the hits themselves are wanted, none of these stages is needed.\n'
         '\n'
         "Fixed numbers: none that decides anything for an Episode. 'gnl|SRA|' is the archive's own spelling "
         'of an identifier; a percent over 100 is a fraction; three bases make a codon and the codon start '
         "counts from one; the kinds of member, the two relationships and the taxon scopes are the sheet's "
         'vocabulary.',
 'seen_in': (('calculations/sequence_homology_evidence_blast_vdb_calculators.py',
              '_metadata and _datasets take only records that hold; _members ties hits to members and '
              'origins; _sequence_groups, _samples, _quality, _codons, _features and _taxonomy make each '
              'tie, each failing one with its issue'),
             ('calculations/gene_context_evidence_blast_vdb_calculators.py', 'the same stages, unchanged'),
             ('calculations/evolutionary_history_evidence_blast_vdb_calculators.py',
              'the same stages, unchanged'),
             ('calculations/sequence_homology_evidence_blast_sequence_database.py',
              '_links keeps a description or sequence binding only if it names this search; '
              '_qualify_references takes a length from sequence bindings only when every offered one passes '
              'and they agree'),
             ('calculations/gene_context_evidence_blast_sequence_database.py',
              'the same, for gene context evidence'),
             ('calculations/evolutionary_history_evidence_blast_sequence_database.py',
              'the same, for evolutionary history evidence'),
             ('readers/blast_vdb_inputs.py',
              'bind_blast_vdb_metadata makes the joins through stated links; _member, _sequence_binding and '
              "_feature_binding fix the binding forms; parse_ncbi_sra_runinfo keeps a run table's taxon as "
              'sample context'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              "reuses _members and _samples to check the base it is given, needs a hit's origin available, "
              "and for a translated search needs the feature's translation map available"),
             ('readers/sequence_homology_evidence_native_blast_database_result_views.py',
              'keeps native subjects, catalogue members, origin members, demonstrated sequences and linked '
              'samples distinct, as these sections do'),
             ('grading/sequence_homology_evidence_blast_database_grader.py',
              'on the sequence-database side, joins metadata by accession or by checked bindings and counts '
              'each reference sequence once by a bound digest')),
 'leads_to': (('readers/lessons/blast_vdb_inputs/bind_blast_vdb_metadata/read_records_reach_the_sheet_only_through_stated_links_and_a_closed_check.py',
               'how parsed records are joined to datasets, samples, members and features through stated '
               'links before these stages check the joins again'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_calculators/calculate_blast_vdb_components/every_fraction_of_a_search_says_what_it_is_over_and_a_count_from_alignments_not_all_read_is_kept_as_a_floor_with_no_fraction.py',
               'the fractions and counts these tied members, groups, samples and features enter'),
              ('calculations/lessons/sequence_homology_evidence_blast_sequence_database/calculate_blast_sequence_database_components/a_saved_database_search_is_worked_out_again_from_its_sheet_alone_in_stages_and_a_stage_that_cannot_go_on_leaves_a_coded_issue_and_a_status_never_a_guess.py',
               'the whole path of the calculation these stages belong to, and its status words'),
              ('grading/lessons/sequence_homology_evidence_blast_database_grader/build_database_sheet/one_database_search_graded_into_a_sheet_each_reference_once_and_what_the_list_cannot_show.py',
               'the sequence-database side: metadata tied to hits by accession or by checked bindings, and '
               'each reference sequence counted once'))}
