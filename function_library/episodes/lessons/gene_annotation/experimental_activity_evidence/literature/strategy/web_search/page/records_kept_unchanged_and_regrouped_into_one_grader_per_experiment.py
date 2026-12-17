LESSON = {'topic': "Children's records are kept unchanged and regrouped by code into one grader per experiment at "
          'every update, merging by default and splitting only on a stated conflict',
 'use_when': 'the facts about one item may be spread over several parts read by different children (the '
             'method in one place, the result in another), so code must decide which records describe the '
             'same item before grading, without losing anything if a later record changes that decision',
 'files': ('task.py', 'messages/internal_summary.py'),
 'says': 'One experiment in one document is one grader, and several children may contribute to it, because '
         'the facts of one experiment may lie across many chunks and tables. Records are never changed once '
         'written. For each experiment reference (its kind, source and window) one record stands: a later '
         'extraction of the same window supersedes and is not merged, the record stating the most fields '
         'standing, ties to the latest. At every update code groups all standing records from the sheet the '
         'page was given: records of the same document and the same method merge by default, with no name '
         'needed, since many papers have one experiment of a kind and never name it; they split only when '
         'both state an identity feature (the target, the partner, an identity-bearing condition, a figure '
         'or table label) and the values differ. A differing measured value does not split: it is held as a '
         'conflicting field of one grader, and the sheet judges it. The rule is best effort: two experiments '
         'of one kind with no stated difference merge, which undercounts evidence and never overcounts it. '
         'Because every update regroups from the given sheet, a grader whose members grow is re-derived, '
         "never counted twice, and a later split or merge loses nothing; the latest update is the page's "
         'whole result.',
 'leads_to': (('literature/lessons/literature_identity/group_leaf_records/records_of_one_experiment_are_grouped_by_what_both_state_and_merged_without_picking.py',
               'the grouping in full: the table of identity features and how each is compared, the order '
               "records join groups, and how a grader's records are joined field by field into the one "
               'record that is graded'),
              ('literature/lessons/literature_identity_extraction/validate_identity_answer/which_experiment_a_passage_describes_is_asked_as_written_and_quoted_and_code_assigns_identity.py',
               'where the identity features compared here come from: the block each reading child fills '
               'beside the form of its kind, quoted, checked and normalized by code'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/graded_by_code_on_the_go_after_records_return.py',
               'when the regrouping runs: on the go after records return, by code with no model asked, in '
               'the same step as the grading'))}
