LESSON = {'topic': 'Attribution is kept apart from measurement: the footprint the one who reasons declares for a '
          'piece of evidence lives on the assessment, narrows a measured extent and never widens it, stands '
          'alone only for an inference, and is never written into the observation or taken for a measurement',
 'use_when': 'letting one measured result serve several interpretations of what it applies to, or carrying '
             'evidence from another sequence, a sibling locus or a reported experiment over to the subject '
             "being claimed, where the positions it applies to are a reasoned statement and the source's "
             'measured coordinates must stay as they were measured; and handing a footprint on to a parent '
             'or a score so that it names only real places on the original input',
 'files': ('task.py', 'credit.py'),
 'says': 'A measurement says where it was measured; an assessment says what that measurement is taken to '
         'bear on. The two are kept as two things. The positions the one who reasons attributes evidence to '
         '(target_footprint, spans on the original input) are kept on the assessment; the observation, its '
         'subjects and its measured coordinates stay unchanged. Keeping the attribution on the assessment is '
         'what lets several interpretations reuse one immutable observation without relabelling its '
         'subjects, and it is why a credit counted on attributed positions never becomes a residue map that '
         'nobody measured.\n'
         '_assessment_extent(assessment, store) reads target_footprint into the same form as a measured '
         'extent (spans for each original dimension, merged), deliberately not worked out from the '
         'observation: it is attribution already checked at the state boundary for its units, bounds, the '
         'hypothesis it covers and the assigned scope, never a source measurement. Having one form for both '
         'is what lets them be met by plain intersection.\n'
         'How the two are met depends on the basis the assessment declares (extent_basis, a required field '
         'of the assessment form, chosen by the one who writes it):\n'
         '- observed_extent, for a measurement on the subject itself: credit stands on what was measured, '
         "and a declared footprint only restricts it. In the state's _assessment_write_extent the extent is "
         "the hypothesis subjects' coverage, cut by each measured extent from _observation_extents, cut by "
         "the physical coverage of the observation's source subjects (unless it carries native operand "
         'intervals, which already keep each operand apart), and cut by the declared footprint when there is '
         'one. So a declaration can narrow an alignment and can never widen it or turn a gap into an '
         'observed residue. A measured extent that comes back empty, on an observation with no operand '
         "intervals, is stood in for by its source subjects' physical coverage; an observation whose native "
         'operand list is empty stays empty.\n'
         '- inferred_extent, for evidence carried over from elsewhere (another input, a sibling locus, an '
         'external sequence, a derived product): there is no measurement on the target to cut by, so the '
         "declared footprint is the attribution itself, taken as given and independent of the source's "
         'coordinates. An inference with no footprint is still recorded, with no extent and no credit, and a '
         'notice names the missing field (inferred_extent_requires_target_footprint).\n'
         '- context_allocation, for a nonmolecular interpretation allocated to positions: it creates no '
         'molecular measurement and no sequence mapping, and the lookup of assessments never lets it stand '
         'as native extent (it is marked unresolved, assessment_native_extent_unavailable).\n'
         'A designer facing transferred evidence makes the same split: measured where the measurement is on '
         'the thing claimed, with the declaration only narrowing it; declared where it is carried over, with '
         'the declaration standing alone and the source untouched. Which basis a piece of evidence has is '
         "the reasoning Episode's to say, in the record it writes; the arithmetic that follows is code.\n"
         'Going out: _public_footprint(store, footprint) turns a footprint into plain rows {target_ref, '
         'member_ref for a read, unit, start, end}. Its _dimension_metadata reads metadata only, never the '
         'sequence, quality, title or source artifacts, and refuses with a ValueError any dimension that is '
         'neither an original sequence input nor a read of a library, so a feature, a product or a library '
         'container is never handed on as a place on the original.\n'
         "When the geometry cannot be worked out (a ContractError or ValueError inside it), the state's "
         '_assessment_write_extent gives None, and the check of what an Episode may write falls back to the '
         "declared footprint or the hypothesis's coverage; this is the check of ownership, not of credit.\n"
         'Fixed numbers: none.\n'
         'These functions are private names of both copies of the geometry (sequence homology evidence and '
         'evolutionary history evidence, the same code), and no file of the library calls them from these '
         "copies. The library's copy of the state imports them from the older module "
         'gene_annotation_episode/evidence_geometry.py, an earlier form of this file: _assessment_extent, '
         '_intersection, _mapped_coverage and _public_footprint are the same there, but its '
         '_observation_extents also takes a structure_match as a measured interval, has no refusal of a '
         'database-building record, and refuses an unmapped operand (or an observation whose operands are '
         'all passed over) that reports no coverage fraction, where this copy takes a factor of 1.',
 'shows': 'from function_library.calculations.sequence_homology_evidence_evidence_geometry import (\n'
          '    _assessment_extent, _public_footprint)\n'
          "declared = {'extent_basis': 'inferred_extent', 'target_footprint': [\n"
          "    {'target_ref': 'input', 'unit': 'aa', 'start': 40, 'end': 80},\n"
          "    {'target_ref': 'input', 'unit': 'aa', 'start': 70, 'end': 90}]}\n"
          "assert _assessment_extent(declared) == {'input': [(40, 90)]}\n"
          "assert _assessment_extent({'extent_basis': 'inferred_extent', 'target_footprint': None}) == {}\n"
          'class Store:\n'
          "    rows = {'input': {'record_type': 'input', 'length': 120, 'unit': 'aa'},\n"
          "            'feature': {'record_type': 'feature', 'length': 30, 'unit': 'aa'}}\n"
          '    def get(self, ref): return self.rows[ref]\n'
          "assert _public_footprint(Store(), {'input': [(40, 90)]}) == [\n"
          "    {'target_ref': 'input', 'unit': 'aa', 'start': 40, 'end': 90}]\n"
          'try:\n'
          "    _public_footprint(Store(), {'feature': [(0, 10)]})\n"
          'except ValueError as refused:\n'
          "    assert 'original sequence or read subject' in str(refused)\n"
          'else:\n'
          "    raise AssertionError('a feature is never put out as a place on the original')\n",
 'runs': 'python',
 'seen_in': (('calculations/sequence_homology_evidence_evidence_geometry.py',
              '_assessment_extent: declared spans read as given, merged for each dimension; '
              '_public_footprint and _dimension_metadata: metadata only, original sequences and reads only; '
              '_observation_extents: the measured extent it is kept apart from'),
             ('calculations/evolutionary_history_evidence_evidence_geometry.py',
              "the same functions; only the domain module its ContractError comes from and the docstring's "
              'first line differ'),
             ('gene_annotation_episode/state.py',
              '_assessment_write_extent: where measured and declared meet; an inferred extent returns its '
              'footprint as declared, an observed one is the intersection of coverage, measurement, physical '
              'source and declaration; the functions it uses come from '
              'gene_annotation_episode/evidence_geometry.py'),
             ('records/sequence_homology_evidence_domain.py',
              'the assessment form: extent_basis and target_footprint, with what each basis means'),
             ('records/sequence_homology_evidence_component_assessment_dependencies.py',
              'annotation_assessments: a context_allocation never stands as native extent')),
 'leads_to': (('calculations/lessons/sequence_homology_evidence_evidence_geometry/native_regions_for_footprint/evidence_moves_between_the_original_input_and_native_positions_only_through_an_exact_recorded_path.py',
               'how the measured extent is found, and how an extent is mapped to native positions and cut by '
               'the scope'),
              ('literature/lessons/experimental_activity_evidence_literature_investigation_prompt/experimental_activity_evidence_literature_investigation_prompt/a_finding_is_a_source_bound_proposition_asked_of_one_question_and_a_commit_writes_it_as_ordered_rows.py',
               'where the reasoning Episode is asked to choose the basis and to mark a transfer as one'),
              ('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assessment_transfer/one_status_per_link_folded_into_the_one_a_contribution_carries_and_absence_is_never_invalidation.py',
               'the status an assessment takes from the positions it may speak for'),
              ('grading/lessons/contribution/correspondence_scalar/what_correspondence_contributes_to_one_proposed_annotation.py',
               'where the attributed positions are put to use: only established, strengthening links select '
               'positions, each graded row is clipped to them, and a value whose rows are all clipped away '
               'stays unknown, not zero'))}
