LESSON = {'topic': 'Reading a number printed inside an image: the Episode nominates the rectangle and types what it '
          'sees there with how sure it is; code authenticates the image bytes and the geometry, makes a '
          'number only of a reading stated exact, keeps every other reading as a status, withdraws two '
          'readings of one place that disagree, and never certifies that the typed text is what is printed',
 'use_when': 'reading values out of a figure, a scanned table or a crop of a page image, where there is no '
             'text to take a span from, some cells will be blurred or crowded, the same printed cell may be '
             'read twice, and the next step must receive only numbers tied to a place in the original '
             'picture and never a guess or a partial table passed off as whole',
 'files': ('task.py', 'episode.py'),
 'says': 'The point. When a number exists only as pixels, code cannot find it again in the source the way it '
         're-finds a quoted span of text. What code can do is hold the Episode to the picture. The Episode '
         'nominates, for each printed cell, a rectangle in a stored image and a transcription of what is '
         'printed there, with a reading state (exact, ambiguous, unreadable or conflicting). Code checks '
         'that the image is the one named and the rectangle lies in it, makes a number only of an exact '
         'transcription, by its own grammar and unit table, and labels every transcription and meaning as '
         "the investigating Episode's interpretation. The module says of itself that it is not character "
         'recognition and calls no model, and its record says so: an image quote is authenticated '
         "'image_bytes_and_geometry_only', a text quote 'exact_utf8_byte_span'.\n"
         'How it works, the same in every reader of this family. The request form is closed: images, '
         'rectangles (four non-negative integers, a positive box), quotes, meanings that are either free '
         'text with their quotes or a value from a fixed list (the parameter kind, the uncertainty basis), '
         'and no field where a measured value could be typed; the transcription, a quote of a rectangle, '
         'stands where a number would be. Its state must agree with what it holds: exact has one candidate '
         'and no fragments, unreadable has none, ambiguous and conflicting show at least two candidates with '
         'different quotes. A malformed request (a missing field, an image id the request does not declare, '
         'a repeated id, a bad box) is refused before any source is read. The schema function gives the '
         'structure only; what a schema cannot say (that every image id named is declared, that no id is '
         'repeated, that a box has positive width and height, that a state agrees with its candidates, that '
         'an image with no crop mapping is its own original) the reader checks, and refuses with a named '
         'code and field.\n'
         'The custody of images and quotes is one class, _Inputs, of the visual table reader. It reads each '
         "source once per reference and representation through the caller's read_source(reference, "
         'representation), which decides whether the Episode may read it; it decodes each image once, '
         'accepting a single-frame PNG or JPEG in grey, RGB or RGBA, and hashes the bytes. A stored image '
         "may be a crop of the original page: the request gives the crop's region in the original and "
         'whether the colours were converted to RGB, code cuts that region out of the original and requires '
         'every pixel to be equal, and every rectangle in the crop is turned into a place in the original. A '
         'failure is kept with the dependency it belongs to and raised again at every use of it, so each '
         'cell that rests on a bad image carries the same error and no other cell does.\n'
         'Only an exact transcription becomes a number, parsed by the grammar of the binding table reader: a '
         'number with an optional plus-or-minus spread, a bound (>, >=, <, <=, the signs for at least and at '
         'most) which may carry no spread, or the literal n.d., kept as printed and meaning only that the '
         "operand is unavailable, never expanded to 'not determined' or 'not detected'. The unit must be one "
         'spelling of the unit table (nM, uM, the two micro signs, mM) and the value is scaled to nM by its '
         "exact factor. Every quoted candidate and fragment of the expression must lie inside its cell's "
         'rectangle on the same original image (expression_outside_canonical_cell), so a quote cannot name '
         'another part of the page than the cell it reads. A reading that is not exact keeps its state and '
         'has no number; nothing is guessed from other readings.\n'
         "One place is one cell. Each cell's location is its original source, its original artifact and its "
         "rectangle in the original after the crop's offset; its key is a hash of that location. Two "
         'nominations from different crops that land on exactly the same rectangle are one cell; two '
         'rectangles that differ at all are two cells even if they overlap. When readings of one cell differ '
         '(in the table reader, the quoted text or the ligand it names; in the interaction reader, see (3) '
         'below), or one is conflicting, every one of them is set to conflicting with no number; when they '
         'do not differ but one is ambiguous or unreadable, those that had a number are withdrawn to '
         'ambiguous, because a second uncertain reading of the same cell cannot be discarded. Identical '
         'exact readings stay, and the sheet built after counts them once. Which reading is right is never '
         'decided here. Rectangles of different cells that overlap are listed (geometry_overlaps) and '
         'nothing more.\n'
         'The adjustment between the two readers. The visual table reader (read_binding_visual_inputs) reads '
         'many cells of one table of IC50 or reported Hill Kd values: one unit transcription for the whole '
         "table, image only; subject, state, experiment and each cell's ligand as quoted free-text meanings; "
         "the uncertainty basis ('unknown' is the one basis that needs no quote) and a minimum count of "
         'experiments, kept as stated and never upgraded (a minimum is not an exact n, a basis is not a '
         'statement that preparations were independent); the count must stand in its quote as a whole token, '
         'not as part of 13 or 3.5. Its every source failure, an authorization refusal from read_source '
         'included, is kept on that dependency and the other cells are still read. Its output carries, '
         "beside every cell's status, a compatibility view: a table in the form the binding table reader "
         'takes, made only when at least one cell was parsed, the unit is exact and known, and the context, '
         'parameter kind, basis and count carry no error. Its status is complete, partial_requires_adapter '
         '(cells withheld, listed by id) or unavailable, with named reasons (withheld_transcriptions, '
         'physical_cell_conflict, source_unavailable, unit_not_exact, unsupported_expression, '
         'unsupported_unit, no_representable_cells): its docstring says partial transcriptions must not be '
         'passed unqualified to the table route, so a caller that takes a partial table does it knowingly. '
         'Because the unit is checked first, an n.d. cell under a unit that is not exact is '
         'unsupported_unit.\n'
         'The four-cell interaction reader (read_binding_interaction_inputs) reads one number for each of '
         'four named roles (two subjects by two ligands), any of which may be null when the source lacks it, '
         'and adjusts the pattern in five ways. (1) Each role has its own unit literal, which may be a quote '
         'of text as well as of the image. (2) Meanings are known, unknown or conflicting (conflicting needs '
         'two witnesses at different places, known one and a canonical passage), and identity is made from '
         "places: a known meaning's identity is a hash of its dimension and where its canonical passage "
         'lies, so two roles agree on a meaning when they point at the same passage, whatever their labels; '
         'the identity of the physical fit is kept apart from the identity of the source cell. Unknown or '
         'conflicting meanings create no identity and never suppress a valid raw number. (3) When two roles '
         'name one cell, their readings, units, parameter kinds and known identities must all agree, or '
         'every role on it is conflicting (conflicting_source_cell); an uncertain re-reading makes them '
         'ambiguous. (4) Every candidate of a reading is parsed and kept, natively and in nM, even when the '
         'reading is ambiguous, so the alternatives are on the record; only an exact reading becomes the '
         'measurement, and an n.d. stays reported_unavailable even when the unit is unavailable too (the '
         "code's comment: literal unavailability does not become unreadability because the unit is missing). "
         '(5) It reads every source itself before the custody layer sees any: an authorization refusal (the '
         "domain's ContractError) propagates to the caller untouched, any other failure is kept on that "
         'dependency, and a roster of every source with its hash comes back; the layer is then given a '
         'function that serves what was read. When the common parameter kind is interpreted as ic50 or '
         "reported_hill_kd it assembles the calculator's operands (origin visual_transcription, or synthetic "
         'for a fixture; a role whose own parameter kind differs from the common one gets no operand, '
         "parameter_kind_mismatch) and runs the calculator's own validator on them, so a reader that "
         'disagrees with its calculator fails at once as an implementation error; when the kind is unknown '
         "or conflicting no operands are made, the status says why, and every role's reading is still "
         'returned. Nothing is replayed: whoever saves the result keeps it, because the sources are not read '
         'again.\n'
         "When a designer wants which. Take the table reader's shape where many values of one table go on to "
         'a route that reads tables, with one unit for all, and where a refused source should only take out '
         "the cells that rest on it. Take the interaction reader's shape where a few named values feed one "
         'calculation that compares them: then the numbers must be shown to be about the same thing '
         '(identity by the place of a passage, a unit per value, agreement checked when two roles share a '
         'cell), the alternatives of an unsure reading are worth keeping, and an authorization refusal is a '
         'breach the caller must see rather than one more missing cell. Take neither where the table exists '
         'as text (the binding table reader reads it from the bytes) or where a value must be measured off a '
         'drawing, such as a bar against its axis (the figure reader of the controlled response does that).\n'
         'The two kinds of evidence. Each reader exists once for each kind of evidence; the two copies do '
         "the same thing and differ only in what they import: the grammar and unit table of that kind's "
         "binding table reader and that kind's contract errors. A designer takes the copy of the kind whose "
         'sheets the numbers go to.\n'
         'The custody is reused, not rewritten. In each kind, three other readers of pictures import _Inputs '
         'from the visual table reader and add only their own roles, cells and grammar: the interaction '
         'reader (with _box, _inside, _witness_shape and the attribution label), the figure reader of the '
         "controlled response (which decodes the images itself, fills the layer's cache and takes the same "
         'shape checks), and the controlled-response reader (which refuses the whole call when a crop does '
         'not match its original or a region lies outside the image). Which failures stop a call and which '
         "are kept per dependency stays each reader's choice; the layer keeps them per dependency. The "
         'ratio-source reader keeps the same rule for its printed figure values with a custody of its own.\n'
         'Fixed numbers: none takes a decision. The accepted image formats and modes, the four coordinates '
         'of a rectangle and the unit factors are the limits of what the code decodes and converts exactly; '
         'the pillow version is recorded with each image. The table reader looks at eight bytes on each side '
         'of a count quoted from text, and the interaction reader at 96 bytes before and 24 after a selected '
         'text number, with markup tags stripped, only to see whether the selection cut a token short or '
         'left a comparator or a percent sign just outside it: reading windows of a mechanical check. A '
         'conflicting meaning needs two witnesses and a known one one, which is what the words mean.',
 'shows': 'from io import BytesIO\n'
          'from PIL import Image\n'
          'from function_library.literature.evolutionary_history_evidence_literature_binding_visual_inputs '
          'import read_binding_visual_inputs\n'
          '\n'
          'png = BytesIO()\n'
          'Image.new("L", (40, 20), 200).save(png, "PNG")\n'
          'read_source = lambda ref, representation: {"artifact_ref": "artifact-" + ref, "content": '
          'png.getvalue()}\n'
          'w = lambda region, quote: {"kind": "image", "image_id": "fig", "region": region, "quote": quote}\n'
          'mean = lambda value, region: {"value": value, "witnesses": [w(region, value)]}\n'
          'cell = lambda cell_id, printed: {"cell_id": cell_id, "image_id": "fig", "cell_region": [0, 5, 20, '
          '10],\n'
          '    "ligand": mean("drug X", [0, 5, 6, 10]),\n'
          '    "expression": {"status": "exact", "candidates": [w([8, 5, 20, 10], printed)], "fragments": '
          '[]}}\n'
          'request = {\n'
          '    "version": "binding_visual_inputs", "table_id": "t1",\n'
          '    "images": [{"image_id": "fig", "source_ref": "page1.png", "original_source_ref": "page1.png", '
          '"mapping": None}],\n'
          '    "context": {"subject": mean("protein A", [0, 0, 10, 4]), "state": mean("apo", [0, 0, 10, '
          '4]),\n'
          '                "experiment": mean("ITC", [0, 0, 10, 4])},\n'
          '    "parameter_kind": mean("ic50", [0, 0, 10, 4]), "uncertainty_basis": {"value": "unknown", '
          '"witnesses": []},\n'
          '    "unit": {"status": "exact", "candidates": [w([30, 0, 38, 4], "nM")], "fragments": []},\n'
          '    "minimum_experiment_count": None,\n'
          '    "cells": [cell("c1", "12 ± 3")],\n'
          '}\n'
          'out = read_binding_visual_inputs(request, read_source=read_source)\n'
          'assert out["compatibility"]["status"] == "complete"\n'
          'assert out["cells"][0]["parsed_measurement"] == {"value": 12.0, "relation": "eq", '
          '"reported_spread": 3.0, "unit": "nM"}\n'
          '# the same rectangle nominated again and read differently: both readings are withdrawn, and no '
          'table is made\n'
          'request["cells"].append(cell("c2", "18 ± 3"))\n'
          'out = read_binding_visual_inputs(request, read_source=read_source)\n'
          'assert [c["parse_status"] for c in out["cells"]] == ["conflicting", "conflicting"]\n'
          'assert out["compatibility"]["table"] is None and "physical_cell_conflict" in '
          'out["compatibility"]["reasons"]\n'
          '# one reading, the unit left ambiguous: the cell is kept, withheld and named\n'
          'request["cells"] = [cell("c1", "12 ± 3")]\n'
          'request["unit"] = {"status": "ambiguous", "candidates": [w([30, 0, 38, 4], "nM"), w([30, 0, 38, '
          '4], "uM")], "fragments": []}\n'
          'out = read_binding_visual_inputs(request, read_source=read_source)\n'
          'assert out["compatibility"]["withheld_cell_ids"] == ["c1"] and "unit_not_exact" in '
          'out["compatibility"]["reasons"]\n',
 'runs': 'python',
 'seen_in': (('literature/evolutionary_history_evidence_literature_binding_visual_inputs.py',
              'the plainest variant: _Inputs (the custody of images and quotes), _transcription_shape (a '
              'state agrees with its candidates), the parse of an exact cell, the physical-cell grouping and '
              'the compatibility view with its reasons'),
             ('literature/experimental_activity_evidence_literature_binding_visual_inputs.py',
              "the same code for the other kind of evidence; it differs only in importing that kind's "
              'grammar, unit table and contract errors'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_inputs.py',
              'the four-role variant: read_binding_interaction_inputs reads every source itself so an '
              'authorization refusal propagates, _resolved_meaning makes identity from the place of a '
              'passage, _measurement_result parses every candidate and keeps n.d. reported_unavailable, '
              '_joint_cells checks readings, units, kinds and identities of one cell, _operand hands the '
              'calculator its inputs'),
             ('literature/experimental_activity_evidence_literature_binding_interaction_inputs.py',
              'the same code for the other kind of evidence; only import lines differ'),
             ('literature/evolutionary_history_evidence_literature_binding_reader.py',
              'the grammar (_measurement) and unit table (_SCALES) both readers parse with, and the table '
              'route the compatibility view is made for, whose retained_visual_transcription locator is the '
              'place made here'),
             ('literature/experimental_activity_evidence_literature_binding_reader.py',
              'the same grammar and unit table for the other kind of evidence'),
             ('literature/evolutionary_history_evidence_literature_binding_calculations.py',
              "where a transcribed table's rows are used: copies of one physical cell count once and a "
              'conflict empties the arm'),
             ('literature/evolutionary_history_evidence_literature_binding_storage.py',
              'where the original image behind each transcribed row is checked before a sheet is saved'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_storage.py',
              "populate builds read_source from the Episode's store, checks the request against the form and "
              'calls the interaction reader once'),
             ('literature/evolutionary_history_evidence_literature_binding_interaction_calculations.py',
              'the roles, identity fields and relations the interaction reader fills, and the validator it '
              'runs on its operands'),
             ('literature/*_evidence_literature_controlled_response_figure_inputs.py',
              "decodes the images itself, fills the custody layer's cache and takes _box, _inside and "
              '_witness_shape'),
             ('literature/*_evidence_literature_controlled_response_inputs.py',
              'builds _Inputs from its own source function and refuses the whole call on a crop mismatch or '
              'a region out of bounds'),
             ('literature/evolutionary_history_evidence_literature_ratio_source_inputs.py',
              'the same rule for printed figure values with a custody of its own (authentication '
              'native_view_bytes_and_geometry)')),
 'leads_to': (('literature/lessons/literature_perturbation_inputs/read_perturbation_inputs/the_reader_of_a_family_reads_every_number_from_the_bytes.py',
               'the reader pattern this varies: where the number is printed text, code reads it from the '
               'bytes'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_interaction_inputs/binding_interaction_arguments_schema/not_supplied_reported_as_absent_and_partly_supplied_are_three_different_states_of_an_uncertainty.py',
               "how the interaction reader carries each piece of a number's uncertainty, and what is "
               'missing, apart'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_calculations/populate_binding_contrast/one_physical_cell_counts_once_and_a_conflict_empties_the_arm.py',
               'the one-place-one-cell rule where the sheet is calculated'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_storage/LiteratureBindingRepository/a_transcribed_table_is_accepted_only_with_its_original_image_in_custody.py',
               'what the store asks of a transcribed table before it saves it'),
              ('literature/lessons/evolutionary_history_evidence_literature_binding_reader/read_binding_parameter_table/a_table_of_binding_parameters_is_read_whole_and_rows_are_selected_only_by_exact_labels_into_two_arms.py',
               'the table route the compatibility view feeds'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_native_inputs/native_pair_reason/two_values_of_one_quantity_are_compared_only_when_the_source_states_what_makes_them_comparable.py',
               'what the calculator does with the four operands the interaction reader hands on'),
              ('literature/lessons/evolutionary_history_evidence_literature_ratio_source_inputs/read_relative_signal_source_inputs/a_printed_figure_value_is_read_from_the_episodes_own_view_by_authenticating_the_region_and_parsing_the_literal.py',
               'the same rule for printed figure values with a custody of its own'))}
