"""The task: one action, ``extract``, on one chunk of a source's text.

The commission names the relation the claim states (``claim_predicate``), not an experiment type: the page has not read the
chunk. At each decision the model NAMES the method the chunk reports, from the experiment types of the classes that list it (each shown with
its plain line) or ``none`` (the library's ``method_request`` and ``method_call``). The unit, ``extract``, then calls the
episode's credit code (``credit.fill_scoring_form``), which has the model fill the named type's form with its identity block,
quote-only, and holds the record through the custody-scoped store; the record carries the type named. A chunk
named ``none`` is done without a record. Code picks the extraction module by the named type and, through the record's own
type, the grader; the model never calls the grader. The leaf extraction is the library's (``literature_leaf_extraction``),
called with this episode's pieces: the text is called the chunk (``TEXT``) and has no reading sentence of its own.

The chunk is the leaf's one input unit (``input_list``): it is named and extracted once and then consumed
(nano-graphrag's processed chunk), never offered again. The naming and the fill are the model calls of one unit, so the
item is one unit and the yield estimator's item count is the chunks to do. Every method the chunk reports is named (owner,
2026-11-22: multiple methods per passage allowed, no cap, behaviour to be watched): a chunk that reports results of two methods
gives two records, both filled within the one unit. Grading and judging belong to the page's
update. There is no model call after the extraction."""
from function_library.literature.literature_leaf_extraction import method_call, method_request, method_schema
from function_library.model_exchange.experimental_activity_evidence_action_transport import generation_schema
from function_library.model_exchange.validity_fix import valid_answer

from function_library.literature.literature_leaf_extraction import FORMS, identity

from .credit import TEXT, fill_scoring_form

CHILD_SLOTS = {}
SERVICES = ()


def decide(summary, ctx):
    """The naming of the method the chunk reports while it is unread (``input_list``); once it has been extracted the
    chunk is consumed and is never offered again: the input list is empty and the episode's yield estimator ends it, so a
    decision asked for with an empty input list is an error."""
    if not summary['input_list']:
        raise LookupError('leaf_input_list_empty:' + TEXT)
    return method_request(summary['claim_predicate'], summary['chunk'], text=TEXT)


def action(response, summary, records, ctx):
    """An answer that cannot be made into a command (it does not fit the naming's schema) gets a validity fix first."""
    schema = method_schema(summary['claim_predicate'])
    response = valid_answer('decide', response, generation_schema(schema), lambda answer: [])
    return method_call(response, summary['claim_predicate'], summary['chunk'], summary['already_stated_fields'],
                       summary['not_yet_stated_fields'], source_ref=summary['source_ref'], offset=summary['offset'],
                       limit=summary['limit'], assertion_ref=summary['proposed_annotation_ref'])


async def extract(arguments, ctx):
    """One filling of the form of every type named, one after the other, by the episode's credit code (``fill_scoring_form``): each form is held as one record. Returns the record refs and the types named. A text for which no method was named holds no record. No cap on the number of methods (owner,
    2026-11-22: multiple methods per passage allowed; behaviour to be watched)."""
    record_refs = []
    for experiment_type in arguments['experiment_types']:
        try:
            record_refs.append(fill_scoring_form(ctx.store, {**arguments, 'experiment_type': experiment_type}))
        except (FORMS[experiment_type].ExtractionRefused, identity.IdentityRefused) as refusal:   # a quote not found fails the unit; it still enters the iterator
            return {'status': 'invalid', 'experiment_types': [], 'record_refs': [],
                    'feedback': {'category': 'quote_not_found', 'code': str(refusal)}}
    return {'status': 'completed', 'experiment_types': list(arguments['experiment_types']), 'record_refs': record_refs}


TOOLS = {'extract': extract}


def offered_actions(summary, ctx):
    """The action types offered at this decision: the one tool, ``extract`` (``decide`` always asks for the naming)."""
    return list(TOOLS)
