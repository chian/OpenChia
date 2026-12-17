LESSON = {'topic': 'Check a saved pair of files (the sheet and the scores) by the exact set of fields each must hold, '
          'by their shared companion being the same in both, and by one pointer for every place a stored '
          'check belongs to, with no recalculation of what was frozen',
 'use_when': 'keeping a result as two files that must stay consistent (the inputs and the numbers), when a '
             'later reader must be able to trust the pair without redoing the whole calculation, and when a '
             'check may be made once in full when the pair is written and afterwards only in shape',
 'files': ('task.py',),
 'says': 'validate_native_blast_correspondence_collections takes the sheet and the scores. It refuses '
         '(always with a coded error, native_blast_correspondence_collections_required first) unless: the '
         'sheet has exactly the fields schema, collection, searches, publication_inputs and correspondence; '
         'the scores have exactly schema, searches, rows, metric_definitions, correspondence and '
         'fallback_hsp_components; the two schema names are the expected collection names; and the '
         'correspondence in the sheet is identical to the one in the scores (compared as sorted JSON). '
         'Closed field sets mean that a field added or dropped is noticed rather than passed over.\n'
         '\n'
         'It then validates the shared companion, and checks its instances against the scores by pointer. '
         'Each instance carries a source_pointer saying which saved component it was made from: '
         '/searches/N/scores/components for each search whose scores exist, '
         '/fallback_hsp_components/N/component for each segment kept where no search calculation was '
         'possible. The set of pointers the instances carry must be exactly the set the scores need '
         "(otherwise native_blast_correspondence_instances_conflict), every instance's axis basis must be "
         '"qualified" (otherwise native_blast_correspondence_axis_conflict), and each instance is compared '
         'with the stored component it points to by validate_blast_correspondence_instance, which compares '
         'what is stored and does not calculate the segments again. A search that failed has no scores and '
         'so no instance; a pointer for it would be a conflict.\n'
         '\n'
         'The admission flag decides how much the shared companion check does. With admission the saved '
         'numerical sheet of each instance is recalculated and compared; without it only the custody shape '
         'is validated. The job that writes the files calls it with admission, once, before anything is '
         'written, and the preparation that runs that job calls it with admission again on the files the job '
         'left; the readers that reuse retained files, publish rows or re-check one observation call it '
         'without.\n'
         '\n'
         'When this is the right design: a result that is written once and read many times by code that does '
         'not repeat the calculation.\n'
         '\n'
         'Fixed numbers: none.',
 'seen_in': (('records/native_blast_pairwise_*_values.py', 'the function itself'),
             ('jobs/native_blast_result_*.py',
              'calls it with admission=True before writing the sheet and the scores; its fallback segments '
              'are the second kind of pointer'),
             ('records/native_blast_result_publication.py',
              'calls it without admission on retained files before reusing them, and turns a failure into a '
              'retained-correspondence conflict'),
             ('readers/native_blast_hsp_views.py',
              "calls it without admission before checking one observation's row against the saved files"),
             ('tools/alignment_correspondence.py',
              'validate_correspondence_artifacts, whose admission flag is the difference described above'),
             ('grading/sequence_homology_evidence_blast_pairwise_grader.py',
              'validate_blast_correspondence_instance, the per-instance comparison')),
 'leads_to': (('tools/lessons/alignment_correspondence/validate_correspondence_artifacts/checking_saved_sheets_and_components.py',
               'the check of the shared companion whose admission flag decides whether the saved numbers are '
               'worked out again or only their shape is checked'),
              ('records/lessons/native_blast_result_publication/validate_native_blast_publication/what_is_handed_back_is_trusted_only_by_making_it_again_from_what_is_kept_and_comparing.py',
               'how a later reader trusts the retained pair without grading again: it checks them without '
               'admission and rebuilds what it publishes from them'))}
