LESSON = {'topic': 'Choosing the one reading of each arm: copies of a transcribed cell count once, equal numbers at '
          'different places never become replicates, and two readings of one cell empty the arm as '
          'conflicting',
 'use_when': 'building a comparison from rows that may repeat, be transcribed twice from one image, or '
             'disagree about one printed cell, so that a shared observation is never counted as independent '
             'evidence and a disagreement is shown instead of resolved',
 'files': ('task.py',),
 'says': "Before an arm's value is chosen, rows that are exact copies of each other collapse to one; equal "
         'values at different locations stay separate rows and are never taken as one measurement or as '
         'replicate samples. A physical cell is named by its source reference, artifact, table, row index '
         "and locator for a table, and for a retained transcription of an image by the original image's "
         'locator alone (original source, original artifact, image region), so several transcriptions of one '
         'image cell are the same cell.\n'
         'Each arm must then reduce to exactly one operand. For a table every row is its own operand, so two '
         'rows for the same ligand give ambiguous_reference_arm or ambiguous_test_arm; for transcriptions '
         'every distinct original cell is one operand, so copies of one cell make no ambiguity and two '
         'different cells do. An arm with no row gives missing_reference_arm or missing_test_arm. If any row '
         'of an arm names a physical cell that was read two different ways (different value, relation, '
         'spread, subject, state, experiment or ligand) anywhere in the extraction, the arm and the contrast '
         'are empty with conflicting_source_identity. Ambiguous and conflicting arms get the status '
         'conflicting on their cells and on the contrast; a missing or unreported arm gets unavailable. The '
         'conflict is shown, not settled by picking a reading.\n'
         'Why: shared measurements and repeated representations of one source stay shared, so two '
         'transcriptions of one image cell do not become two measurements, and equal numbers at two places '
         'are not turned into replicate samples. The minimum number of experiments the paper states is kept '
         'as printed and is never added up from rows.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_storage.py',
              "for a transcribed table every row's locator and original image are checked before the sheet "
              'is saved, so the identity used here points at a real image'),
             ('literature/evolutionary_history_evidence_literature_binding_reader.py',
              'the reader gives each matching row its table position as source.row_index and keeps the '
              'original location separately')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_binding_storage/LiteratureBindingRepository/a_transcribed_table_is_accepted_only_with_its_original_image_in_custody.py',
               'where the images behind the locators are checked'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'the comparison of two printed values across the families of measurement, where the binding '
               "contrast's rule that one printed cell read two ways empties the arm is one variant"))}
