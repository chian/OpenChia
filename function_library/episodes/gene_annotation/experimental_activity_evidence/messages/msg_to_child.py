"""The commissions: what this episode sends each of its two children, carried from the old
``to_child_experimental_activity_evidence.py`` (``prepare_request``: ``binding.prepare_invocation`` /
``prepare_assignment`` with the parent's selection assignment, the inherited proposed annotation, the validated
scope and the required return sources) and ``to_child_published_evidence_assessment.py`` (``prepare_request``:
``binding.prepare_assignment`` of the literature binding over the model's literature assignment, the scope and the
records this episode had received), under the old names.

The task selects the child (its slot). The model fills the commission's fields here (``filled_form``) in
the child's form, and this file builds the child's assignment. The form and the names it holds are checked here with
the validity fix; nothing is checked against the child: a selection the child does not declare, an assignment its form does
not admit or a record this episode does not hold fails the run where the child is built (rule 1). The subjects the
form's scope names are names of the form: each is a subject of this episode's scope, and there is at least one (in run
71 the model named two paper references as the sub-scope, and the child's Store refused the scope). The old checks of
the expanded return schema and of the initial report are not carried.

Records (decision T5): the commission names every record the child's code reads: the records the model named, the
records of the commissioned scope's subjects and the proposed annotation (the old child received its scope's
subjects by itself), and for the literature child every record this episode holds (the old child inherited the
records its parent had received through the receipt ledger; ``reference_subset(known_refs, scope)``).

Selection: the head returns ``committed_record_refs`` under an annotation task. The literature child returns the
typed answer its one task needs: ``literature_source_lead_dispositions``."""
from episode_runtime import ChildMessage

from function_library.forms.forms_boundary_validation import ModelOutputError, parse_json_object
from function_library.model_exchange.validity_fix import filled_form, missing
from function_library.records.experimental_activity_evidence_domain import REF, REFS, obj

from ..task import OPTION_REF, REVISION_ORIGIN_VERSION, TEXT, TOOL_SELECTOR

COMMITTED = 'committed_record_refs'
LEADS = 'literature_source_lead_dispositions'
SHEET_STATE_REFS = 'sheet_state_refs'

SELECTION = obj({'version': TEXT, 'evidence_axis': OPTION_REF, 'thought_pattern': OPTION_REF,
                 'child_tool_info': {'type': 'array', 'items': TOOL_SELECTOR, 'uniqueItems': True}})
REVISION_ORIGIN = obj({'version': {'const': REVISION_ORIGIN_VERSION}, 'parent_invocation_ref': TEXT,
                       'preparation_operation_ref': TEXT})


# Strict provider output has no open object: the constraints, whose fields the contract leaves open, travel as JSON text.
CONSTRAINTS = {'type': 'string', 'minLength': 1, 'description': 'JSON encoding of one JSON object: the constraints '
                                                                'the child works under.'}


def head_assignment_schema(summary):
    properties = {'selection': SELECTION, 'evidence_refs': REFS, 'constraints': CONSTRAINTS}
    if summary['proposed_annotation_ref'] is not None:
        properties['proposed_annotation_ref'] = REF
    if summary['revision_origin'] is not None:
        properties['revision_origin'] = REVISION_ORIGIN
    return obj(properties)


VERIFIED_SOURCE_LEADS = (
    'Send this task for a claim that has no graded evidence yet. The literature child proposes searches, has them run, '
    'opens the pages of the papers they find, extracts the experiments those report and grades them on the claim. It '
    'returns its credit and the states of the subscoring sheet. It needs no experiment record, no search and no paper '
    'beforehand; it finds out whether a paper reports an experiment at all.')


def literature_task_schema():
    """The commissioned literature task and its explicit local credit unit: the one kind, ``verified_source_leads``."""
    base = {'version': {'const': 'literature_local_task'}, 'evidence_axis': {'const': 'A105'},
            'credit_unit': {'type': 'number', 'exclusiveMinimum': 0},
            'kind': {'const': 'verified_source_leads', 'description': VERIFIED_SOURCE_LEADS}}
    return obj(base)


def literature_assignment_schema():
    properties = {'version': {'const': 'literature_assignment'}, 'question_context_refs': REFS,
                  'literature_task': literature_task_schema(), 'proposed_annotation_ref': REF}
    return obj(properties)


OBJECTIVE = {'type': 'string', 'minLength': 1, 'description': 'The child episode objective.'}
SCOPE = obj({'subject_refs': REFS})


