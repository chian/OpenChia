LESSON = {'topic': "The text before and after a selected number is read only inside the number's own field of the "
          'markup: a structural tag is a wall, an inline tag is invisible, and an escaped sign is a sign',
 'use_when': 'looking at what stands just before and after a number in a table or paragraph of marked-up '
             'text, in order to tell a limit, an approximation, a unit or a clipped number, deciding which '
             'neighbouring text belongs to the number',
 'files': ('task.py',),
 'shows': 'from function_library.literature.evolutionary_history_evidence_literature_rate_native_inputs '
          'import _number\n'
          'from function_library.literature.evolutionary_history_evidence_literature_assay_inputs import '
          '_Sources\n'
          '\n'
          'def relation(text, piece, digits):\n'
          '    data = {("s1", "original"): {"artifact_ref": "a1", "content": text.encode()}}\n'
          '    start = text.index(piece)\n'
          '    witness = {"source_ref": "s1", "representation": "original", "start": start, "end": start + '
          'len(piece)}\n'
          '    first = piece.index(digits)\n'
          '    selection = {"witness": witness, "number_start": first, "number_end": first + len(digits)}\n'
          '    return _number(selection, _Sources(lambda ref, rep: data[(ref, rep)]), "rate")["relation"]\n'
          '\n'
          'assert relation("<td>&lt; 0.5</td>", "0.5", "0.5") == "lt"\n'
          'assert relation("<tr><td>&lt;</td><td>0.5</td></tr>", "0.5", "0.5") == "point"\n',
 'runs': 'python',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_native_inputs.py',
              'the same function'),
             ('literature/evolutionary_history_evidence_literature_kinetic_inputs.py',
              'reads the neighbours of its numbers and units with this function'),
             ('literature/evolutionary_history_evidence_literature_optical_inputs.py', 'the same'),
             ('literature/evolutionary_history_evidence_literature_completion_time_inputs.py', 'the same'),
             ('literature/evolutionary_history_evidence_literature_active_site_inputs.py', 'the same'),
             ('literature/evolutionary_history_evidence_literature_product_partition_inputs.py', 'the same'),
             ('literature/evolutionary_history_evidence_literature_amount_inputs.py',
              'the same, for the unit that follows an amount'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_inputs.py',
              'the same, for the numbers and units of a window'),
             ('literature/evolutionary_history_evidence_literature_controlled_response_inputs.py',
              'the same'),
             ('literature/evolutionary_history_evidence_literature_ion_discrimination_numbers.py',
              'the same')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/read_rate_source_inputs/only_a_rate_may_be_a_limit_or_approximate_its_spread_and_count_must_be_plain_points.py',
               'what the reader does with the neighbours it finds'),
              ('literature/lessons/evolutionary_history_evidence_literature_partner_source_fields/read_source_number/a_printed_number_is_read_by_code_from_the_place_an_episode_named_and_the_text_around_it_decides_whether_and_as_what.py',
               'the shared reader of scalars, which lets a structural tag stand as a space for a qualifier '
               'before the number: the other scope this lesson compares')),
 'says': "To say what a number is, the reader needs the text next to it, and that text must be the number's "
         "own. The source is marked-up text (HTML or JATS). The reader takes the source's bytes before and "
         'after the selected numeral, ends the text before at the last structural tag (cell, row, table, '
         'paragraph, division, section, title, caption, list, list item, rule, display formula) and the text '
         'after at the first one, removes the inline tags that are left (italics, superscripts and the like, '
         'which have no width in the printed word), and turns escaped characters into characters after the '
         'tags are gone, so an escaped less-than is read as a less-than and is never mistaken for a tag. The '
         'bytes of the selection and their absolute positions are never changed.\n'
         'What follows: a limit sign, an approximation word or a unit that stands in the same field is seen; '
         'one that stands in the previous or next cell is not. A table that prints "<" in one cell and 0.5 '
         'in the next gives a point, and the same text in one cell gives a limit. The qualifier and the unit '
         'are looked for in the source bytes around the selected numeral, not only inside the selection, so '
         "the selection need not hold them; they must stand in the number's own field.\n"
         'The two scopes. The shared reader of scalars in the library keeps, for a unit and for the other '
         'end of an interval, this same rule, and says why: an adjacent value in another table field is not '
         "the other end of this number's interval, and a unit cannot continue through another table field. "
         'For a qualifier before the number it lets the structural tags next to the number stand as spaces, '
         "so that a marker in the cell or on the line before is still seen. This reader's docstring says "
         'that structural tags bound fields and inline tags expose real lexical neighbours; it applies the '
         'wall to qualifiers as well, so a limit sign printed in the cell before the number is not seen '
         'here.\n'
         'Fixed numbers: none takes a decision of an Episode. The list of structural tags is the closed '
         'vocabulary of what ends a field.'}
