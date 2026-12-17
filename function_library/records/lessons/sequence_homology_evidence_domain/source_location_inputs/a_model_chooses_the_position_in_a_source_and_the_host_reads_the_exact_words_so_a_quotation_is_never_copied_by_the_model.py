LESSON = {'topic': 'A model is asked only for where in a stored source the words are, and the host reads the exact '
          'words, so a quotation is never copied by the model',
 'use_when': 'a model must anchor a record to exact text of a stored source (a quoted sentence, a table '
             "cell's text, a name) and a misquotation would make the record's evidence false; designing the "
             'form that is shown to the model and the form that is stored',
 'files': ('task.py',),
 'says': 'Two forms exist for one anchor. The stored form (ANCHOR) holds source_ref, artifact_ref, start, '
         'end and quote, and its quote must equal the stored bytes artifact[start:end] exactly, as UTF-8, '
         'with punctuation. The input form is the same schema with the quote taken out: '
         'source_location_inputs(schema) walks any schema (objects, lists, nested) and, wherever an object '
         'has exactly the fields of a literal witness, removes quote from its properties and its required '
         'list and replaces its description with an instruction: select the retained source and the '
         'half-open UTF-8 byte interval [start, end); the host reads and stores the exact quotation; use '
         'byte offsets the source reader supplied, since character indices are not byte offsets. The shapes '
         'it recognizes are the two literal witnesses (source_ref, artifact_ref, start, end, quote) and '
         '(source_ref, representation, start, end, quote), and the same with a kind that is the constant '
         'text. Everything else is left as it is: image readings (VISUAL_ANCHOR, a pixel region of a '
         'registered image), cell selections and scientific text fields are not quotations of a byte '
         'interval and keep their own input forms. It returns a new schema and changes nothing of its '
         'argument; applying it twice gives the same schema.\n'
         "The path. The projected form is the one shown to the model (the A105 head's catalog lists every "
         "tool's input_schema as source_location_inputs(schema)) and the one the model's arguments are "
         'validated against (run_registry_tool, the required-grading action, the lead check). When a row '
         'with an input-form anchor reaches the store, the host fills the quotation: it checks that the '
         "anchor's source is the record's own source and that the artifact is one of that source's "
         'artifacts, that start < end lies inside the artifact, reads the bytes, decodes them as UTF-8 (a '
         'cut inside a character is refused: anchor_utf8_boundary_required) and validates the completed '
         'anchor against the stored form. An anchor that already holds a quote is not read again; the stored '
         "form and the byte check validate it. The code's own comment gives the reason: retrieve the "
         'selected text without asking a model to copy it. The model chooses where the evidence is and '
         'cannot alter what it says; the position it chooses is a witness a located match already supplies.\n'
         'Use it where the exact text is the evidence. Where the model is to read an image or a table, the '
         'anchor is a region or a selection of its own and no quotation is read for it. Fixed numbers: none '
         'of its own; the ceiling on a stored quotation is 16000 characters, and the host refuses a span '
         'longer than four times that in bytes before reading it (a UTF-8 character is at most four bytes).',
 'shows': 'from function_library.records.sequence_homology_evidence_domain import ANCHOR, VISUAL_ANCHOR, '
          'source_location_inputs\n'
          'shown = source_location_inputs(ANCHOR)\n'
          "assert 'quote' in ANCHOR['properties'] and 'quote' not in shown['properties'] and 'quote' not in "
          "shown['required']\n"
          'assert source_location_inputs(shown) == shown and source_location_inputs(VISUAL_ANCHOR) == '
          'VISUAL_ANCHOR\n'
          "print(shown['description'])",
 'runs': 'python',
 'seen_in': (('records/*_evidence_domain.py',
              'the function is the same in all five copies (only its docstring is worded differently); of '
              "the library's files, only the Episodes and literature code of the experimental-activity kind "
              'import it'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'catalog: every input schema shown to the model is projected; run_registry_tool: the arguments '
              'are validated against the projected schema'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/task.py',
              "catalog: the reading tool's input schema is projected; selection_schema uses it as the "
              "model's arguments"),
             ('literature/literature_reasoning.py',
              "reason_schema projects the whole of the reason tool's arguments; validate_lead checks a "
              "lead's witness against the projected lead form"),
             ('literature/literature_required_grading.py',
              'execute: the selection is validated against the projected action schema before anything is '
              'saved'),
             ('gene_annotation_episode/state.py',
              '_materialize_anchor: where the host reads the bytes and fills the quote, and the codes it '
              'refuses with; reasoning_schema is the projection of the reasoning form'),
             ('readers/sequence_homology_evidence_source_locations.py',
              'locate returns witnesses of the second literal shape (source_ref, representation, start, end, '
              'quote) that this projection recognizes')),
 'leads_to': (('readers/lessons/source_sequences/scan/a_source_is_scanned_for_residue_strings_whose_every_residue_keeps_the_bytes_it_came_from_through_markup_layout_and_numbered_rows.py',
               'how an Episode finds the byte position of a sequence written in a source, each residue '
               'keeping the bytes it came from'),
              ('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               'how an Episode finds where a quotation is written and gets back a witness whose numbers it '
               'copies into the anchor'),
              ('records/lessons/sequence_homology_evidence_domain/aliased/a_model_commits_typed_rows_that_name_each_other_by_local_alias_and_each_row_is_kept_or_refused_on_its_own.py',
               'the commit in which these anchored rows are written'),
              ('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               'the design for the other circumstance, where a page is read in parts with no stored byte '
               "positions: the model's quote is kept only when code finds its letters in what was read"),
              ('findings/lessons/image_evidence/visual_input/an_image_reaches_the_model_only_through_the_tool_that_made_its_view_and_a_region_it_cites_is_checked_against_that_view.py',
               'the anchor for the other kind of evidence, an image a model reads: a region in pixels of a '
               'view a tool registered, checked against that view, with no quotation read'))}