def commission_form(slot, summary):
    assignment = head_assignment_schema(summary) if slot == 'experimental_activity_evidence' \
        else literature_assignment_schema()
    return obj({'objective': OBJECTIVE, 'scope': SCOPE, 'assignment': assignment})


COMMISSION_INSTRUCTIONS = {
    'experimental_activity_evidence': (
        'Fill the commission of a narrower A105 experimental-activity investigation over a sub-scope of this scope with '
        "its own selection (the evidence axis, a thought pattern and tools). Name every record it needs in "
        "evidence_refs: the records of the sub-scope's subjects and the evidence. Choose its constraints (a JSON "
        "object as text) from the constraints you hold. Copy both result.selection and revision_origin of a process_revise result "
        "into the assignment to identify it as an alternative approach."),
    'literature': 'Fill the commission of an A105 published-evidence assessment of one proposed annotation. Name the '
                  'question context it starts from.',
}
NAMED_REFS = {'experimental_activity_evidence': ('evidence_refs', 'proposed_annotation_ref'),
              'literature': ('question_context_refs', 'proposed_annotation_ref')}


def commission_context(summary):
    return {key: summary[key] for key in ('scope', 'proposed_annotation_ref', 'constraints',
                                          'revision_origin', 'selection', 'held_record_refs', 'working_state',
                                          'own_outcomes', 'last_local_outcome', 'child_returns')}


def commission(slot, summary):
    """The commission of the child ``slot``: the model fills the child's form; an answer that cannot be made into a
    commission is asked again with the validity fix."""
    def problems(answer):
        invalid = []
        subjects = answer['scope']['subject_refs']
        if not subjects:
            invalid.append({'at': ['scope', 'subject_refs'], 'rule': 'names_at_least_one_subject_of_this_scope',
                            'choose_from': sorted(summary['scope']['subject_refs'])})
        for index, reference in enumerate(subjects):
            if reference not in summary['scope']['subject_refs']:
                invalid.append(missing(['scope', 'subject_refs', str(index)], reference,
                                       summary['scope']['subject_refs']))
        if slot == 'experimental_activity_evidence':
            try:
                parse_json_object(answer['assignment']['constraints'])
            except ModelOutputError:
                invalid.append({'at': ['assignment', 'constraints'], 'rule': 'json_object_text'})
        for field in NAMED_REFS[slot]:
            named = answer['assignment'].get(field, [])
            for index, reference in enumerate(named if isinstance(named, list) else [named]):
                if reference not in summary['held_record_refs']:
                    invalid.append(missing(['assignment', field, str(index)], reference, summary['held_record_refs']))
        return invalid

    return filled_form('message_to_child', COMMISSION_INSTRUCTIONS[slot], commission_context(summary),
                       commission_form(slot, summary), problems)


def head_message(arguments, summary):
    given, scope = arguments['assignment'], arguments['scope']
    proposed = given.get('proposed_annotation_ref', summary['proposed_annotation_ref'])
    assignment = {**given, 'constraints': parse_json_object(given['constraints']),
                  'context': {'evidence_task': summary['evidence_task']}, 'scope': scope,
                  SHEET_STATE_REFS: list(summary['sheet_state_refs']),
                  'evidence_refs': list(dict.fromkeys([*given['evidence_refs'], *scope['subject_refs'],
                                                       *([proposed] if proposed is not None else [])]))}
    if proposed is not None:
        assignment['proposed_annotation_ref'] = proposed
    selection = [SHEET_STATE_REFS]   # the child's persisted sheet states: the next run starts from them
    if summary['proposed_annotation_ref'] is not None:
        selection.append(COMMITTED)
    return ChildMessage(objective=arguments['objective'],
                        message={'objective': arguments['objective'], 'scope': scope},
                        assignment=assignment, selection=tuple(selection))


def literature_message(arguments, summary):
    given = arguments['assignment']
    # the child's persisted sheet states (the next run starts from them) and the lead dispositions of the one task
    selection = [SHEET_STATE_REFS, LEADS]
    assignment = {**given, 'scope': arguments['scope'], SHEET_STATE_REFS: list(summary['sheet_state_refs']),
                  'received_record_refs': list(summary['held_record_refs'])}
    return ChildMessage(objective=arguments['objective'],
                        message={'objective': arguments['objective'], 'scope': arguments['scope']},
                        assignment=assignment, selection=tuple(selection))

def msg_to_child(slot, arguments, summary):
    if slot == 'experimental_activity_evidence':
        return head_message(commission(slot, summary), summary)
    if slot == 'literature':
        return literature_message(commission(slot, summary), summary)
    raise LookupError('no_such_child_slot:' + slot)
