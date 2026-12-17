LESSON = {'topic': "Evidence moves between the original input and a derived sequence's own positions only through an "
          'exact recorded path: a footprint on the input maps to whole native symbols or to nothing, a '
          "measurement's own interval maps to the input or stays a fraction labelled as one, and what an "
          "assessment may speak for is its mapped extent cut by the Episode's scope",
 'use_when': 'crediting or scoring a claim about a derived sequence (a translated product, a feature, a '
             'reverse-strand or spliced piece) from evidence placed on the original input, or crediting a '
             'measurement for the positions it covers, when coordinates come in two units (letters of the '
             'input, symbols of the derived sequence), some evidence has an exact path back and some only an '
             'aggregate coverage, and an Episode given part of the input must be credited for that part only',
 'files': ('credit.py',),
 'says': 'Two kinds of coordinates are kept apart and never read as each other: places on the original input '
         '(letters of a sequence; for a read, the library and the member together, so equal local '
         "coordinates on two reads are never added), and a derived subject's own positions (an amino acid is "
         "not a nucleotide). The only way between them is the subject's recorded mapping: an ordered path of "
         'parts, each naming the original it was taken from, its unit, start, end and strand, with '
         'units_per_symbol (3 for a protein read from codons). Where there is no exact path, nothing is '
         'worked out from lengths: the code gives no positions, or keeps a declared fraction that is '
         'labelled as a fraction. Physical coordinates and the footprints credit is counted on stay '
         'separate.\n'
         'From the input to the native subject: native_regions_for_footprint(store, subject_ref, footprint). '
         'Without an exact mapping (store.has_exact_mapping false) it returns []. Otherwise it walks the '
         'path in order; for each part, every footprint span on the same original (same target, same member '
         "for a read, same unit) is cut to the part and placed on the subject's own line, counted from the "
         "part's start on '+' and from its end on '-', plus what the parts before it took. The cuts are "
         'merged first and only then divided by the scale, start rounded up and end rounded down: a symbol '
         'counts only when the footprint covers all of it, and a codon split between two parts of a compound '
         'path still counts whole, because merging comes before dividing. It returns sorted, merged, '
         'half-open [start, end] pairs of whole symbols.\n'
         "Cut by the scope: native_subject_regions(store, scope, subjects) maps the scope's own footprint "
         '(store.scope_coverage) to each named subject the same way and returns {subject: regions} for the '
         'subjects that have positions inside the scope; a subject with none is left out, not given an empty '
         'entry. The subjects must be named and unique (a string, bytes, a mapping, an empty or repeated '
         'list is refused with explicit_unique_native_subjects_required). The lookup of assessments '
         '(records/..._component_assessment_dependencies.annotation_assessments) meets the two: the native '
         "regions of the assessment's written extent, cut with _intersection by the scope's regions on the "
         'subject. An otherwise established assessment with no positions left becomes unresolved '
         '(assessment_native_extent_unavailable): nothing is credited outside the scope or on an unmapped '
         'subject. The scope bounds what is credited and what an Episode may write, and is no ban on '
         "reading: the input and the sources' context stay readable across the whole problem. The scoring of "
         "native correspondence takes the scope's regions for the named subjects from native_subject_regions "
         "(for no named subjects it takes, for each of the scope's subjects, the scope's own segments on it, "
         'or the whole subject when the scope lists none) and merges the regions of the rows it keeps with '
         '_merge. Keeping every region list in one form (sorted, merged, half-open, no empty span) is what '
         'lets regions from several assessments be merged and cut by one another with no special case.\n'
         'From a measurement to the input: _observation_extent gives three things, a footprint on the '
         'original input for each dimension, a factor that scales the evidence, and details whose '
         'extent_mode says how the extent was known, so a reader of the result can tell a measured extent '
         'from a proxy. An observation that is not an alignment, profile match or comparison takes its '
         "subjects' footprint at factor 1 (subject_footprint). For those three kinds, in the code's order: a "
         "tool's own alignment, profile match or comparison of one subject that reports query_start and "
         'query_end, where the subject has an exact mapping and a footprint on the input, is mapped through '
         'store.map_segments at factor 1 (native_input_query_interval for the input itself, '
         'native_query_interval_mapped_to_original_input for something derived from it); its reported '
         'query_coverage is kept in the details and not applied again, since the exact interval already says '
         'what it covers. An original input with no map uses the interval as it is, checked to lie inside '
         "the input. Otherwise, a reported query_coverage (between 0 and 1) scales the subject's whole "
         'footprint (fractional_query_coverage_without_residue_map): an older product with only an aggregate '
         'footprint has no residue map, so its fraction scales the evidence rather than inventing '
         'coordinates. With no fraction, the whole footprint at factor 1 '
         "(subject_footprint_no_native_interval). Only a tool's own observation may supply a start and end "
         "that are mapped: a reported external experiment's query numbers are never reused as positions of "
         'the input.\n'
         'Several operands: when a tool observation lists operand_intervals, _observation_extents maps each '
         "operand through its own subject's map, so an external query cannot turn the whole reference input "
         "into alignment coverage. An operand whose subject occupies none of the caller's input, or whose "
         'exact map gives nothing, is passed over and its numbers are not relabelled. An operand on an '
         'original input without an exact map keeps its interval at factor 1; one on anything else takes its '
         'own coverage fraction (query_coverage for the query, target_coverage for the other roles; 1 when '
         'none is reported) and never rescales an exactly mapped operand. When every operand is passed over, '
         "one extent comes back with an empty footprint, the observation's query_coverage as the factor (1 "
         'when none), mode source_subject_operand_intervals, and unmeasured_native_target_refs naming the '
         'original dimensions its subjects and source subjects occupy.\n'
         'What it refuses, as it is: a measured value that is only a bound cannot supply an extent '
         '(bounded_measurement_cannot_supply_exact_extent, with where it stood); a measurement reported more '
         'than once or not at all counts as not reported; an observation carrying a native database-building '
         'record is refused (native_blast_standard_database_original_publication_required, '
         'native_blast_database_original_publication_required). The module assigns no applicability, grade '
         'or weight: it is plain arithmetic on positions that anyone can repeat, and the grading that uses '
         'it lives elsewhere.\n'
         'Fixed numbers: factor 1 for an exactly mapped or input interval, the bound of 1 on a coverage '
         "fraction, and 'aa' as the details' unit label when three original units make one symbol. The scale "
         "is the mapping's own units_per_symbol and the rounding is the rule that only whole symbols are "
         'native positions. None of them takes a decision from an Episode; they are the arithmetic of the '
         'extent.\n'
         'The two copies (sequence homology evidence, evolutionary history evidence) are the same code; each '
         "imports ContractError from its own evidence's domain module, so its refusals are that module's "
         "errors, and its docstring names its own investigation. Each is imported by its own evidence's "
         'annotation_assessments, so one geometry is bound to each kind of evidence; the native '
         'correspondence scoring calls the sequence homology lookup and geometry.',
 'shows': 'from function_library.calculations.sequence_homology_evidence_evidence_geometry import (\n'
          '    native_regions_for_footprint, native_subject_regions, _observation_extent)\n'
          'class Store:\n'
          "    def __init__(self, strand='+', exact=True): self.strand, self.exact = strand, exact\n"
          '    def has_exact_mapping(self, ref): return self.exact\n'
          '    def sequence_mapping(self, ref):\n'
          "        return {'version': 1, 'units_per_symbol': 3, 'path': [{'subject_ref': 'dna', 'start': 0, "
          "'end': 12,\n"
          "                'unit': 'nt', 'strand': self.strand}]}\n"
          "    def get(self, ref): return {'id': ref, 'record_type': 'product'}\n"
          "    def coverage(self, ref): return [{'target_ref': 'dna', 'start': 0, 'end': 12}]\n"
          "    def map_segments(self, ref, segments): return [{'target_ref': 'dna', 'start': 3, 'end': 9}]\n"
          "    def scope_coverage(self, scope): return [{'target_ref': 'dna', 'unit': 'nt', 'start': 0, "
          "'end': 6}]\n"
          "span = lambda a, b: {'target_ref': 'dna', 'unit': 'nt', 'start': a, 'end': b}\n"
          "assert native_regions_for_footprint(Store('+'), 'protein', [span(3, 9)]) == [[1, 3]]\n"
          "assert native_regions_for_footprint(Store('-'), 'protein', [span(0, 6)]) == [[2, 4]]\n"
          "assert native_regions_for_footprint(Store('+'), 'protein', [span(4, 9)]) == [[2, 3]]\n"
          "assert native_regions_for_footprint(Store('+'), 'protein', [span(4, 5)]) == []\n"
          "assert native_regions_for_footprint(Store(exact=False), 'protein', [span(0, 12)]) == []\n"
          "assert native_subject_regions(Store('+'), {}, ['protein']) == {'protein': [[0, 2]]}\n"
          "assert native_subject_regions(Store(exact=False), {}, ['protein']) == {}\n"
          "number = lambda name, value: {'name': name, 'value': {'type': 'number', 'value': value}}\n"
          "measured = {'id': 'o1', 'kind': 'alignment', 'origin': 'tool', 'subject_refs': ['protein'],\n"
          "            'measurements': [number('query_start', 1), number('query_end', 3), "
          "number('query_coverage', 0.5)]}\n"
          'footprint, factor, details = _observation_extent(Store(), measured)\n'
          "assert (footprint, factor, details['extent_mode']) == (\n"
          "    {'dna': [(3, 9)]}, 1., 'native_query_interval_mapped_to_original_input')\n"
          'footprint, factor, details = _observation_extent(Store(exact=False), measured)\n'
          "assert (footprint, factor, details['extent_mode']) == (\n"
          "    {'dna': [(0, 12)]}, 0.5, 'fractional_query_coverage_without_residue_map')\n",
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_evidence_geometry.py',
              'native_regions_for_footprint: the path walk, the strand, the merge before the division by the '
              'scale; native_subject_regions and _merge, _intersection: the scope cut and the one form of '
              "regions; _observation_extent and _observation_extents: a measurement's own interval mapped "
              'exactly, or a labelled fraction, each operand on its own; _metric: a bound refused'),
             ('calculations/evolutionary_history_evidence_evidence_geometry.py',
              "the same code; only the domain module its ContractError comes from and the docstring's first "
              'line differ'),
             ('records/sequence_homology_evidence_component_assessment_dependencies.py',
              "annotation_assessments: an assessment's written extent mapped to native regions and cut by "
              "the scope's; no positions left makes it unresolved (assessment_native_extent_unavailable)"),
             ('records/evolutionary_history_evidence_component_assessment_dependencies.py',
              'the same lookup bound to the evolutionary history copy of the geometry'),
             ('grading/native_correspondence.py',
              "read_details takes the scope's regions for the named subjects from native_subject_regions; "
              '_annotation_measurements merges the regions of the rows it keeps with _merge')),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_evidence_geometry/native_regions_for_footprint/an_assessments_declared_footprint_is_attribution_kept_apart_from_the_measured_extent.py',
               'the extent an assessment declares, kept apart from the measured extent found here'),
              ('readers/lessons/sequence_mapping/map_interval/a_derived_sequence_maps_back_to_its_sources_through_the_path_its_making_reported.py',
               'where the exact path this walks is recorded, and the other direction, from native positions '
               'to the input'),
              ('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assessment_transfer/one_status_per_link_folded_into_the_one_a_contribution_carries_and_absence_is_never_invalidation.py',
               'the status each link takes from the positions found here'),
              ('grading/lessons/scoring/compile_native_sheet/every_tools_comparisons_on_one_scale_of_target_positions.py',
               "how the scope's regions are used to say how much of a target is covered"))}
