"""The commission: what this episode sends its one child, the strategy: the assigned question's context, the one task,
the proposed annotation, the persisted sheet states, the articles already examined, the scope and the records. The
strategy is handed no search and no source: it writes its own searches (nano-graphrag's run hands a strategy its
objective).

The parent states what the child takes in its own text and schema (``task.py``) and builds the child's assignment
here. Nothing is checked against the child: a selection the child does not declare, an assignment its form does not
admit or a record this episode does not hold fails the run where the child is built (rule 1).

Selection (rule 5): what the one task needs back: the persisted sheet states (the next run starts from them), the
articles its pages examined (the next run's searches do not offer them again) and
``literature_source_lead_dispositions``.

Records (decision T5): the commission names every record this episode holds (its passed records and what it produced
or was returned)."""
from episode_runtime import ChildMessage

from function_library.model_exchange.validity_fix import filled_form
from function_library.records.experimental_activity_evidence_domain import obj

LEADS = 'literature_source_lead_dispositions'
SHEET_STATE_REFS = 'sheet_state_refs'
EXAMINED = 'examined_article_refs'

OBJECTIVE_FORM = obj({'objective': {'type': 'string', 'minLength': 1,
                                    'description': 'What the child should investigate about the search approach and '
                                                   'why'}})
OBJECTIVE_INSTRUCTIONS = (
    'Select the strategy child with its objective; what it returns is shown to you as child_returns. You hand the '
    'strategy your objective only; it writes the searches itself and has them run, one at a time.')


def objective_of(summary):
    """The objective the model writes for the strategy child, with the validity fix: it fits the form."""
    context = {'literature_goal_plan': summary['literature_goal_plan'],
               'own_literature_outcomes': summary['own_literature_outcomes'],
               'credit_binding': summary['credit_binding'], 'last_local_outcome': summary['last_local_outcome'],
               'child_returns': summary['child_returns']}
    answer = filled_form('message_to_child', OBJECTIVE_INSTRUCTIONS, context, OBJECTIVE_FORM, lambda answer: [])
    return answer['objective']


def msg_to_child(slot, arguments, summary):
    if slot != 'strategy':
        raise LookupError('no_such_child_slot:' + slot)
    assignment = {'version': 'strategy_assignment',
                  'question_context_refs': summary['literature']['question_context_refs'],
                  'literature_task': summary['task'], 'proposed_annotation_ref': summary['proposed_annotation_ref'],
                  SHEET_STATE_REFS: list(summary['sheet_state_refs']),
                  EXAMINED: list(summary['examined_article_refs']), 'scope': summary['scope'],
                  'received_record_refs': list(summary['held_record_refs'])}
    objective = objective_of(summary)
    return ChildMessage(objective=objective,
                        message={'objective': objective, 'task_key': summary['task_key']},
                        assignment=assignment, selection=(SHEET_STATE_REFS, EXAMINED, LEADS))
