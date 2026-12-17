"""Credit: the leaf's own progress, the share of the asked fields the held leaf records of all the windows newly state (the
library's ``literature_leaf_extraction.newly_stated_share`` over ``field_counts``: a field counts once, at the first record
that states it). Reading a window earns nothing by itself (owner, 2026-11-21: credit comes from filling out the grading
sheet and nothing else). Never clamped or rescaled. The page's row resolution change stays the authoritative credit."""
from function_library.literature.literature_leaf_extraction import (
    answer_schema,
    extraction_context,
    extraction_instructions,
    keep_leaf_record,
    newly_stated_share,
)
from function_library.model_exchange.validity_fix import filled_form

TEXT = 'window'   # what the model is told it reads, and the context key of the text


def fill_scoring_form(store, arguments):
    """The start of credit assignment: the model fills the form of ``arguments['experiment_type']`` (the grader's input
    form, with its identity block) from the window, quote-only, and the filled form is held as the window's leaf record
    through the scoped ``store``. Returns the record ref."""
    experiment_type = arguments['experiment_type']
    already_stated = arguments['already_stated_fields']
    answer = filled_form('credit_assignment',
                         extraction_instructions(experiment_type, text=TEXT, continuing=bool(already_stated)),
                         extraction_context(experiment_type, arguments['chunk'], already_stated,
                                            arguments['not_yet_stated_fields'], text=TEXT),
                         answer_schema(experiment_type), lambda answer: [])
    return keep_leaf_record(store, arguments, answer)


def credit(summary, records):
    return newly_stated_share(summary['counts'])


def max_potential(summary, records, action_type, arguments, ctx):
    """The most the credit can rise if ``action_type`` is the next unit: the share never exceeds 1, so an ``extract`` (of the
    next window) can add at most what is not yet earned (1 - credit, no less than 0) whatever its arguments; any other action
    type is not offered and cannot earn: 0."""
    if action_type != 'extract':
        return 0.0
    return max(0.0, 1.0 - credit(summary, records))
