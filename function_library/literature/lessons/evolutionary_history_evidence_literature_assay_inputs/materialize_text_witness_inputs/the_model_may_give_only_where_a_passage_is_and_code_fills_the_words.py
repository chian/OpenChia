LESSON = {'topic': 'A model that selects a passage of plain text by its position gives no words: code reads the words from '
          'the source bytes, and any words the model does give must still match exactly and are never repaired',
 'use_when': 'letting a model nominate evidence by its position in a text, with code reading the words from the source, '
             'while a quotation the model does give is still held to the bytes',
 'files': ('task.py',),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          'materialize_text_witness_inputs\n'
          '\n'
          "text = 'The net rate was 12.5 uM/min.'\n"
          "source = {('s1', 'original'): {'artifact_ref': 'a1', 'content': text.encode()}}\n"
          "place = {'source_ref': 's1', 'representation': 'original', 'start': 17, 'end': 28}\n"
          "filled = materialize_text_witness_inputs({'molecule': place}, read_source=lambda ref, rep: source[(ref, "
          'rep)])\n'
          "assert filled['molecule']['quote'] == '12.5 uM/min'\n"
          '# a place of another kind of object is left as it is\n'
          "image = {**place, 'kind': 'image'}\n"
          "assert materialize_text_witness_inputs({'x': image}, read_source=lambda ref, rep: source[(ref, "
          "rep)])['x'] == image\n",
 'runs': 'python',
 'says': "materialize_text_witness_inputs(value, read_source=...) walks the model's arguments and, wherever it finds "
         "a bare place (source_ref, representation, start, end, or the same with kind 'text'), adds the quote by "
         'reading those bytes through the callback that authorizes the source. It is applied after the arguments '
         'have been admitted as a closed form and before the validator that reads them. A place that already carries '
         'a quote is left exactly as it is, so the ordinary check still compares the quote with the bytes and '
         'refuses a mismatch; an object of another kind (an image interpretation, for instance) is never turned into '
         'a text witness.\n'
         'Why: the comment in the reader says it. A new selection names only the interval of the retained source; '
         'explicit quotations stay supported and must still match; a bad supplied quotation must never be silently '
         "repaired. So a bare selection carries only where, and a quote that was "
         'typed and is wrong is still a refusal. When it is refused, the error carries an observation of the '
         "selected bytes only (the span's text, as text and as an escaped literal, how long each side is, the first "
         'byte at which they differ), and proposes no '
         'replacement arguments and no interpretation.\n'
         'Raises: an empty span, a span past the end of the source, a span that cuts a UTF-8 character in two, and a '
         'source the callback refuses. Fixed numbers: none.',
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader of a family in general: the closed arguments, the callback that authorizes a source, the '
               'identity key of a measurement'),
              ('literature/lessons/literature_perturbation_inputs/perturbation_population_schema/the_request_form_of_a_reader_has_no_field_for_a_number.py',
               'the request form of a family in general: places, quotes and fixed meanings, never a number')),
 'seen_in': (('literature/experimental_activity_evidence_literature_assay_inputs.py',
              'the same code in the other kind of evidence'),)}
