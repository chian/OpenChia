LESSON = {'topic': 'A source lead says that a source is worth reading for the question, on a witnessed passage, and '
          'is no evidence for or against the proposed annotation; an empty examination is a finding with its '
          'examined spans; both go up as counts and references',
 'use_when': 'an Episode finds sources for a parent (or reports that the text it was given holds nothing '
             'that applies) and what goes up must be controlled data that code can count, check against the '
             "records and credit, without the child's prose and without a search hit or a title passing for "
             'verification',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py', 'credit.py'),
 'with': ('lead_return_schema', 'screening_schema'),
 'seen_in': (('literature/literature_reasoning.py',
              'reason_schema (the source_lead the model may add to a reasoning commit), validate_lead (the '
              'checks against the records), relevant_lead_sources (the latest disposition for each source), '
              'no_applicable_spans and spans_cover and screening_covered (the screening side)'),
             ('literature/literature_finding_forms.py',
              'lead_answer and screening_answer: the fields that go up, a count and the references'),
             ('forms/evolutionary_history_evidence_communication.py',
              "the report boundary: a report's lead or screening field is accepted only if its schema equals "
              'the registered one exactly'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/final_to_parent.py',
              'the page returns its lead references and count, selectable, and no model-written text'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/read_from_child.py',
              "the parent takes only the lead references of its child's return; the levels above do the "
              'same'),
             ('literature/literature_task_answers.py',
              'answers: the leads of the Episode and of its children are the answers a lead task is paid '
              'for, and a covered screening is one answer')),
 'leads_to': (('literature/lessons/literature_task_answers/task_credit/a_commissioned_task_is_paid_its_unit_for_each_answer_held_and_a_sheet_that_can_be_saved_empty_is_paid_the_share_of_its_fields_that_stand.py',
               'how a lead and a screening are counted as answers'),
              ('literature/lessons/literature_task_credit/validate_yield_bindings/the_stop_follows_from_what_the_commissioned_answers_are.py',
               'the stop that a lead task is given, since the number of leads has no known limit'),
              ('literature/lessons/literature_reasoning/relevant_lead_sources/a_lead_and_a_screening_are_no_evidence_tied_to_the_source_by_code_when_made_and_read_back_from_the_record_when_counted.py',
               'the two ways a lead is made, and how leads are counted by the identity of their source so '
               'that one paper held under two records is one source'),
              ('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the one answer a lead rides in, and why a finding that the examined spans held nothing '
               'applicable is the only answer that stands without a grading')),
 'says': 'lead_schema() is the closed form of one source lead: the proposed annotation, the source, the '
         "subject the lead is about (each a reference), a disposition of 'relevant' or 'not_relevant', a "
         'relevance rationale of at least one character, and a witness (the source, the representation, a '
         'start and an end, and the quote). The disposition is whether the inspected source is a useful lead '
         'for the commissioned question; the form says it is not evidence supporting or opposing the '
         'proposed annotation, and that the rationale must explain the specific connection between the '
         'witnessed subject or result and the original question, because a search hit or a matching title '
         'alone is not verification. lead_return_schema() is the same form as it travels, with the '
         'references marked as references, under the source name of lead dispositions.\n'
         'screening_schema() is the form of the other way to end an examination: for the proposed '
         "annotation, the disposition 'no_applicable_evidence' (the only value), the spans examined (source, "
         "artifact, start, end) and an annotation support fixed at 'not_assessed'. Processing that found "
         'nothing applicable is the one outcome that may stand without a grading, and only when it is '
         'grounded in the exact spans examined; a failure to acquire or process a source is not the absence '
         'of evidence, so it is never reported this way.\n'
         'The path. The model adds a source_lead to its reasoning commit; validate_lead checks it against '
         'the records the Episode holds: the lead is about the commissioned annotation, the witness is in '
         "the lead's own source, the rationale is not empty, the source, the subject and the annotation were "
         'all received, the subject is anchored in that source, the source is an acquired page and not a '
         "search page, the witness is read from the source's own bytes, and the subject's anchor lies inside "
         'the witness. A lead that fails comes back as an invalid outcome naming what to correct. '
         'relevant_lead_sources then keeps, for each source, only the latest disposition (merged over the '
         "Episode's own leads and those its children returned), so a later 'not_relevant' removes a source. "
         "What goes up is lead_answer: a count and the references, selectable by the parent; the child's "
         "prose stays behind the records. The parent's read_from_child takes only the references. At the "
         'report boundary the field is accepted only when its schema equals the registered one exactly. '
         "_resolve reads the alias a model may write as '@name' in a reference position (a key 'ref', "
         "'dependencies' or ending in _ref or _refs) and refuses an alias that was not made.\n"
         'Why it is built so. A lead is a verified source for the original question and not a result: it '
         'must not carry a statement about the evidence, so it is a disposition with a witnessed reason and '
         'never a score, and the evidence itself is graded on its own sheet. What goes up is controlled '
         'fields, a count and references, and no model-written text.\n'
         'Fixed numbers. None: the minimum of one character for the rationale and the closed values of the '
         'dispositions belong to the form.',
 'shows': 'from function_library.literature.literature_task_credit import lead_schema, screening_schema\n'
          '\n'
          'lead = lead_schema()\n'
          "assert lead['additionalProperties'] is False\n"
          "assert lead['properties']['disposition']['enum'] == ['relevant', 'not_relevant']\n"
          "assert lead['properties']['relevance_rationale']['minLength'] == 1\n"
          "screening = screening_schema()['items']['properties']\n"
          "assert screening['disposition'] == {'const': 'no_applicable_evidence'}\n"
          "assert screening['annotation_support'] == {'const': 'not_assessed'}\n",
 'runs': 'python'}
