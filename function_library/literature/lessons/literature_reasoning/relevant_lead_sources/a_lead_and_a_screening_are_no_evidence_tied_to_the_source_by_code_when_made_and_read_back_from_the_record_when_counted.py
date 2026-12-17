LESSON = {'topic': 'A source lead and a screening are answers that are no evidence: each is tied by code to the '
          "source's own bytes when it is made, and read back by code from the record of what the units did "
          'when it is counted, never from what a model says it found',
 'use_when': 'an Episode is commissioned to say which sources are worth reading for a question, or which '
             'stretches of a source hold nothing that applies, and the answer must be checked against the '
             'source and the records the Episode holds, reported once per source with the latest word on it, '
             'merged with what its children returned, and counted by code; an answer that says where to '
             'look, or that nothing is there, must not pass for evidence for or against the answer itself',
 'files': ('credit.py',
           'messages/internal_summary.py',
           'messages/final_to_parent.py',
           'messages/read_from_child.py'),
 'with': ('validate_lead', 'no_applicable_spans', 'spans_cover', 'screening_covered'),
 'seen_in': (('literature/literature_reasoning.py',
              'validate_lead: what a lead must tie to; reason: the lead validated after the save and inside '
              'the same transaction; relevant_lead_sources: the latest disposition per source identity; '
              'no_applicable_spans, spans_cover and screening_covered: the screening read back and its '
              'coverage swept'),
             ('literature/literature_task_credit.py',
              'lead_schema: the form of a lead and its words that a disposition is no evidence; the '
              'commission of a screening (each span non-empty, and on an assigned page every span in that '
              "page's artifact)"),
             ('literature/literature_required_grading.py',
              'execute: where the spans of a screening come from, the no_applicable_evidence answer, whose '
              'examined spans are read from the source and outside which no kept observation may lie'),
             ('literature/literature_task_answers.py',
              'answers: for a lead commission each relevant lead source is one answer; for a screening the '
              'commissioned span list is one answer when the summary says it is covered'),
             ('literature/literature_finding_forms.py',
              'lead_answer and screening_answer: what goes up is a count and the references, or the count of '
              'declared spans and whether they cover'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/internal_summary.py',
              'relevant_lead_sources over the unit outcomes for the commissioned annotation; this level '
              'offers no reasoning tool, so its leads are those its children returned'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/messages/internal_summary.py',
              "the same call one level down, again over children's returns only"),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py',
              'the same call one level further down; the page below it makes the leads'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py',
              'bearing_lead_sources: where a lead starts in this example, from the sheet and not from a '
              "model's statement: the page's source is a lead when its latest sheet update holds a measured "
              'row of the proposed annotation that the page itself wrote or changed'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/messages/read_from_child.py',
              "of a child's lead answer the parent takes the references and not the count"),
             ('episodes/gene_annotation/experimental_activity_evidence/messages/internal_summary.py',
              "the head's summary collects no_applicable_spans over its reasoning units; finding_of reports "
              'their count')),
 'says': 'The point. Some answers say where to look, or that a stretch of a source holds nothing that '
         'applies. They are not evidence for or against the answer being worked on (the form of a lead says '
         'so in its own words), but they are paid as answers, so code decides whether each stands: when it '
         "is made, by tying it to the source's own bytes and to records the Episode holds; when it is "
         'counted, by reading it from the record of what the units did.\n'
         'A lead, when it is made (validate_lead). A model may add a source lead to its reasoning answer '
         "when the commission asks for leads. Its aliases are resolved like the gradings', it is checked "
         'against its form, and it is refused, each with its own code, unless: it is about the commissioned '
         'annotation and its witness is in its own source; its relevance rationale is not blank; the source, '
         'the subject and the annotation are records the Episode holds; the subject is anchored in that '
         "source; the source's address is not a search page (an address ending in /search or /esearch.fcgi "
         "once the query is cut off); the source has the representation the witness reads; the witness's "
         "position reads as text from the source's own bytes (the host takes the words from there); and the "
         "subject's anchor lies inside the witness. It returns only the source, the disposition (relevant or "
         'not_relevant) and the annotation. reason validates it after the interpretation is saved and inside '
         'the same transaction, and only when that save completed or was partial: a refused lead leaves the '
         "unit 'invalid' with feedback of category source_lead, and nothing of the unit is kept.\n"
         'A lead, when it is counted (relevant_lead_sources). The outcomes are walked in the order the units '
         'ran: every source a child returned as relevant is entered as relevant, and every lead of the '
         "Episode's own units for the commissioned annotation is entered with its disposition. Each source "
         'is keyed by its identity as the finding identity reads it, not by its record reference, so one '
         'paper held under two records is one source; a later entry replaces an earlier one. What comes back '
         'is the sources whose latest entry is relevant, in the order first met, so the report names no '
         'source twice and drops a source its own later unit set aside, whatever a model remembers. What '
         'goes up is the count and the references.\n'
         "Two ways to make a lead, and which this example uses. validate_lead takes a model's statement and "
         'checks it against the bytes. In the example Episodes no level that reads leads offers the '
         'reasoning tool, and the head builds its reasoning form without a lead, so every lead they report '
         "starts at the page, where code names the page's source as a lead when its latest sheet update "
         'holds a row of the proposed annotation whose status is not unknown and which the page wrote or '
         'changed. There a lead follows from grading the paper. The stated, checked lead belongs to a '
         'commission of verified source leads: reason_schema adds the lead to the reasoning form only for '
         'such a commission.\n'
         'A screening, when it is made. A reasoning answer of kind no_applicable_evidence names the spans it '
         'examined; execute reads them from the source and refuses any kept observation or original result '
         'anchored outside them.\n'
         "A screening, when it is counted. no_applicable_spans collects, from the Episode's own reasoning "
         'units with such an answer, each examined span with its source, representation, start, end and the '
         'artifact that was read (the original or the text). spans_cover asks, for each commissioned span, '
         'whether the declared spans of the same source and artifact cover it from start to end: it sorts '
         'them and sweeps, so spans in pieces, overlapping or touching end to start count as one cover, and '
         'any gap makes it false. screening_covered is false for a task that is not a screening, true when '
         "the Episode's own spans cover, and true otherwise when a child's report says it returned the "
         'screening covered. Coverage is measured from what was declared against what was commissioned, '
         'never from a statement that the work is done. In the example Episodes only the head collects these '
         'spans, and no summary there computes screening_covered, which the count reads.\n'
         'How they are paid. Where credit is task_credit, a lead commission earns one credit unit for each '
         'relevant lead source (own and returned), and a source whose latest disposition is not_relevant is '
         'not among them; a screening earns one unit when covered. The example Episodes do not bind '
         "task_credit: their credit comes from the sheet (the page's from how far its updates settled the "
         'rows, each level above from the gain in the strongest evidence on it), and their leads are only '
         'reported up.\n'
         'Fixed numbers: none. The two address endings that mark a search page are a closed list of what a '
         'search response looks like, and no decision of an Episode turns on them.',
 'leads_to': (('literature/lessons/literature_task_credit/lead_schema/a_source_lead_says_a_source_is_worth_reading_on_a_witnessed_passage_and_is_no_evidence_for_or_against.py',
               'the forms of a lead and of a screening, and how they travel up as counts and references'),
              ('literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py',
               'how a lead and a covered screening are counted among the answers of every kind of '
               'commissioned task'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'the stop a lead commission is given, since the number of leads has no known limit'),
              ('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the reasoning unit both answers ride on, and the no-applicable answer that a screening is '
               'made of'))}
