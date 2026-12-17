LESSON = {'topic': 'What sequence correspondence contributes to one proposed annotation: a record bound to what it is '
          'about, where not measured stays unknown, a measured zero stays neutral, and evidence not shown to '
          'apply counts neither way',
 'use_when': 'carrying an evidence value upward for one claim when evidence of several kinds is combined; '
             "keeping apart 'not measured', 'measured and found nothing' and 'measured against'; a "
             'similarity measure that can support a claim but never refute it; withholding a value whose '
             'link from the source to the target is not shown, while keeping the numbers it was made from; '
             'keeping competing proposed annotations and their subjects apart so their evidence is never '
             'merged',
 'files': ('credit.py',),
 'with': ('bind_contribution', 'require_attribution'),
 'says': 'What correspondence contributes to one proposed annotation is a record, not a bare number: the 0 '
         'to 1 correspondence index read only from the evidence assessed for that annotation, with a status '
         'and a direction that keep three cases apart, bound to the annotation, the subject, the scope and '
         'the transfer it is about, and carrying its formula, its native inputs, its missing inputs and the '
         "interpretation 'defined_root_index; not_a_function_probability' (the indices are 'explicit "
         "conventions, not calibrated probabilities').\n"
         '\n'
         'The three cases. correspondence_scalar(value, measured=) with measured True keeps the value as it '
         "is: status 'available', direction 'support' above 0 and 'measured_neutral' at 0. With measured "
         "False the value is None, status 'unavailable', direction 'unknown', and the missing input "
         "'no_received_native_measurement' is named; the number given is still kept in native_inputs. The "
         "direction 'opposition' never occurs here, since this evidence can only support and its values are "
         'held to 0 to 1. Why: an experiment against a claim is information, while missing homology '
         'information is not evidence against the claim; a completed zero correspondence is a datum and '
         'stays measured neutral. The signed root this record was made for multiplies the supporting and the '
         'opposing contributions separately and subtracts, so an unknown is neutral in both and a measured '
         'zero is kept as a datum.\n'
         '\n'
         'Evidence not shown to apply. require_attribution(scalar, missing=) gives back an unchanged copy '
         "when missing is empty; otherwise the copy's value becomes None, its status 'unavailable' and its "
         "direction 'unknown', with the same formula and native inputs (the measured value stays readable "
         "there) and each reason added once. 'Unresolved source-to-target application cannot support or "
         "refute the target': a value about another molecule is withheld, not set to zero, since a zero "
         "would be a measurement. The document of the signed root says it for every axis: 'Source-to-target "
         'applicability must hold for both supporting and opposing evidence. An experiment on an unrelated '
         "molecule cannot refute the target.'\n"
         '\n'
         'Bound to what it is about. bind_contribution(scalar, annotation=, subject=, scope=, transfer=, '
         "source_refs=) adds 'proposed_annotation_ref' (the annotation's id), 'subject_ref', 'scope' and "
         "'transfer' (made plain JSON-like values by the communication form's plain) and 'source_refs'; it "
         "takes what the caller declares and checks nothing ('without inferring it'). Why: each subject of "
         'each proposed annotation has its own score, competing annotations are compared and never combined '
         'into one value, and the transfer status is separate from whether the value is available (an '
         'established link can still have missing numerical inputs), so a value is never read without the '
         'annotation, subject and scope it belongs to.\n'
         '\n'
         'The path, NativeCorrespondenceScoring.annotation_contribution (grading/native_correspondence.py). '
         '(1) _annotation_measurements takes the received assessments that link observations to the '
         'annotation (annotation_assessments) and keeps as links those whose observation is a received tool '
         "observation of BLAST or HMMER; only links whose transfer is 'established' and whose relation is "
         "'strengthens' select positions, the regions of each observation merged. (2) If none is selected "
         "the record is unavailable, formula 'received_current_axis_result_required', with the reason "
         "'no_received_applicable_supporting_assessment' (no link) or "
         "'assessed_observation_has_no_received_applicable_supporting_measurement' (links, none established "
         'and strengthening). (3) Otherwise read_details reads narrowly: only the selected observations, '
         'each row clipped to the positions its assessment covers (a row with nothing left is dropped; the '
         "unclipped positions are kept as 'native_target_intervals'), and the recorded searches are not "
         "read. 'measured' is whether any row reached the target (its profile is not empty): a row clipped "
         'away entirely leaves the value unknown, while rows that reach the target but leave a required '
         'region uncovered give a measured zero. The same narrow reading is taken by read_details when its '
         'assignment names a received proposed annotation. (4) require_attribution is applied when the '
         "target's sheet says 'unresolved_attribution'; read_details gives no such status, so in this copy "
         'applicability is carried by the selection in step 1 (a link that is not established selects '
         'nothing) and that call never withholds. (5) bind_contribution binds it, with assessment_transfer '
         "over the links ('established' when any link is) and the sources of the links; each detail row "
         'names the assessments behind it.\n'
         '\n'
         'The variation for evidence that can oppose. literature/literature_assay_contribution.py and '
         'literature/literature_annotation_scalar.py are the same record for the experimental activity axis: '
         "its values run from -1 to 1, so an experiment against the claim is 'opposition'; they have no "
         'correspondence_scalar (their value is made from an overall total); bind_contribution takes plain '
         "from that evidence's own module; and the annotation_contribution that calls the first of them "
         '(literature/evolutionary_history_evidence_literature_aggregation_storage.py) applies '
         "require_attribution with the transfer's missing inputs whenever there is one current result, "
         'including when the received result does not cover the requested scope. A designer takes this '
         'unsigned form when the evidence can only support (a match found is support, no match is not '
         'refutation) and the signed form when a measurement can count against the claim.\n'
         '\n'
         'Fixed numbers: 0 and 1, the range of the correspondence index; a value outside it, or one that is '
         'not a finite int or float (a bool is not a number here), raises ValueError '
         "'root_scalar_invalid_native_number' and is never clipped; measured that is not a bool raises "
         "'root_scalar_unsigned_correspondence_required'. No decision of an Episode turns on them.",
 'seen_in': (('grading/contribution.py',
              'correspondence_scalar keeps unknown and measured zero apart in 0 to 1; require_attribution '
              'withholds a value and keeps its inputs; bind_contribution names the annotation, subject, '
              'scope, transfer and sources'),
             ('grading/native_correspondence.py',
              'annotation_contribution builds the record in order; _annotation_measurements selects only '
              'established, strengthening assessments; read_details with evidence_regions clips each row to '
              'the assessed positions and skips the recorded searches'),
             ('records/sequence_homology_evidence_component_assessment_dependencies.py',
              'annotation_assessments gives the links; assessment_transfer sums their status without turning '
              'absence into invalidation; assigned_annotation gives the annotation an assignment names'),
             ('calculations/sequence_homology_evidence_evidence_geometry.py',
              "_merge joins an observation's assessed regions and _intersection clips a row to them"),
             ('forms/sequence_homology_evidence_communication.py',
              'plain, which turns the bound scope and transfer into JSON-like values'),
             ('literature/literature_assay_contribution.py',
              "the signed variant: -1 to 1, opposition, its own form's plain"),
             ('literature/literature_annotation_scalar.py',
              'the same signed variant, read by the other kind of literature evidence'),
             ('literature/evolutionary_history_evidence_literature_aggregation_storage.py',
              'annotation_contribution of the signed variant: require_attribution applied with the '
              "transfer's missing inputs, then bind_contribution")),
 'shows': 'from function_library.grading.contribution import bind_contribution, correspondence_scalar, '
          'require_attribution\n'
          '\n'
          'found = correspondence_scalar(0.62, measured=True)\n'
          "assert (found['value'], found['status'], found['direction']) == (0.62, 'available', 'support')\n"
          "assert correspondence_scalar(0.0, measured=True)['direction'] == 'measured_neutral'\n"
          'unknown = correspondence_scalar(0.4, measured=False)\n'
          "assert (unknown['value'], unknown['direction']) == (None, 'unknown')\n"
          "assert unknown['missing_inputs'] == ['no_received_native_measurement'] and "
          "unknown['native_inputs']['value'] == 0.4\n"
          'assert require_attribution(found, missing=[]) == found\n'
          "withheld = require_attribution(found, missing=['unresolved_native_attribution'])\n"
          "assert (withheld['value'], withheld['direction']) == (None, 'unknown') and "
          "withheld['native_inputs']['value'] == 0.62\n"
          "record = bind_contribution(found, annotation={'id': 'annotation-1'}, subject='protein-1',\n"
          "                           scope={'subject_refs': ('protein-1',)}, transfer={'status': "
          "'established'},\n"
          "                           source_refs=('source-1',))\n"
          "assert record['proposed_annotation_ref'] == 'annotation-1' and record['scope'] == "
          "{'subject_refs': ['protein-1']}\n"
          'try:\n'
          '    correspondence_scalar(-0.1, measured=True)\n'
          "    raise AssertionError('a negative correspondence was accepted')\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'root_scalar_invalid_native_number'\n",
 'runs': 'python',
 'leads_to': (('grading/lessons/scoring/compile_native_sheet/every_tools_comparisons_on_one_scale_of_target_positions.py',
               'how the correspondence index that goes into this record is made: best per position, mean '
               'over the tools, geometric mean over the regions'),
              ('literature/lessons/literature_axis_output/axis_output/one_bounded_signed_score_for_a_candidate_with_unknown_kept_apart_from_zero_and_its_credit_read_apart.py',
               'the signed form, for evidence that can count against the claim, and when a designer takes it '
               'instead'),
              ('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assessment_transfer/one_status_per_link_folded_into_the_one_a_contribution_carries_and_absence_is_never_invalidation.py',
               'the transfer status the record is bound to: one status per link, folded so that what could '
               'not be shown never counts as evidence against'))}
