LESSON = {'topic': 'A step that fails says so with a code, and a result that cannot be told from a failure is '
          'reported as a failure, never as an empty finding',
 'use_when': "a tool's output could look like a real empty result when the tool in fact did not do its job "
             '(a search that finds nothing, a set that came back short), and the record must not mistake one '
             'for the other',
 'files': ('task.py', 'messages/internal_summary.py', 'messages/final_to_parent.py'),
 'says': 'Every sequence of the set must find itself in the all-against-all search; a run in which some '
         'sequence did not is a failure (a_sequence_did_not_find_itself) that keeps nothing, never a matrix '
         'read as a sequence with no relatives. In the same way a set whose sequences the service did not '
         'all return fails before anything is built (sequence_not_returned_by_the_service), and a job that '
         'was refused, not fetched or ended with a non-zero exit returns its code, a refused or unfetched '
         "job with the refusal's own code and detail. Every failure is marked not retryable, and the model "
         "is told that a failure of a run is the environment's and is reported as failed. A try whose "
         'contrast has no meaning on the matrix (rescale when every ratio is 1) does not come back as a '
         'failure: the check that would refuse it is not called, so the try raises and the run fails. A '
         'failed step earns nothing. The failed steps are shown to the model, which may run the step again, '
         'go on, or hold with the reason a_step_failed_and_cannot_be_retried; goes that add nothing then '
         'bring the stop rule down, so the run ends without a forced end. The last failure code goes up in '
         'the finding, so the parent knows why a commission came back incomplete.',
 'leads_to': (('grading/lessons/blast_all_vs_all_graph/build_edges/an_all_against_all_search_read_as_a_complete_graph_weighted_by_the_score_ratio.py',
               "how the search is judged complete: every sequence's hit against itself is read from the self "
               'edges, and a missing one is named before any graph is built'),
              ('grading/lessons/blast_grading_inputs/parse_blast_json/a_search_that_found_nothing_is_a_finding_kept_apart_from_a_report_that_says_nothing.py',
               'the other side of the same line: a search that ran and found nothing is a graded finding of '
               'zero, kept apart from a report that does not say'),
              ('outcome_words/lessons/outcome_words/outcome_words/the_four_outcome_words.py',
               "the words a report uses to keep 'looked and found nothing' apart from 'the step failed' and "
               "'never got there', and why each calls for a different next choice"),
              ('tools/lessons/all_vs_all_run/check_cluster/main.py',
               'how a contrast with no meaning on the held matrix (rescale when every ratio is 1) is found '
               'on the matrix itself and returned as a problem on the contrast field, before the clustering '
               'runs'),
              ('readers/lessons/blast_preparation_receipt/evaluate/from_plan_to_returned_failure_code.py',
               'how the failure code that goes up is chosen: one controlled value, the code of the last unit '
               'that failed, from the codes the judging of a preparation job exports, while the other codes '
               'stay in its record'))}
