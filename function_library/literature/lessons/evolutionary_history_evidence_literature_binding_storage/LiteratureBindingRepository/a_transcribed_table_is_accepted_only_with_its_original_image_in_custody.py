LESSON = {'topic': "A table that was transcribed from an image is saved only when every row's original image is held, "
          "is a parent of the table, opens as an image and contains the row's region: custody is checked, "
          'the pixels are not read',
 'use_when': 'keeping numbers that a model or person transcribed from a figure or scanned table, so that '
             'each number can be traced to a region of a retained original and no number rests on an image '
             'that is missing, unrelated or too small to hold it',
 'files': ('task.py',),
 'says': 'When populate is asked for representation retained_visual_transcription, the table text is a JSON '
         'table whose rows each name a locator: the original source, the original artifact and an image '
         'region (x0, y0, x1, y1). After the reader has validated the whole table (including rows the '
         "request does not select), the store checks every row's locator for custody: the original source is "
         "in the Episode's scope and is a source record; its artifact is the one the locator names; it is "
         "among the transcribed table's own parent sources; its bytes open as an image (otherwise "
         'retained_visual_original_image_required); and the region lies inside the image, with positive '
         'width and height (otherwise retained_visual_region_outside_image). A lineage that does not hold is '
         "refused as retained_visual_lineage_mismatch. Each original image joins the sheet's parent sources, "
         "so the sheet's custody and replay include the picture the numbers came from. Every other declared "
         'parent of the table (for example the page that gives the units) is also checked and kept as a '
         'parent, even when no selected row uses it.\n'
         'What it does not do: it does not read pixels, check that a number matches its region, or decide '
         'what the experiment means. A retained transcription is not OCR and not raw instrument data; the '
         'sheet marks such numbers with the origin visual_transcription, and it is carried on every '
         'projected cell as source_origins.\n'
         'Why it is built so: the check inspects every locator of the table for custody without selecting '
         'new science, so a row that no selection uses is still held to the same custody.\n'
         "Source access in this copy: a source is readable when it lies in the store's scope and is a source "
         'record; an Episode working on one page, or below it, may read only sources that descend from that '
         'page (literature_reading_outside_assigned_source). No ledger of what was received is kept here: '
         'the store the Episode is given is already the custody.\n'
         'Fixed numbers: none. The image region is four non-negative integers with x0 < x1 and y0 < y1, a '
         'property of a rectangle, and no decision of an Episode turns on it.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_reader.py',
              "the locator's own form (original source, original artifact, a positive integer region) is "
              'validated when the table is read'),
             ('literature/evolutionary_history_evidence_literature_binding_calculations.py',
              '_physical_identity names a transcribed cell by its original locator')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_storage/LiteratureRateRepository/the_same_store_with_custody_left_to_a_scoped_store.py',
               'why this copy keeps no run or Episode ledgers'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_visual_inputs/read_binding_visual_inputs/a_number_printed_in_an_image_is_nominated_by_the_episode_authenticated_by_code_and_read_only_when_exact.py',
               'how such a transcription is made in the first place: the Episode nominates rectangles and '
               'readings, and code makes a number only of an exact reading'))}
