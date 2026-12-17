LESSON = {'topic': 'The path of a preparation job from plan to receipt to judgement to record, and the failure code '
          'that reaches the parent',
 'use_when': 'designing how a long job is described, run on a resource, reported on and judged, so that its '
             'failure comes back to the Episode that decides next as one named code from a closed list',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': "Each step of the path hands the next one data of a fixed form and none of them looks at another's "
         'files. (1) The plan is compiled by code from a validated commission: the input with its digest, '
         'record and residue counts, and the argument lists of the steps. (2) The program staged beside the '
         'input checks the input against the plan, runs the steps in order, and writes one receipt of facts '
         '(step results, files with size and digest, the summary, the mask counts); a step after a failure '
         'is recorded as not run. (3) Once the job has ended the receipt is fetched, and the listing of the '
         "job's directory with it; when the Episode holds the handoff row of a launched job "
         "(acquire_prepared_data) the receipt alone is fetched and a database's files stay on the resource, "
         'and when the job is run locally as one unit (prepare_locally) the result files the job left are '
         'fetched too, for the caller to pack. (4) evaluate judges the receipt against the plan and the '
         "route's listing and returns the state, the codes and the facts. (5) The record of the prepared "
         'product is written from that evaluation, usable or not, with its failure codes. (6) What goes up '
         'to a parent is controlled data: the state of the work (nothing_done, database_ready and so on), '
         'the counts of the set, and, when a unit failed, one failure code, the code of the last unit that '
         "failed. For a preparation that is not usable that code is the first of the evaluation's codes (the "
         'order of FAILURE_CODES); the other codes stay in the prepared-data record. The return form takes '
         "the code as a closed choice among FAILURE_CODES and the Episode's own codes.\n"
         '\n'
         "The code list is exported by the judging module and the return form of the parent's Episode takes "
         'its choices from it, so a code evaluate adds is a code that form accepts. The step outputs and the '
         'file list stay with the job and the record that holds it and are not in what goes up.',
 'seen_in': (('forms/blast_preparation_job.py',
              'the plan and the receipt version: what is compiled before the job and what the receipt must '
              'hold'),
             ('tools/blast_preparation_driver.py',
              'the receipt is built here, last and atomically, and its exit status says whether every step '
              'returned 0'),
             ('jobs/blast_preparation_run.py',
              'acquire_prepared_data fetches only the receipt of an ended job; establish_prepared evaluates '
              'it and writes the record'),
             ('readers/blast_preparation_receipt.py',
              'evaluate and FAILURE_CODES: the judgement and the closed list of its reasons'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/final_to_parent.py',
              "last_failure_code is a choice among FAILURE_CODES and the child's own codes: the reason is "
              'one controlled value in the finding that goes up')),
 'leads_to': (('readers/lessons/blast_preparation_receipt/evaluate/judge_a_job_run_elsewhere_from_its_receipt_counts_equal_the_input_and_every_file_is_there.py',
               'The judging step this path turns on: what usable means for a database or a mask, the codes '
               'in their fixed order, and how a job that failed is kept apart from one that has not '
               'finished.'),
              ('jobs/lessons/blast_preparation_run/launch_preparation/launch_and_leave_or_wait_in_one_unit_come_back_once_record_what_it_built.py',
               'How the job is launched and left, come back to with one status request, and recorded usable '
               'or not, and why only a new usable record counts as progress.'),
              ('forms/lessons/blast_preparation_job/compile_preparation/what_is_known_before_launch_names_the_product_and_is_what_the_build_is_checked_against.py',
               'How the plan of the first step is compiled before launch: the input counted and refused as '
               'the program would refuse it, and the product named by a digest of the input and its '
               'options.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/what_it_is_told_and_what_it_hands_up.py',
               'The Episode whose report carries the one failure code: what it is told, what it hands up as '
               'fixed fields (its state, its counts and its last failure code), and what stays inside it.'))}
