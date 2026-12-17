LESSON = {'topic': 'The same closed contract kept once for each kind of evidence, where the copies differ only in the '
          "evidence kind's own record module and sibling contracts they import",
 'use_when': "keeping the form of one outside program's records for several kinds of evidence at once "
             "(sequence homology, gene context, evolutionary history), where each kind's tools and readers "
             'are built on the copy that belongs to that kind',
 'files': ('task.py',),
 'says': 'Three files hold this contract: forms/sequence_homology_evidence_blast_utility_contracts.py (the '
         'one the lessons of this folder are written against), '
         'forms/gene_context_evidence_blast_utility_contracts.py and '
         'forms/evolutionary_history_evidence_blast_utility_contracts.py. Read side by side, they are the '
         'same schemas, the same relationship checks and the same six public functions; what differs is '
         'their import lines: the record module from which ContractError and parse_sequences come '
         '(records/<kind>_evidence_domain.py) and the sibling contracts they are built with (the standard '
         'database contracts, the preparation contracts and the VDB utility contracts of the same kind), and '
         'the module of preparation population that the artifact-set check calls for a prepared artifact '
         'set. So the contract is the same, and what is particular to a copy is whose tools and readers sit '
         'on it.\n'
         '\n'
         'The sequence-homology copy is imported by the job context of a utility run, the reader of '
         'preparation inputs, the requested-job form (native_blast_utility_contracts.py), the record of '
         'utility materializations, the VDB context, the database inspection tool and the makeblastdb record '
         "tool, as well as by that kind's own extraction, preparation population, result views and "
         "preparation and VDB contracts. The gene-context copy is imported only by that kind's database "
         "extraction, preparation and preparation population tools, by that kind's result views, and by that "
         "kind's preparation and VDB contracts; the evolutionary-history copy likewise, for its own. Each "
         "kind's tools and readers therefore call a contract whose errors and sequence parsing come from "
         "that kind's own record module, and a change to the contract of one kind is made in its copy.\n"
         '\n'
         'A change to the contract of one kind is made in its own copy and does not reach the others, and a '
         'change meant for all of them has to be made in each.',
 'seen_in': (('forms/gene_context_evidence_blast_utility_contracts.py',
              'the same contract for gene-context evidence: imports records/gene_context_evidence_domain.py '
              'and the gene_context_evidence_* standard database, preparation and VDB contracts'),
             ('forms/evolutionary_history_evidence_blast_utility_contracts.py',
              'the same contract for evolutionary-history evidence: imports '
              'records/evolutionary_history_evidence_domain.py and the evolutionary_history_evidence_* '
              'sibling contracts'),
             ('tools/gene_context_evidence_blast_database_extraction.py', 'built on the gene-context copy'),
             ('tools/evolutionary_history_evidence_blast_database_extraction.py',
              'built on the evolutionary-history copy'),
             ('readers/gene_context_evidence_blast_utility_result_views.py',
              'reads results through the gene-context copy'),
             ('readers/evolutionary_history_evidence_blast_utility_result_views.py',
              'reads results through the evolutionary-history copy')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/a_contract_kept_as_one_copy_for_each_kind_of_evidence_is_the_same_code_bound_to_that_kinds_own_modules.py',
               'every set of contracts kept this way, what binds a copy to its kind besides its record '
               'module, which copy the code serving every kind binds, and what a copy for a new kind must '
               'rename, imports inside functions included'),)}
