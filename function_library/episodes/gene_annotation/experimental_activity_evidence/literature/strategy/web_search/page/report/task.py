"""The task: the leaf extraction of a source in document order, window after window, for the relation the claim states. The
page has not read the source, so the commission names the relation the claim states (``claim_predicate``), not an experiment type. Unit k is
asked, with the text of the k-th window (``messages/internal_summary.py``), to NAME the method that window reports, from the
experiment types of the classes that list it (each shown with its plain line) or ``none`` (the library's ``method_request`` and
``method_call``). The unit, ``extract``, then fills the named type's form with its identity block, quote-only,
through the episode's ``credit.py`` (``fill_scoring_form``); code holds the immutable leaf record of that window, which carries the type named. A window named
``none`` is done without a record. The experiment ref is ``kind:source:offset-end`` of the window, so each window's record
is its own. The windows are the page's remaining prose chunks in document order (``windows`` of the commission); each is
read once and removed from the input list (``input_list``), never re-read. The naming and the fill are the model calls of
one unit, so a window is one unit and the yield estimator's item count (the windows) is the windows to do. Every method a
window reports is named and filled within its unit, one record per method (owner, 2026-11-22: multiple methods per passage
allowed, no cap, behaviour to be watched). The leaf grades and judges nothing: the page groups the leaf records of its chunk, table and report
children into graders."""
from function_library.literature.literature_leaf_extraction import method_call, method_request, method_schema
from function_library.model_exchange.validity_fix import valid_answer
from function_library.literature.literature_leaf_extraction import FORMS, identity

from .credit import TEXT, fill_scoring_form

CHILD_SLOTS = {}
SERVICES = ()


def decide(summary, ctx):
    """The naming of the method the first unread window reports (``input_list``); a read window is consumed and never
    offered again. With every window read the input list is empty and the episode's yield estimator ends it, so a decision
    asked for with an empty input list is an error."""
    if not summary['input_list']:
        raise LookupError('leaf_input_list_empty:' + TEXT)
    return method_request(summary['claim_predicate'], summary['window'], text=TEXT)


def action(response, summary, records, ctx):
    """An answer that cannot be made into a command (it does not fit the naming's schema) gets a validity fix."""
    response = valid_answer('decide', response, method_schema(summary['claim_predicate']), lambda answer: [])
    return method_call(response, summary['claim_predicate'], summary['window'], summary['already_stated_fields'],
                       summary['not_yet_stated_fields'], source_ref=summary['source_ref'], offset=summary['offset'],
                       limit=summary['limit'], assertion_ref=summary['proposed_annotation_ref'])


async def extract(arguments, ctx):
    """For every type named, one after the other, the episode's ``credit.py`` fills the form and holds it as one record
    (``fill_scoring_form``). Returns the record refs and the types named. A text for which no method was named holds no record. No cap on the number of methods (owner,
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
    """The action types offered at this decision: the one tool, ``extract``."""
    return list(TOOLS)
