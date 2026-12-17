LESSON = {'topic': 'The form a judge fills is built from the definition of the axis: no numbers in it, one answer for '
          'every criterion, and each answer either backed by cited witnesses or marked unknown with what is '
          'missing',
 'use_when': 'asking a model to judge a fixed list of questions about evidence that code has already '
             "measured; making a model's answer checkable without trusting it, so that a decided answer must "
             'cite something and an undecided one must say what it lacked; keeping numbers out of what a '
             'model writes',
 'files': ('task.py',),
 'with': ('validate_axis_judgment',),
 'says': "The point: the judge's form is generated from the entry, so it can say nothing the entry did not "
         'declare, and its validator refuses an answer that decides without evidence. The docstring says '
         "what is left out on purpose: numbers are deliberately absent from the model's judgment fields. The "
         'native numbers are host facts copied by code (see native_metric_facts); the model judges the '
         'declared criteria and cites witnesses. The form (judgment_schema) has three fields, all closed. '
         'criteria: one answer for each judgment criterion, naming it by its id, with an outcome of met, '
         'not_met or unknown, a list of distinct witnesses (references), and a list of missing inputs, which '
         'may only be drawn from the measurements and kinds of evidence that criterion requires. '
         'qualitative_grades: one answer for each qualitative grade, with a grade chosen from the declared '
         'level codes or unknown, and witnesses; when the entry declares no qualitative grades the field '
         'must be an empty array. evidence_chain: the five fields of the transfer chain (source subject, '
         'source property, correspondence, target hypothesis, limitations), each a list of distinct '
         'witnesses. The validator (validate_axis_judgment) validates the entry first, then checks the '
         'answer against the form, then the relations a schema cannot say: each criterion and each grade is '
         'answered exactly once, and none is missing or extra; an unknown outcome must list what was '
         'missing; a met or not_met outcome must cite at least one witness and list nothing missing; a grade '
         'other than unknown must cite at least one witness. If a function is handed in as resolve_witness, '
         'every cited reference (in the criteria, the grades and the evidence chain) must resolve to '
         'something, otherwise the answer is refused; without it the references are only checked to be '
         'texts. It raises ValueError with a stable word and returns a detached copy of the answer; it does '
         'not repair or fill anything. The distinction a designer takes from this: unknown is a complete and '
         'legal answer, and it is the only one accepted without a witness; a criterion answered unknown must '
         'say what inputs it lacked. Fixed numbers: there are none beyond the three outcomes and the '
         'reserved word unknown, which are the form of the answer.',
 'seen_in': [('forms/sequence_homology_evidence_evidence_axis_contracts.py',
              'judgment_schema builds the form from the entry; validate_axis_judgment checks coverage, '
              'witnesses and unknown'),
             ('forms/experimental_activity_evidence_evidence_axis_contracts.py',
              'this copy defines the same entry but has no judgment form or judgment validator of its own')],
 'leads_to': (('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'where the numbers the judge is not asked to write come from'),
              ('forms/lessons/experimental_activity_evidence_evidence_axis_contracts/validate_evidence_axis_entry/an_axis_of_evidence_declares_what_is_measured_asked_and_proposed_for_scoring_in_one_record_checked_whole.py',
               "the entry the judge's form is generated from: the measurements and how each is read, the "
               'criteria and what each needs, the qualitative grades, the transfer chain, and a proposed '
               'scoring checked for structure only'))}
