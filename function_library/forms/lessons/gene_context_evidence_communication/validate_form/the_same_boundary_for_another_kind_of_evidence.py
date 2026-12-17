LESSON = {'topic': 'One form boundary built three times, once for each kind of evidence: what stays the same, what '
          'each copy adds or lacks, and which to take',
 'use_when': 'building the form boundary for a new kind of evidence from one that exists; choosing which '
             'recorded facts a kind of Episode may be asked for; deciding whether a boundary only admits '
             'reports or also fills them',
 'files': ('messages/msg_to_child.py', 'messages/final_to_parent.py'),
 'says': 'The three modules forms/gene_context_evidence_communication.py, '
         'forms/sequence_homology_evidence_communication.py and '
         'forms/evolutionary_history_evidence_communication.py are one boundary: the same closed grammar, '
         'the same ReportBoundaryError, the same validate_form (shape, then meaning), the same '
         'reference_resolver and plain. What differs is which recorded facts each can bind, because a '
         "recorded field's schema is matched against the registry of its source and each copy imports its "
         "own kind's views of results.\n"
         '\n'
         'This copy (gene context) registers the BLAST utility, masking, selected UniProt, MinHash '
         'diagnostic and native BLAST database facts, reading the result views of its own kind. It only '
         'admits: it has no interpretation_schema, generation_schema or form_with_facts, so nothing in it '
         'splits a form into model-filled fields and recorded fields or fills them. It does not read '
         'structure identifiers, residue numbers or insertion codes. Its comments give the reason for '
         'matching a recorded schema as whole JSON and for validating a recorded document on its own with a '
         'placeholder in the enclosing form.\n'
         '\n'
         'The sequence homology copy registers the same kinds from its own views and adds the three '
         'functions that split and fill a form; its meaning check reads structure formats, although its list '
         "of string formats does not let a form's own field use them, only a recorded document may. The "
         'homology jobs file and the model exchange transport of that kind import it; the BV-BRC reader '
         'imports the gene context copy.\n'
         '\n'
         'The evolutionary history copy registers the BLAST and masking kinds from its own views and many '
         'more: protein structure, fluorescence, protein conservation and phylogeny, file capture, and the '
         'literature measurement tables and task answers; it has no MinHash diagnostic kind. It carries the '
         "three functions that split and fill a form, allows the three structure string formats in a form's "
         'own fields, and its admission has validators of its own for the conservation, phylogeny, protein '
         'structure and fluorescence rows. The literature storage of that kind imports plain from it.\n'
         '\n'
         'Take the copy of the kind of evidence nearest to yours and change which recorded kinds are '
         'registered; the grammar and the order of checks do not change. Whether a boundary fills reports as '
         'well as admitting them is a question of whether anything in your Episodes asks for recorded '
         'fields.',
 'seen_in': (('forms/sequence_homology_evidence_communication.py',
              'adds interpretation_schema, generation_schema and form_with_facts; registers the BLAST '
              'utility, masking, selected UniProt, MinHash and native BLAST database kinds; structure '
              'formats are read in the meaning check only'),
             ('forms/evolutionary_history_evidence_communication.py',
              'the widest registry (protein structure, fluorescence, conservation, phylogeny, file capture, '
              'literature tables), the three structure formats, validators of its own for several recorded '
              'kinds, no MinHash kind'),
             ('readers/bvbrc_data_views.py',
              'imports ReportBoundaryError and validate_closed_schema from this copy'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              'imports validate_form from the sequence homology copy')),
 'leads_to': (('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               "how each kind of recorded fact is registered by its source, and why a parent's field asking "
               "for it must carry exactly that source's schema"),
              ('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'the three functions the other two copies add, which split a form and fill it'),
              ('forms/lessons/sequence_homology_evidence_communication/validate_closed_schema/what_one_episode_hands_another_is_a_closed_form_the_receiver_chose_filled_by_a_model_and_by_code_and_admitted_or_refused.py',
               "the boundary all three copies share, step by step: the receiver's closed form, the "
               'judgements a model fills, the facts code adds unchanged, and the report admitted or refused '
               'with a code and the place'))}
