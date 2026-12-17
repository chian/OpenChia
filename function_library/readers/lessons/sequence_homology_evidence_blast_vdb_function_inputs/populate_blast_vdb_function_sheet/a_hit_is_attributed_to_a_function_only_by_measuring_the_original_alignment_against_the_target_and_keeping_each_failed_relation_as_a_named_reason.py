LESSON = {'topic': 'A hit is attributed to a function only by measuring the original alignment against the target it '
          'hit, and each relation that fails is kept as a named reason',
 'use_when': 'attaching the functions that a database records for a sequence or for a region of it to the '
             'alignments of a search, where it must be shown that this alignment really lies on that region '
             'and agrees with its sequence, where a measurement that cannot be attributed must be marked as '
             'such and not trimmed or borrowed to fit, and where later code will weigh the candidate '
             'functions from what was measured',
 'files': ('task.py',),
 'says': 'populate_blast_vdb_function_sheet(vdb_sheet, supplied_assignments=, dependency_records=, '
         'census_records=) takes the closed sheet of one search (what populate_blast_vdb_sheet keeps) and '
         'the function assignments, dependency relations and censuses that someone supplied, and returns a '
         "function sheet (schema 'blast_vdb_function_sheet') of: the assignment records, one entity for each "
         'target (a whole member sequence, or one feature of a member), one observation for each target, '
         'alignment and assignment, and one link result for each assignment, dependency and census saying '
         'whether that record can be used. It weighs nothing. The module states that no function weights, '
         'acquisition, resource decisions or annotation credit live in it, and that proving where the source '
         'files came from stays with the acquiring caller. A later calculator weighs the candidate functions '
         "from this sheet and reads only the observations whose qualification is 'available'. The base "
         'calculator is run once, here, and nowhere else in this module.\n'
         '\n'
         'The path through the code. (1) Every input is copied, must be plain finite JSON with exactly its '
         'fields, and dependency and census keys must be unique; the base sheet is checked with the base '
         'check, and its components are calculated once. (2) The assignments written literally in the '
         'metadata (see the lesson on extracting them) are joined with the supplied ones; records with the '
         'same content are one record with the sources of both; records with the same key and different '
         'content stay apart, their link says they conflict, and no observation is made for them at one '
         'address, so that no order can pick a winner among them (when the records of one key name different '
         'addresses, each address keeps one observation, made incompatible by that conflict). (3) An entity '
         'is made for every member binding (whole sequence) and every feature binding (feature). Its context '
         'is read from the saved sheet: which hits it was bound to; whether its origin is available, '
         'ambiguous or unavailable; the one nucleotide sequence of the member (it must agree with every '
         'metadata row that gives one, with the reference identity and reported lengths, and, where the '
         "sheet offers sequence identity bindings for a hit, with the digest of that hit's sequence group), "
         'whose sha256 and length become the target identity; for a feature, that it has an exact location '
         '(segments in strand order, inside the sequence, not overlapping, with a member interval that is '
         'their span), that every metadata row for it agrees on segments, strand, genetic code and codon '
         "start, and that the digest of the feature's own oriented sequence, cut out of the member, equals "
         'the digest any record states; in a translated search, a codon map that is available and a stated '
         'translation. (4) For each alignment of a hit bound to the entity, and for each assignment on the '
         'entity, an observation holds seven measures of the ORIGINAL alignment columns: native bit score, '
         'native e-value, paired query units (amino acids in a translated search, nucleotides otherwise), '
         'paired reference nucleotides, aligned reference nucleotides, attributable reference nucleotides '
         'and corresponding feature residues. Positions are counted as a set, so two columns never count a '
         "position twice. The issues found are named: the base is unavailable or conflicting; the hit's "
         'origin is not this member; the query axis or its effective interval is not bound, or a column lies '
         'outside it; the score is missing; there is no geometry; a reference interval leaves the sequence; '
         'in a nucleotide search the symbol the report gives for a column differs from the sequence at that '
         'interval (read as the reverse complement when the direction is -1); a column is not inside the '
         "feature's segments; in a translated search a whole-sequence assignment does not name a coding "
         'feature spanning the whole member, or a reference column is not exactly one codon of the feature '
         "in the feature's strand with the symbol it translates to and a residue of the feature.\n"
         '\n'
         'Attributable reference nucleotides equals the aligned reference nucleotides only when there is no '
         "issue at all; with any issue it is left missing. The module's own words for this: it inspects "
         'stored original columns and never clips an alignment to the feature or lends a native score to a '
         'part of it. A hit that overlaps a feature only partly is not trimmed to the part that overlaps: '
         'its attributable measure is missing and the reason is named. (5) Each alignment of a target also '
         'gets one observation with no function (assignment key and function empty), kept only when it has '
         "no issue, and the alignment is then listed in the entity's eligible alignments: a target that was "
         'hit counts whether or not any function is known for it. For a whole-sequence target of a '
         'translated search that observation is taken from the assignments that have no issue, choosing '
         'among those that qualify the one whose feature pointer is first in text order. (6) The '
         'qualification of an observation and the status of each link result (one for each assignment, '
         "dependency and census) follow one rule: 'incompatible' when one of its issues is a contradiction "
         "(a reason ending in 'conflict' or 'mismatch', or an alignment not contained in its feature, or a "
         "census proof that contradicts the entity), 'unavailable' when something is missing, otherwise "
         "'available', with the first reason as its reason code; a filter or snapshot that is simply not "
         'stated on one side counts as missing and not as a contradiction. An assignment whose scope is '
         "'sample' is kept as a record, its link result holds the issue "
         "'sample_assignment_not_query_function' (its status is 'unavailable' when it has no other issue, "
         "'incompatible' when it has a contradiction), and no observation is made for it: a function of a "
         'sample is not a function of the query. (7) The result is run through '
         'validate_blast_vdb_function_sheet before it is returned.\n'
         '\n'
         'What it raises and passes over: input that is not closed or not finite raises '
         "ValueError('blast_vdb_function_<code>'); anything that is merely not shown to hold does not raise, "
         'it is an observation or link result with a status and a reason, and every issue is also collected '
         "into the sheet's list of issues, beside the base sheet's own.\n"
         '\n'
         'Fixed values: the list of reasons is a closed vocabulary of this record; which reasons count as '
         "contradictions and which as absences is the module's fixed classification, made inside checking "
         'code that decides what a measurement can be attributed to, not what an Episode should do; the two '
         'programs, the codon starts 1 to 3 and the frames of a translated search are the form of the data; '
         'the text-order pick among equally qualified translated witnesses is a fixed tie-break of the same '
         'kind. None of them takes a decision from an Episode that knows the situation. The three copies of '
         'this module (evolutionary history, gene context, sequence homology) are the same code line for '
         'line; they differ only in the one line that imports the base calculator of their kind of evidence, '
         'and those three base calculators differ from each other only in the two lines that import their '
         "kind's pairwise grader and sequence-database module.",
 'seen_in': (('readers/evolutionary_history_evidence_blast_vdb_function_inputs.py',
              'the copy for evolutionary history evidence: same code, its base calculator is '
              'evolutionary_history_evidence_blast_vdb_calculators'),
             ('readers/gene_context_evidence_blast_vdb_function_inputs.py',
              'the copy for gene context evidence: same code, its base calculator is '
              'gene_context_evidence_blast_vdb_calculators (which imports the shared similarity-search '
              'pairwise grader)'),
             ('readers/sequence_homology_evidence_blast_vdb_function_inputs.py',
              'the copy for sequence homology evidence: same code, its base calculator is '
              'sequence_homology_evidence_blast_vdb_calculators; _hsp_facts holds the seven measures, '
              "_feature_state the target's identity, _link the status of a record"),
             ('readers/blast_vdb_inputs.py',
              'the base sheet this one is added to: its shape checks (identities, intervals, digests, '
              'pointers, symbols) are reused here'),
             ('readers/sequence_homology_evidence_native_blast_vdb_function_metadata.py',
              'the caller: gathers the supplied assignments, dependencies and censuses of each search, calls '
              'populate and then validate, and, when either raises, leaves that search without a function '
              'sheet, with an issue at each unit that passed for it'),
             ('calculations/sequence_homology_evidence_blast_vdb_function_calculators.py',
              'the reader of the sheet: validates it first and uses only observations that are available')),
 'leads_to': (('readers/lessons/sequence_homology_evidence_native_blast_vdb_function_metadata/populate_native_blast_vdb_function_sheets/a_function_reaches_a_searchs_function_sheet_from_the_databases_own_feature_records_or_from_a_supply_whose_scope_is_declared_and_supply_never_decides_whether_the_evidence_exists.py',
               'Where the assignments, dependencies and censuses handed to this function come from: literal '
               "feature-scoped records from the database's own rows, and supplied payloads whose every scope "
               'is declared and that pass closed gates.'),
              ('readers/lessons/sequence_homology_evidence_blast_vdb_function_inputs/validate_blast_vdb_function_sheet/a_saved_function_sheet_is_proved_by_recomputing_each_dependent_fact_from_the_rows_it_saved.py',
               'How the saved function sheet is proved later from its own rows by the same measuring '
               'functions, without parsing the report or running the base calculator again.'),
              ('readers/lessons/blast_vdb_inputs/bind_blast_vdb_metadata/read_records_reach_the_sheet_only_through_stated_links_and_a_closed_check.py',
               'How the closed base sheet this one is built on was made: read records joined only through '
               'stated links, and the whole sheet refused when a reference between its parts does not '
               'resolve.'),
              ('calculations/lessons/sequence_homology_evidence_blast_vdb_function_calculators/calculate_blast_vdb_function_components/the_functions_a_hit_list_carries_are_weighed_by_their_best_score_in_each_group_under_a_model_handed_in_beside_the_saved_sheet.py',
               'How the calculator that reads this sheet weighs the candidate functions from the available '
               "observations, by each function's best score in each group of hits under a model handed in "
               'beside the sheet.'))}
