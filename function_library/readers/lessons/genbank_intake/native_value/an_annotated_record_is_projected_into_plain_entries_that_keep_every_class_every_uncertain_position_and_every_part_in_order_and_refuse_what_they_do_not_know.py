LESSON = {'topic': 'Projecting what a parser returned for an annotated record into plain entries, one for the record '
          "and one for each feature, that keep every value's class, every uncertain position, the order of a "
          "location's parts and which stretches of the sequence are defined, and that refuse a type they do "
          'not know instead of storing it as text',
 'use_when': 'an outside parser returns rich objects for a record that describes itself (metadata, '
             'references, many features, coordinates that may be uncertain or joined from parts, a sequence '
             'that may be missing or defined only in pieces), and they are to be stored as plain data that a '
             'later step reads as evidence, so that no uncertainty, order or kind of value is lost on the '
             'way and an unknown object never passes for a string',
 'files': ('task.py',),
 'says': 'The point. What the parser returned is stored as data in a closed set of forms that still says '
         "what the parser returned: a value's class is kept wherever the plain form would lose it, an "
         'uncertain coordinate stays uncertain, the parts of a location stay in the order the file gave '
         'them, a partly defined sequence says which ranges are defined, and an object of a type the '
         'projection does not know raises a TypeError with a plain name, which the reader catches on exactly '
         "the part that holds it and reports as that part's failure. Nothing is turned into text to make it "
         'fit.\n'
         '\n'
         'native_value(value). Text, booleans, integers, floats and None stay as they are, tested by exact '
         'type, so a subclass of int is not taken for a plain integer. A mapping stays a mapping, but only '
         'with text keys (otherwise unsupported_native_mapping_key). A list stays a list; a tuple becomes '
         "{'class': 'tuple', 'items': [...]}, so a tuple and a list stay different after storage. A "
         'position, a location and a reference are converted by their own rules, each as a mapping that '
         'carries its class name. A position is tried before the plain scalars, because most fuzzy positions '
         "inherit int and would otherwise lose their class (the code's comment says so). Anything else "
         'raises unsupported_native_metadata_type.\n'
         '\n'
         "native_position(value) gives class, nominal, text and the position's own attributes. nominal is "
         'the integer the parser takes the position to be, not a boundary established in the sequence; a '
         'position that is not a number (an unknown position) has nominal null and is kept, not dropped or '
         'made zero. A fuzzy position and an exact one with the same nominal number stay different by their '
         'class and attributes. native_location(value) gives None for no location; for a single range its '
         'class, text, start and end (each a native_position), strand as the parser gave it (0, unknown or '
         'None kept), and the reference sequence and database where it names one; for a compound location '
         'its class, text, operator (join, order), strand and parts, each converted the same way, in the '
         'order given and not sorted by coordinate; any other location type raises '
         'unsupported_native_location_type.\n'
         '\n'
         "One entry for the record, one for each feature. native_record(record) gives the record's own "
         'fields: id, name, description, dbxrefs, annotations (references with all their attributes), letter '
         "annotations, the sequence's sequence_metadata, and feature_count; it holds no feature. "
         'native_feature(feature, index) gives one feature: its index in the record, id, type, location and '
         'qualifiers (values in their original order and form), and coordinate_meaning '
         "'native_zero_based_nominal_positions_fuzziness_and_part_order_retained', which tells a reader of a "
         "stored location that these are the parser's zero-based nominal positions, not coordinates checked "
         'against the sequence. Because each feature is projected in its own try, one that cannot be '
         "converted gives an entry with feature null, its index and the exception's class and message, and "
         'the other features are projected as usual; a record whose metadata cannot be converted keeps the '
         'failure in its own entry and its features are still read.\n'
         '\n'
         'sequence_metadata(sequence) gives length, defined (true when all of it is defined) and '
         'defined_ranges as [start, end] pairs; when it is not all defined it adds defined_fragments, the '
         'text of each defined range and nothing for the rest. A sequence with no defined range has an empty '
         'list of fragments and the length it says it has. The bases that are not there are never filled '
         'in.\n'
         '\n'
         'When to use it. Use this projection when the stored form is later read as evidence and downstream '
         "steps must be able to tell an exact boundary from an uncertain one, a join's order from a sorted "
         'one, a missing sequence from an empty one, and a value the parser gave from one it did not '
         'understand. Give each part its own entry when the parts are many or independent, so each is stored '
         'and found alone and the failure of one is a fact about that part; when the parts only make sense '
         'together, one entry for the whole is simpler. When every position is known to be exact, start, end '
         'and strand are enough; where only display is wanted, a plain string conversion is simpler and '
         'loses nothing that matters.\n'
         '\n'
         'Fixed values: none.',
 'with': ('native_position', 'native_location', 'native_record', 'native_feature', 'sequence_metadata'),
 'shows': 'from Bio.Seq import Seq\n'
          'from Bio.SeqFeature import BeforePosition, CompoundLocation, ExactPosition, SimpleLocation\n'
          'from function_library.readers.genbank_intake import native_location, native_value, '
          'sequence_metadata\n'
          '\n'
          'location = CompoundLocation([SimpleLocation(BeforePosition(5), ExactPosition(10), strand=1), '
          'SimpleLocation(0, 3, strand=1)])\n'
          'kept = native_location(location)\n'
          "assert kept['operator'] == 'join' and [part['start']['nominal'] for part in kept['parts']] == [5, "
          '0]\n'
          "assert kept['parts'][0]['start']['class'] == 'BeforePosition' and "
          "kept['parts'][0]['start']['text'] == '<5'\n"
          "assert native_value((1, [2])) == {'class': 'tuple', 'items': [1, [2]]}\n"
          'try:\n'
          '    native_value(object())\n'
          "    raise SystemExit('stored an unknown object')\n"
          'except TypeError as error:\n'
          "    assert str(error) == 'unsupported_native_metadata_type'\n"
          "partly = sequence_metadata(Seq({2: 'ACG'}, length=10))\n"
          "assert partly['defined'] is False and partly['defined_fragments'] == [{'start': 2, 'end': 5, "
          "'sequence': 'ACG'}]\n",
 'runs': 'python',
 'seen_in': (('readers/genbank_intake.py',
              'native_value, native_position, native_location: the closed set of forms; native_record and '
              'native_feature: one entry for the record and one for each feature; sequence_metadata: the '
              'defined ranges and fragments; records: each projection in its own try, so a failure is '
              'reported on the part that holds it'),
             ('readers/material_parsing.py',
              'records() hands the GenBank format to the reader that yields these entries'),
             ('gene_annotation_episode/materials.py',
              '_native_entry: each entry written as one JSON line, with a small preview of it (feature type, '
              'location text, qualifier count, whether the sequence is available) and its byte span kept in '
              "a table under the record's ordinal, the entry's kind (record or feature) and the feature's "
              'index, so each entry can be found again by what it is')),
 'leads_to': (('readers/lessons/material_parsing/records/a_supplied_sequence_file_is_read_record_by_record_into_what_was_read_and_typed_failures_and_each_format_starts_again_only_where_a_record_start_is_certain.py',
               'The reader these entries come out of: how a file is framed into records, the code of each '
               "failure, and why the file's own statements are kept apart from what the caller declared."),
              ('readers/lessons/blast_vdb_inputs/read_blast_vdb_sequence_table/each_fetched_file_has_its_own_reader_that_keeps_what_is_written_and_names_what_it_does_not_support.py',
               'The other design, for when a later computation needs exact coordinates: only the exact '
               'location forms are taken, and any other form is named as written instead of kept as an '
               'uncertain position.'))}
