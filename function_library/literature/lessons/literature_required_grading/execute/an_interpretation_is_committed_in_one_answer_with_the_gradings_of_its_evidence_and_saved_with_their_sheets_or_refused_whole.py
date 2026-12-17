LESSON = {'topic': 'An interpretation of evidence is committed in one answer together with the gradings of that '
          'evidence, saved with their subscoring sheets in one transaction, and refused whole unless every '
          'record that needs a sheet is matched by a grading; the only way to leave grading out is a '
          'finding, grounded in the examined spans of the source, that nothing applicable was there',
 'use_when': 'a model commits what it concludes from evidence it has read (observations, assessments, a '
             'conclusion about the answer) and the work earns only through graded sheets, so a conclusion '
             'must never exist, or count, without the sheet that grades its evidence; the records being '
             'graded get their real references only when they are saved, so the model cannot name them yet; '
             'deciding what may stand without a grading (a finding that the material held nothing '
             'applicable) and what may not (a failure to read, a missing measurement)',
 'files': ('task.py', 'credit.py'),
 'with': ('action_schema',),
 'seen_in': (('literature/literature_required_grading.py',
              'action_schema: the one form of the answer; execute: the save, the order of its refusals, the '
              'one transaction and the coverage test; _requires_sheet and _matches_grading: which records '
              'need a sheet and how a record is linked to a grading by the identities it already holds'),
             ('literature/literature_reasoning.py',
              "reason: the unit the model's answer runs as, which wraps execute (and, when the commission "
              'asks for a source lead, validates the lead inside the same transaction); reason_schema: the '
              'same form without its kind, since the tool is the kind; REASON_DESCRIPTION: the text the '
              'model is shown for the form; empty_commit: the test of a commit that holds every section its '
              'schema requires, none the schema does not name, and no row in any, taken where an answer that '
              'commits nothing must be told apart from one that holds rows'),
             ('literature/experimental_activity_evidence_literature_assay_inputs.py',
              '_witness_schema and _Sources.witness: the model gives a position in a source, and the quote '
              "is read by the host from the source's own bytes; materialize_text_witness_inputs does the "
              "same for text positions inside a grader's arguments"),
             ('literature/literature_task_credit.py',
              '_resolve: the same alias rule, used for a source lead, so a lead may name a record committed '
              'in the same answer by its alias'),
             ('literature/literature_task_answers.py',
              'the counting side: a grading sheet an Episode saved itself counts as an answer to a listed '
              'experiment only when a current assessment it holds matches it (the same _matches_grading); a '
              'sheet a child returned counts as it stands, since the child saved it with the interpretation '
              'it grades'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'reason is offered as a tool that takes no arguments when it is chosen; the model fills the '
              'form afterwards, in credit.py'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grade_reasoning: the model fills the whole form (every property required, no source lead, no '
              'assigned page) and the unit is committed through reason; credit() counts the rise of the '
              'strongest evidence on the sheets held and max_potential gives reason 0, so a write-up earns '
              'nothing of itself')),
 'says': 'The point. When a model interprets evidence, make its one answer carry both the interpretation and '
         'the grading of that evidence, and save the two in one store transaction: an interpretation then '
         'never exists without the sheet that grades it, and credit, which reads only saved sheets, never '
         'sees one before the other. The module says what this boundary is and is not: it admits no '
         'completed scientific interpretation without its purpose-specific sheet; it does not choose a '
         'grader, does not decide applicability, and does not change how credit is counted. The model '
         'chooses what goes in; whether the grading happens is not a choice.\n'
         "The form (action_schema). One answer: kind 'reason', the commit (the Episode's own commit schema; "
         'where an assessment of that schema has an investigation_finding it is made required), and '
         "evidence_processing, which is one of two shapes. 'graded': at least one grading, each an object "
         'whose single field is the JSON text of the exact argument object of an existing grader, with that '
         "grader's whole argument schema written into the field's description, so the model sees what the "
         "host will validate. 'no_applicable_evidence': at least one examined position in a source and a "
         'non-empty reason. The description says evidence_processing is required whenever examined evidence '
         'is interpreted and may be omitted only for metadata preparation that holds no result, assay, '
         'observation, assessment, account or conclusion; that a no-applicable answer holds no assessment or '
         'conclusion; and that missing grading inputs and failed access are not absence of evidence.\n'
         'Names for what is not yet saved. The records the gradings point at get references only when they '
         "are saved, so the model writes '@alias' in a reference position (a key 'ref' or 'dependencies', or "
         'one ending in _ref or _refs) and the host replaces each alias by the saved reference after the '
         'commit; an alias nobody committed is refused. A source lead in the same answer is resolved by the '
         'same rule. Likewise the model gives a position in a source and never a quotation to be trusted: '
         "the host reads the bytes. This is the pattern wherever one function's input is another's output "
         'inside one answer.\n'
         'The save (execute), in order. Before anything is written: the answer must fit the form; a commit '
         'holding scientific records (observations, assessments, annotation updates, interpretation '
         'accounts) or original results (a source subject of type literature_result or assay) with no '
         'evidence_processing is refused; a no-applicable answer that also holds assessments, annotation '
         'updates or accounts is refused; and any assessment without a typed investigation_finding is '
         'refused, whatever the commit schema says; the refusal tells the model that the finding stays a '
         'record of this Episode and that the parent receives the features code reads from the saved sheet, '
         'never the finding itself. Then, inside one transaction: the examined spans of a no-applicable '
         'answer are read from the source; the commit is made, and if it is not completed or partial it is '
         'returned as it is; a no-applicable answer may keep raw observations and original results only when '
         'each is anchored inside an examined span; for a graded answer, each grading is parsed, its aliases '
         "resolved, its text positions read from the source, validated against the grader's schema, and its "
         'sheet populated (a grading whose sheet is not saved is refused). Last, coverage: every record of '
         'the commit that needs a sheet must be matched by at least one grading, or the whole answer is '
         'refused naming the ungraded references. A refusal inside the transaction rolls back everything it '
         'wrote.\n'
         'What needs a sheet, and how a record is matched. An observation, an assessment, an annotation, an '
         'interpretation account, and a reference to an original result or an assay need one; descriptive '
         'metadata are context and need none. A record is matched to a grading by identities it already '
         "holds, with no second list of links from the model (the code's own words): an annotation or "
         "account when each of its interpretations is about the grader's assertion and all its assessments "
         "match; an assessment when it is about the grader's assertion and its observation matches; a "
         "reference when it is the grader's experiment, or a literature result anchored inside the anchor of "
         'a matching observation, in the same source, that names both it and the experiment; an observation '
         'when its source is one the grading reads and it links the experiment or shares its anchor.\n'
         'What comes back. On success, the references of the commit and of every sheet, with the evidence '
         "processing done. On a refusal, the same shape as any outcome: status 'invalid' when it was refused "
         "before anything was written, which is before the store transaction is entered, 'failed' when "
         'inside it (reading the examined spans included), and feedback naming the category, the code, the '
         "field and any detail, with the commit's own errors and conflicts, so the model can repair the "
         "answer on a later go. reason returns this as the unit's outcome; a refused source lead in the same "
         "answer comes back as 'invalid' with category source_lead, and nothing of the unit is kept.\n"
         'The one way out, and why it is narrow. Only a finding that the examined material holds no '
         'applicable experiment or result may stand ungraded, and only when it names the spans examined, '
         'read from the source: missing measurements, controls, uncertainty or links of identity are graded '
         'as partial or unresolved, and a failure to obtain or read a source is not absence of evidence (the '
         'form tells the model to keep missing or null scientific operands as they are).\n'
         'When this is the design, and when the other. Commit the grading with the interpretation when one '
         'step holds everything the grader reads, as a reasoning unit does over records it already holds. '
         'Where one experiment is spread over records that several children gather, no single step can grade '
         'it: there the records are kept unchanged and graded by code in the parent on the next go, the '
         'other route to a sheet in the same system.\n'
         'Fixed numbers: none. The minimum of one grading or one examined span belongs to the form.',
 'shows': 'from function_library.literature.literature_required_grading import action_schema, _resolve\n'
          '\n'
          "commit = {'type': 'object', 'properties': {'assessments': {'type': 'array', 'items': {'type': "
          "'object', 'properties': {'investigation_finding': {'type': 'object'}}, 'required': []}}}}\n"
          "form = action_schema(commit, {'type': 'object'})\n"
          "assert form['required'] == ['kind', 'commit'] and 'evidence_processing' in form['properties']\n"
          "assert form['properties']['commit']['properties']['assessments']['items']['required'] == "
          "['investigation_finding']\n"
          "shapes = form['properties']['evidence_processing']['anyOf']\n"
          "assert [sorted(shape['properties']) for shape in shapes] == [['gradings', 'kind'], ['examined', "
          "'kind', 'reason']]\n"
          "grading = {'assertion_ref': '@claim', 'observation_refs': ['@seen'], 'note': '@seen'}\n"
          "print(_resolve(grading, {'claim': 'hypothesis_1', 'seen': 'observation_7'}))\n",
 'runs': 'python',
 'leads_to': (('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'why grading is joined to the step that brings the result, and where it goes instead when the '
               'result comes from several children'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'what the subscoring sheets saved here go on to: the three steps of code from a raw result to '
               'a score, a grader that states facts, a sheet per kind that judges them on one scale, and a '
               'scoring sheet in which a kind not measured erases nothing'),
              ('literature/lessons/literature_reasoning/relevant_lead_sources/a_lead_and_a_screening_are_no_evidence_tied_to_the_source_by_code_when_made_and_read_back_from_the_record_when_counted.py',
               "how a source lead carried in the same answer is checked against the source's own bytes "
               'inside the same transaction, and how the examined spans of a no-applicable answer are '
               'counted as a screening'),
              ('literature/lessons/literature_perturbation_assessments/current_assessments/a_judgement_of_one_experiment_rides_inside_the_sheet_it_was_made_with_and_only_the_current_head_of_its_revisions_counts.py',
               "the same coupling where the judgement is one field of the sheet's own request: an assessment "
               'saved inside its sheet, with revisions'),
              ('literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py',
               'how the sheets saved here are counted as answers of a commissioned task, a sheet the Episode '
               'saved itself only when an assessment it holds matches it'),
              ('literature/lessons/experimental_activity_evidence_literature_contract_error/ExperimentalContractError/a_refusal_names_its_code_and_its_field_and_goes_back_as_feedback_never_as_a_grade.py',
               'how a refusal names its code and field so that the form can be repaired'))}
