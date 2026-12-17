LESSON = {'topic': "The path of an image from a stored file to the model's eyes and back as a cited region: made by a "
          'tool, attached by the host, cited in pixels, checked against the view',
 'use_when': "an Episode's model must read figures or other images as evidence and what it says about them "
             'must be tied to a place in the image and to the exact picture it saw, with nothing in the '
             "model's own reach able to choose what picture it is given",
 'files': ('task.py',),
 'says': 'The path has five steps, each in a different file.\n'
         '1. The model asks the tool image.view for a source and a frame (and, if it wants, an RGB '
         'conversion). The tool runs prepare_image, registers the PNG as a new source of provider '
         "'image.view' whose parent is the original image and whose request artifact is the canonical record "
         "of what was done, and stores an 'image_view' record, both with tool origin. It returns the view's "
         'reference.\n'
         "2. In the registry's code, right after image.view completes, the host sets result['visual_inputs'] "
         'to visual_input(store, view_ref). visual_input is view_metadata, which checks the whole chain (see '
         "its lesson). The code's comment says why it is done there and nowhere else: only this host adapter "
         'can select a visual input; an attachment instruction is never read from nested provider or model '
         'content, from historical child work, or from a query response. So the model cannot make a file, a '
         'path or a stored record into something it is shown by writing it in a result.\n'
         "3. The registry's resolve_image_input passes the store, a scratch folder of the running unit and "
         "the selection to this module's resolve_image_input, which gives back the picture itself (see its "
         "lesson); the tool's description says the next reasoning call receives the actual pixels.\n"
         '4. The model reads the pixels and may record an observation with a visual anchor: the view '
         'reference, the image artifact reference and a region in rendered PNG pixels from the top-left, '
         'half-open [x, x+width) by [y, y+height). The record schema says this anchor is a reasoned reading '
         'of a registered view, not a literal quotation or a performed assay.\n'
         '5. When the observation is stored, the store requires reasoning origin (an extracted origin is '
         'refused), no text anchor beside the visual one, a view made by a tool, a view whose source is the '
         "observation's own source, an image artifact equal to the view's, and a region that lies inside the "
         "view's width and height (visual_anchor_region_outside_image otherwise).\n"
         'What each side is given: the model sees pixels and exact metadata (frame, size, modes, what was '
         'not done); code holds the custody and bounds. The model chooses what to look at and what it sees '
         'there; it is never asked to copy a number out of a picture into a hash or a path, and cannot '
         'change which picture its region points into.\n'
         'Use this path when images are evidence read by a model.\n'
         'Fixed numbers: none in this path; the one limit a model meets is that a region must lie inside the '
         "picture's size.",
 'seen_in': (('tools/sequence_homology_evidence_tools.py',
              'the image.view operation (builds the source and the view), the place where visual_inputs is '
              "set, and resolve_image_input of the registry, which calls this module's resolve_image_input"),
             ('findings/image_evidence.py',
              'prepare_image makes the view; view_metadata and visual_input check it; resolve_image_input '
              'gives the picture'),
             ('records/sequence_homology_evidence_domain.py',
              "VISUAL_ANCHOR and the 'image_view' record schema: the fields the model writes and the fields "
              'the tool writes'),
             ('gene_annotation_episode/state.py',
              'where an observation with a visual anchor is checked: origin, view, source, image and region '
              'bounds'),
             ('literature/experimental_activity_evidence_literature_ratio_source_validation.py',
              'a later check of a saved sheet: each available view must carry its saved metadata, hashes and '
              'receipt, and these are checked against each other')),
 'leads_to': (('findings/lessons/image_evidence/prepare_image/a_derived_image_is_checked_against_the_stored_records_when_it_is_made_when_it_is_selected_and_when_it_is_attached.py',
               'steps 1 to 3: what the view holds and what was refused, the chain check, and the picture '
               'handed to the model'),
              ('records/lessons/sequence_homology_evidence_domain/source_location_inputs/a_model_chooses_the_position_in_a_source_and_the_host_reads_the_exact_words_so_a_quotation_is_never_copied_by_the_model.py',
               'the same division where the evidence is words: the model names a byte interval and the host '
               'reads the quotation, as here it names a region of a picture the host attached'),
              ('literature/lessons/experimental_activity_evidence_literature_ratio_source_storage/LiteratureRatioSourceRepository/a_printed_signal_goes_from_the_episodes_nomination_to_the_cell_a_grader_takes_through_five_pieces_that_each_take_only_what_the_last_saved.py',
               'where a cited region goes next: a number printed in a figure, typed as the quote of a region '
               "of the Episode's own view, read, calculated and checked into a cell a grader takes"),
              ('literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/a_finding_is_a_source_bound_proposition_asked_of_one_question_and_a_commit_writes_it_as_ordered_rows.py',
               'what the model writing findings is told of an image: a plot or gel read from it is a '
               'reasoned visual observation, and an image alone establishes no role on the target'))}
