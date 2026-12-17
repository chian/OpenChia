LESSON = {'topic': 'The same client of public sources made for five kinds of evidence: what is shared, what each copy '
          'adds or leaves out, and when a designer makes the same adjustment',
 'use_when': 'choosing which copy of the public-source client an Episode binds, or building such a client '
             'for a new kind of evidence: deciding which sources belong in it, which readers go with it, and '
             'which parts must stay identical',
 'files': ('task.py',),
 'says': 'The five files are one client. SourceSnapshot, the coded error, the one transport (_http and the '
         'bounded read), the installed-client call, UniProt, NCBI Entrez, Europe PMC, the PMC catalog, '
         'BLAST, HMMER, and the readers parse_genbank and article_details are the same code in each; the '
         'only lines of that shared part that differ are the names of the modules the copy imports (the '
         'records module with the publication identifier patterns, the configuration module with the '
         'contact, which the sequence-homology and structural copies share, and the literature assets), and '
         'the package path in the text of the bounded observer. What each copy adds or leaves out is what '
         'its kind of evidence needs to ask: (1) evolutionary history is the whole set and the only copy '
         'with parse_uniprot and uniprot_pagination; (2) sequence homology has the whole set but no UniProt '
         'readers, and is the copy that the search jobs, the mapping reader and the native BLAST and HMMER '
         'publications import their error from; (3) gene context has the whole set and a caller identity '
         '(string_caller_identity, checked at construction) with three lookups of sources that are asked '
         'through closed records (STRING, UCSC, Ensembl), see the lesson on them; (4) structural homology '
         'has the whole set and the lookups of three structure sources (RCSB, AlphaFold, EMDB), each fetched '
         'under a limit the caller gives; (5) experimental activity has only what text and sequences need: '
         'UniProt, Entrez, Europe PMC and the PMC catalog, with parse_genbank and article_details, and no '
         'BLAST, no HMMER, no parse_hmmer and no article_sections; it is also written out in a plainer '
         'layout, and takes its AcquisitionError from the older module in gene_annotation_episode/ instead '
         'of defining it, the other four each defining their own. Each copy is its own set of classes: '
         'SourceSnapshot and AcquisitionError of one copy are not those of another, so a design binds the '
         'copy of its kind and takes everything from it. A designer who builds another kind of evidence '
         'makes the same adjustment the copies show: the shared part stays as it is, the three module names '
         'point to the new kind, and a method is added only for a source that kind alone asks, written as '
         'one request that returns a snapshot (a closed-record source gets a spec and a validator in its own '
         'module and a method here that sends them). Where a kind never asks a source its copy has no method '
         'for it, and an absent method is a source the Episode cannot ask. A copy is not a fork of '
         'behaviour: wherever two copies hold the same method they hold the same code, so what the other '
         'lessons of this file teach holds for every copy that has the method.',
 'seen_in': (('acquisition/evolutionary_history_evidence_acquisition.py',
              'the whole set with parse_uniprot and uniprot_pagination'),
             ('acquisition/sequence_homology_evidence_acquisition.py',
              'the whole set without the UniProt readers; imported by the search jobs, the mapping reader '
              'and the native publications'),
             ('acquisition/gene_context_evidence_acquisition.py',
              'the whole set with string_caller_identity and string_request, ucsc_request, ensembl_request'),
             ('acquisition/structural_homology_evidence_acquisition.py',
              'the whole set with rcsb_entry, rcsb_structure_file, alphafold_prediction, '
              'alphafold_structure_file, emdb_entry'),
             ('acquisition/experimental_activity_evidence_acquisition.py',
              'text and sequence sources only: no BLAST, HMMER, parse_hmmer or article_sections; its error '
              'class comes from the older module'),
             ('literature/literature_subject_resolution.py',
              'imports PublicClients from the experimental-activity copy'),
             ('jobs/provider_jobs.py',
              'imports its client, snapshot and error from the sequence-homology copy')),
 'leads_to': (('acquisition/lessons/evolutionary_history_evidence_acquisition/PublicClients/each_method_is_one_lookup_that_decides_nothing_and_a_request_too_early_is_refused_with_how_long_to_wait.py',
               'the rule every method of every copy keeps: one lookup that decides nothing'),
              ('acquisition/lessons/evolutionary_history_evidence_acquisition/SourceSnapshot/a_lookup_hands_back_what_was_asked_and_the_bytes_as_they_came_read_under_the_callers_limit_with_their_completeness_recorded.py',
               'how the lookups the gene-context and structural copies add keep the validated arguments as '
               'their request'),
              ('acquisition/lessons/emdb_acquisition/emdb_entry_url/a_request_is_a_closed_checked_record_and_everything_sent_is_built_from_it_alone.py',
               'the closed request records of the sources those two copies add, and how each reply is tied '
               'back to its request'))}
