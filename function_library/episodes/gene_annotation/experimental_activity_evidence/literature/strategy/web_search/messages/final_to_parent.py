"""The return (A105 scoring paradigm, OWNER_DECISION 10: the page updates the subscoring sheet and the levels above only
receive and pass up controlled results). Always returned: the Episode's credit (the system hands it in ``completion``;
it is the sum of what the pages earned) and the finding: the per-annotation scores and the controlled features of the
subscoring rows of the latest page's sheet (the whole sheet as it stands after the last page), as numbers, counts and
vocabulary values; no sheet is combined or recomputed here. Selectable: ``sheet_state_refs`` (the persisted sheet states
of the latest page, or the states this episode was given when no page ran), ``examined_article_refs`` (the article
sources its pages examined, so its parent does not have them fetched again) and
``literature_source_lead_dispositions`` (counts and references). No model-written text is returned."""
from method_loop import RecordForm

from function_library.literature.literature_finding_forms import (
    EXAMINED,
    LEADS,
    SHEET_STATE_REFS,
    examined_field,
    lead_answer,
    sheet_return_fields,
)

RETURN_FORM = RecordForm({**sheet_return_fields(), EXAMINED: examined_field()})


def final_to_parent(summary, completion, selection):
    result = {'credit': completion['credit'],
              'finding': {'scores': list(summary['scores']), 'features': list(summary['features'])}}
    if SHEET_STATE_REFS in selection:
        result[SHEET_STATE_REFS] = list(summary['sheet_state_refs'])
    if EXAMINED in selection:
        result[EXAMINED] = list(summary['examined_article_refs'])
    if LEADS in selection:
        result[LEADS] = lead_answer(summary['lead_source_refs'])
    return result
