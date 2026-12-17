LESSON = {'topic': 'Why this correspondence index is reported per target only through its per-algorithm components '
          "and is not the Episode's credit",
 'use_when': "deciding whether a similarity or coverage index of the evidence held should be an Episode's "
             'credit or only reported; an Episode whose credit fell when a second kind of test added a '
             'result; choosing between a credit that rewards what a test adds and a measure of where the '
             'target stands',
 'files': ('credit.py', 'messages/internal_summary.py'),
 'says': 'The value read_details gives back is a measure of where the targets stand, and it can fall as '
         "evidence comes in: the algorithms of a target's profile are averaged, so a second kind of search "
         'that covers fewer positions, or a recorded search that found nothing, lowers it; and one required '
         "region with no correspondence makes the target's value zero. That suits a report of the targets. "
         'It does not suit a credit that is to reward what a test adds. In the code '
         '(scoring.compile_native_sheet, which read_details calls): one BLAST comparison of 200 bits, '
         'identity 1, pairing the whole of a 10-residue reference over the whole of a 10-residue target '
         "gives about 0.99; the same comparison with HMMER also in the target's profile and no HMMER row "
         'gives about 0.50; and a target of two required regions with that comparison on only one of them '
         'gives 0. A HMMER result lowering this value is how the tool runs, not a fault of the tool; credit '
         'is for what a test gains. So in the sequence homology evidence Episode this index is not the '
         'credit: its credit.py keeps A101SequenceCredit as the reader of the residue-similarity index of '
         'each target, and its credit is the differential credit over candidate annotations (adding a '
         'candidate annotation earns its score, a test earns the difference of the moves it gives the top '
         'two candidates it measures, a repeat earns nothing), with the accumulation controller. So the '
         'circumstance: use read_details to tell a parent or a decision how each target is covered and by '
         'which kind of search (the per-algorithm components stay apart in the reported features, so a '
         'search that found nothing shows as its own component and not as a drop in one mixed number). When '
         'the Episode must be steered toward tests that add something, its credit counts what each test '
         'adds, as the differential credit does, and this index is not that credit.',
 'leads_to': (('grading/lessons/scoring/compile_native_sheet/every_tools_comparisons_on_one_scale_of_target_positions.py',
               'how the index is compiled, best per position, mean over the tools of the profile, geometric '
               'mean over the regions, which is why a second tool or an empty search lowers it'),
              ('grading/lessons/differential_credit/differential_credit/credit_for_new_candidates_and_the_separation_of_the_two_leaders.py',
               'the credit counted instead: an entry for each new candidate and one differential of the two '
               'leaders a test, which never falls'),
              ('grading/lessons/blast_database_features/grading_features/a_finding_read_by_code_from_a_kept_grading_and_checked_by_the_table_its_form_is_built_from.py',
               "how each target's per-algorithm components are handed on as checked features while the index "
               'itself is left out'))}
