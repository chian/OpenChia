LESSON = {'topic': 'A printed statistic is read only when its label, its unit and its table column agree with the '
          'number selected, and a value that cannot yet be computed with (a range, an approximation, a '
          'negated comparison, a non-finite value) is kept with a named reason instead of being dropped or '
          'turned into a point',
 'use_when': 'reading a reported statistic that is a ratio or a percent (a coefficient of variation, a '
             'control-separation statistic) out of printed text or an HTML table, where the page may hold '
             'neighbouring statistics of other kinds in the same row or column, and where a number written '
             "as 'about 5', '3 to 6' or 'not below 4' must not become 5, 4.5 or 4",
 'files': ('task.py',),
 'says': "read_measurement_validation_inputs is the family's reader (see the pattern lesson of the reader "
         'for what every reader does: the Episode names where a number is and what it means, code reads the '
         "number from the source's bytes). It also takes, by selection and not by value, two cells of an "
         'earlier sheet (taught with recovery_pair_reasons). What is particular to it is how one printed '
         'statistic is accepted.\n'
         'The number. The Episode selects a passage and the characters of the numeral inside it. A numeral '
         'whose neighbours would make it part of a longer token is refused (partial_source_numeric_token: a '
         'letter, a digit, a point, an exponent mark, a sign or an underscore just before it; a digit, a '
         "point, an exponent mark or a sign just after it, except a point that ends a sentence; so the '5' "
         "of '0.5' or of 'V5' cannot be taken); a number with a thousands comma is refused; a span that cuts "
         'through markup or through an entity is refused, since markup attributes and entity code points are '
         'not printed statistics. The value is the exact fraction of the printed token, and its measurement '
         'key is made from the artifact and the byte positions, so the same printed number named twice is '
         'one measurement. The whole visible field that holds it (the cell, the paragraph, the title or the '
         'caption) is kept with it, so a qualifier printed in the field stays with the number.\n'
         'The relation. Whether the printed number is a point or a bound is read from the words and signs '
         'around it. The shared classifier refuses lower limits and approximations; this reader finds those '
         "markers first, takes them off for the classifier's other checks, and then puts the meaning back: "
         "'greater than', 'at least', 'or more', 'and above' become a lower bound (ge for '>=', 'at least' "
         "and 'no less than'; gt for the others, 'or more' and 'and above' among them). Three things are "
         'kept but not computed with, each with a reason the calculator later copies onto the cells that '
         "need the number: an approximation ('about', '~', 'approximately') keeps its value with relation "
         "approximate and source_approximation_unimplemented; a range ('3-6', 'between 3 and 6', '[3, 6]') "
         "keeps no value, relation range and source_range_unimplemented; a negated comparison ('not less "
         "than') has relation unresolved and source_negated_comparison_unimplemented; NaN or Inf is a point "
         'with no value and nonfinite_source_statistic_unavailable. Nothing is rounded to a point.\n'
         "The label, the unit and the column. The label's passage must name the statistic it is for (CV or "
         'coefficient of variation; Z-prime written in the usual ways), whole and not as part of a longer '
         'word, and must not also name another statistic (for a CV: a relative error or a Z-prime; for a '
         'Z-prime: a CV or a relative error), else the label is ambiguous and refused. The unit is one of a '
         "closed list of spellings (percent: '%', '%CV', 'percent', 'per cent', 'percent coefficient of "
         "variation'; fraction: 'fraction', 'dimensionless', '1'), the quoted unit passage must be whole and "
         'agree with the unit declared, and a unit printed straight after the number (even after a '
         'plus-or-minus spread) must agree too; a physical unit after a CV (mol, M, mg, g, s, min, Hz) is '
         'refused, and a Z-prime is accepted only as a fraction. Where the number is in a table, the label '
         '(and a table-placed unit or basis) must sit in the same column, in the same cell or in a header at '
         "or above the number's row; a table whose spans overlap or are zero is refused as ambiguous "
         "geometry, and a label taken from another artifact than the number's is refused as borrowed. The "
         'geometry guard decides where a cell is, never what it means.\n'
         'Why it is built so: the module says that scientific relationships are explicit interpretations of '
         'the Episode and that the reader does no acquisition, no private lookup and no input or output of '
         'its own, so the reader may only authorize received facts through its callbacks and check that what '
         'is quoted agrees with the bytes.\n'
         'Reuse: the number reader, the column association, the table geometry guard, the visible-span check '
         'and the field witness of this file are the ones other families import for their own printed '
         'numbers (product coupling, measurement comparison, concentration window, compiled assay); a '
         'designer who needs the same care for another statistic builds on these and keeps its own label and '
         'unit rules.\n'
         'Fixed numbers: none takes a decision. The lists of unit spellings and of physical units are '
         "equivalences and exclusions of the statistic's definition.",
 'seen_in': (('literature/experimental_activity_evidence_literature_measurement_validation_inputs.py',
              'the same code for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_partner_source_fields.py',
              "the shared classifier of a number's relation and of its unit neighbours, which this reader "
              'wraps for lower limits, approximations and negations'),
             ('literature/evolutionary_history_evidence_literature_product_coupling_inputs.py',
              'imports _read_number, _associate, _visible_span and _field_witness of this file to read its '
              'own numbers'),
             ('literature/evolutionary_history_evidence_literature_measurement_comparison_inputs.py',
              'imports _read_number, _associate, _table_cells, _visible_span and _field_witness of this '
              'file'),
             ('literature/evolutionary_history_evidence_literature_concentration_window_inputs.py',
              'imports the column association, the table geometry guard and the visible-span check of this '
              'file'),
             ('literature/evolutionary_history_evidence_literature_compiled_assay_inputs.py',
              'imports the table geometry guard, the column association and the visible-span check of this '
              'file')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'what every reader of a family does, of which this is the reader of two statistics'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/measurement_validation_population_schema/a_link_between_two_reported_numbers_is_a_stated_reading_with_a_quote_from_a_closed_list_and_unknown_is_allowed.py',
               'the request form that carries the selections and the stated links this reader reads'),
              ('literature/lessons/evolutionary_history_evidence_literature_compiled_assay_storage/LiteratureCompiledAssayRepository/an_operand_from_another_familys_sheet_is_named_by_sheet_and_component_kept_as_received_and_known_by_where_it_was_read.py',
               'the other kind of input this reader takes, cells of an earlier sheet named by sheet and '
               'component, and how the recovery pair is judged'),
              ('literature/lessons/evolutionary_history_evidence_literature_measurement_validation_inputs/validate_measurement_validation_extraction/the_kept_record_is_checked_again_without_the_source_down_to_each_number_relation_and_reason.py',
               'how the record this reader returns is checked again without the source, down to each '
               "number's relation and reason"))}
