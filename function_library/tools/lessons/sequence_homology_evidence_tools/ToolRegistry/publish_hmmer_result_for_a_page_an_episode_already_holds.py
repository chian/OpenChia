LESSON = {'topic': 'publish_hmmer_result: publish one retained page of profile or protein search hits, with no network',
 'use_when': 'an Episode that runs and waits for its own remote HMMER search has already retained and validated one '
             'result page, and only needs it turned into source, reference and observation records',
 'files': ('task.py',),
 'says': 'publish_hmmer_result(snapshot, scope, operation_key) is a method outside the catalog and outside execute_async: '
         'it performs no network call and no polling. It requires the search subject to lie in the scope, grades the page, '
         'saves the retained bytes as a source, and publishes each hit as a reference (family for hmmscan, protein '
         'otherwise) with a taxon term when the hit has one, and each domain as an observation (profile_match for '
         'hmmscan, comparison otherwise) holding bitscore, evalue, the query interval and the grader\'s coverage and '
         'score values. Each hit and domain keeps its original array position, so one invalid sibling never renumbers '
         'the joins of the others; a row it cannot project is listed in projection_errors, and the outcome is partial '
         'with the exact source and rows kept. No functional or lineage assignment is made '
         '(functional_or_lineage_assignment: not_performed). It is not in the catalog, so a model never selects it by name: '
         'use it where the Episode itself owns the search job.'}
