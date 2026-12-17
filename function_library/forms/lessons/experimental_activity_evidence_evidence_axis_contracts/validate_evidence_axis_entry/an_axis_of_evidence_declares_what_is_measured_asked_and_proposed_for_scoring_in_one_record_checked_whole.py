LESSON = {'topic': 'An axis of evidence is one closed record that declares what is measured and how each number is '
          'read, what a judge is asked about it, and a proposed way of scoring it; one validator checks the '
          'whole record and every reference inside it. A larger copy of the same record also carries the '
          "judge's form and the reading of the numbers",
 'use_when': 'defining a way of weighing one kind of evidence (a family of measurements, the questions put '
             'to a judge about them, a proposed scoring) as data that is stored, selected for an Episode and '
             'read by other code; keeping what is measured, what is asked and how it might be scored from '
             'drifting apart; declaring a measurement that nothing can read yet; checking a proposed scoring '
             'for coherence without letting it steer the Episode that investigates; deciding how much of the '
             'machinery around such a record to take into another kind of evidence',
 'files': ('task.py', 'goal.py'),
 'with': ('validate_scoring_rubric',),
 'says': 'The point: everything that defines an axis lives in one record that is validated whole, so a '
         'question can only ask about a declared measurement and a scoring route can only read declared '
         'measurements, criteria and grades. The record declares and decides nothing: the module states that '
         'native numbers are facts of the host, that an Episode judges only the declared criteria and cites '
         'actual witnesses, and that these contracts do not choose aggregation, weights, model calls, '
         'actions or stopping rules.\n'
         '\n'
         'What the record holds. Native measurements, each with the kinds of observation it can be read from '
         '(from the closed list of the kind of evidence), its units, its direction (higher, lower, '
         'target_dependent, not_ordered), the method requirements and comparison limits that must hold '
         'before two numbers are compared, an optional valid range, and a binding that says how the number '
         'is read. Judgment criteria (at least one): a question, the measurements and the kinds of evidence '
         'it needs, a sentence for each of met, not_met and unknown, and an optional deterministic test over '
         'measurements (all available, same method, all zero, all non-positive). Qualitative grading, for '
         'what has no native number: one of three named kinds, the reason there is no native metric, and at '
         'least two ordered levels. A transfer chain of five texts (source subject, source property, '
         'correspondence, target hypothesis, limitations) that says how what was measured on one thing bears '
         'on the target. At least one source row. An optional scoring rubric. Every part is closed: no key '
         'may be added and none left out. The valid range and the rubric are optional because each is put '
         'into the properties after the closed object was built, so it stays out of the required list; each '
         'is closed itself when present (the lesson on closing a form, under leads_to, says how).\n'
         '\n'
         'The binding is how a designer declares a measurement before anything can read it. '
         "recorded_measurement names one measurement of the kind's closed list and carries no pointer: it is "
         'the only kind a reader reads (native_metric_facts in the larger copy). retained_native_field names '
         "no measurement and needs the metric's native field; it may carry a JSON pointer, which the "
         'validator accepts and no function of either copy reads. unbound names neither. The larger copy '
         'reports any metric not bound to a recorded measurement as unavailable (native_extractor_unbound): '
         'its docstring says such a quantity remains unavailable until its native extractor is bound, and '
         'that nothing guesses a path or relabels another metric. So the record can say what would be '
         'measured while the reader says plainly that it is not there.\n'
         '\n'
         'What the validator checks beyond the shape. Ids are unique among the measurements, the criteria '
         'and the grades. A valid range is finite (a true or false is not a number) and its minimum does not '
         'exceed its maximum. Each binding refuses what does not belong to its kind. A criterion and its '
         'deterministic test name only declared measurements (the kinds of evidence a criterion requires are '
         'free codes, not checked against the closed list). A qualitative grade belongs to a declared '
         "criterion, its level codes are unique, and none is the word unknown, which the judge's form adds "
         'itself; the experimental copy refuses that word too though it has no form. A rubric, when present, '
         'is checked in the same call by validate_scoring_rubric. The validator returns a copy detached '
         'through canonical JSON and raises ValueError with a stable word at the first fault; it repairs '
         'nothing.\n'
         '\n'
         'The rubric is a proposal checked for structure only. Its status is the constant proposed. It is a '
         'list of routes, each a separate way to a score with an id (unique in the rubric), an operation, '
         'the measurements it reads, the criteria that make it eligible, a score unit, a direction, a '
         'polarity (supporting, opposing, non_discriminating) and an interpretation. Each operation reads an '
         'exact number of declared measurements: identity one, neg_log10 one, ratio two, grade and ordinal '
         'none. A grade route names a declared qualitative grade and gives a score for exactly its levels. '
         'An ordinal route is a ladder of bands: the first requires no criterion, each next requires '
         'everything the one before required and may add more, and its score is strictly higher. A route of '
         'another operation carries no grade scores and no bands, and every score is a finite number (a true '
         'or false is not a number). No code of the library computes a score from a rubric or runs a '
         "deterministic test, and the view of the axis made for the investigating Episode's model is "
         'documented as never the draft scoring sheet and does not turn the criteria, the grading levels or '
         'the reader notes into instructions. A designer keeps a proposed scoring this way when it should '
         'travel with the definition and be known to be coherent, while the Episode that gathers the '
         'evidence is told only how to investigate.\n'
         '\n'
         'The variation: two copies of the file, one for experimental activity evidence and one for sequence '
         'homology evidence. Both hold the same records and the same two validators, each bound to the list '
         'of measurement names and observation kinds of its own kind (the two lists are equal at present, so '
         "an entry valid in one is valid in the other, and a change to one kind's list leaves the other as "
         'it was). The experimental copy only validates. The sequence copy adds what a designer takes when a '
         'model will judge the axis and be handed its numbers: entry_schema and scoring_rubric_schema return '
         "deep copies of the schemas, so a caller can build a form around one without changing the module's "
         'own; observation_kinds validates an entry and returns the sorted distinct kinds of observation its '
         "measurements read; judgment_schema and validate_axis_judgment are the judge's form built from the "
         'entry; native_metric_facts copies the numbers the judge is not asked to write. The experimental '
         "copy still defines the witness reference type the judge's form uses, and nothing in it uses it. "
         'Take the smaller copy when the axis is only stored, selected and turned into guidance, which is '
         "all the library's callers do with either copy: the option libraries of both kinds validate each "
         'entry they load by its version, and the Episodes of both kinds import only the version word to '
         'pick the view.\n'
         '\n'
         'Fixed numbers: the minimums (one criterion, one source, one unit, one observation kind, one method '
         'requirement, one comparison limit, one kind of evidence for a criterion, two levels), the id '
         'pattern (the letter A and digits), the measurement counts of each operation and the word proposed '
         'are the form of the record and follow from what each part is; the score values and bands of a '
         'rubric are written in each entry, not here. No decision of an Episode turns on any of them.',
 'shows': 'from function_library.forms import experimental_activity_evidence_evidence_axis_contracts as '
          'axis\n'
          'from function_library.forms import sequence_homology_evidence_evidence_axis_contracts as larger\n'
          '\n'
          "metric = {'metric_id': 'activity', 'name': 'Measured activity', 'native_field': None,\n"
          "          'observation_kinds': ['biochemical_assay'], 'units': ['U/mg'], 'direction': 'higher',\n"
          "          'method_requirements': ['Same assay conditions.'], 'comparison_limits': ['Same "
          "substrate.'],\n"
          "          'binding': {'kind': 'recorded_measurement', 'measurement_name': 'activity', "
          "'json_pointer': None}}\n"
          "criterion = {'criterion_id': 'active', 'question': 'Is activity measured on the target?',\n"
          "             'required_metric_ids': ['activity'], 'required_evidence': ['biochemical_assay'],\n"
          "             'outcomes': {'met': 'measured', 'not_met': 'measured absent', 'unknown': 'not "
          "measured'},\n"
          "             'deterministic_test': None}\n"
          "entry = {'entry_version': axis.VERSION, 'id': 'A1', 'slot': axis.SLOT, 'name': 'Assay activity',\n"
          "         'description': 'Score measured activity', 'native_measurements': [metric],\n"
          "         'judgment_criteria': [criterion], 'qualitative_grading': [],\n"
          "         'transfer_chain': {k: 'x' for k in ('source_subject', 'source_property', "
          "'correspondence',\n"
          "                                             'target_hypothesis', 'limitations')},\n"
          "         'evidence': [{k: 'x' for k in ('case_group', 'case_id', 'source_url', 'source_locator',\n"
          "                                        'observation', 'limit')}]}\n"
          'copy = axis.validate_evidence_axis_entry(entry)\n'
          'assert copy == entry and copy is not entry\n'
          '\n'
          'def refused(value):\n'
          '    try:\n'
          '        axis.validate_evidence_axis_entry(value)\n'
          '    except ValueError as error:\n'
          '        return str(error)\n'
          '\n'
          "assert refused({**entry, 'judgment_criteria': [{**criterion, 'required_metric_ids': ['kcat']}]}) "
          '\\\n'
          "    == 'evidence_axis_criterion_metric_unknown'\n"
          "unbound = {**metric, 'binding': {'kind': 'unbound', 'measurement_name': None, 'json_pointer': "
          "'/kcat'}}\n"
          "assert refused({**entry, 'native_measurements': [unbound]}) == "
          "'evidence_axis_unbound_metric_has_no_extractor'\n"
          '\n'
          "route = {'route_id': 'r', 'operation': 'ratio', 'metric_ids': ['activity'], 'eligible_when': "
          "['active'],\n"
          "         'score_unit': 'ratio', 'direction': 'higher', 'polarity': 'supporting', "
          "'interpretation': 'x',\n"
          "         'grade_criterion': None, 'grade_scores': {}, 'bands': []}\n"
          "rubric = {'version': axis.SCORING_VERSION, 'status': 'proposed', 'routes': [route]}\n"
          "assert refused({**entry, 'scoring_rubric': rubric}) == 'evidence_axis_scoring_metrics_invalid'\n"
          "rubric['routes'][0].update(operation='identity')\n"
          "assert axis.validate_evidence_axis_entry({**entry, 'scoring_rubric': rubric})['scoring_rubric'] "
          '== rubric\n'
          '\n'
          'assert larger.validate_evidence_axis_entry(entry) == copy\n'
          "assert larger.observation_kinds(entry) == ['biochemical_assay']\n"
          'schema = larger.entry_schema()\n'
          "schema['required'].clear()\n"
          "assert larger.entry_schema()['required']\n"
          "assert not hasattr(axis, 'judgment_schema') and hasattr(larger, 'judgment_schema')",
 'runs': 'python',
 'seen_in': [('forms/experimental_activity_evidence_evidence_axis_contracts.py',
              'the plain copy: the closed parts, validate_evidence_axis_entry and validate_scoring_rubric, '
              "bound to the experimental activity kind's vocabulary; it only validates, and defines a "
              'witness type nothing in it uses'),
             ('forms/sequence_homology_evidence_evidence_axis_contracts.py',
              "the same records and validators bound to the sequence homology kind's vocabulary; it adds "
              'entry_schema and scoring_rubric_schema (deep copies), observation_kinds, judgment_schema with '
              'validate_axis_judgment, and native_metric_facts, which reads only recorded_measurement '
              'bindings and lists every other metric unavailable'),
             ('records/experimental_activity_evidence_domain.py',
              'METRIC_NAMES and OBSERVATION_KINDS, the closed lists a binding and an observation kind are '
              'checked against'),
             ('records/sequence_homology_evidence_domain.py',
              'the same two lists for the other kind; equal to the experimental lists at present'),
             ('configuration/experimental_activity_evidence_process_options.py',
              '_validate_entry sends an entry of this version to validate_evidence_axis_entry; '
              "evidence_axis_instruction_view makes the model's guidance from the axis's name, description "
              'and measurement guidance, never the rubric'),
             ('configuration/sequence_homology_evidence_process_options.py',
              'the same two functions bound to the sequence homology kind'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'axis_entry resolves the selected axis and, for this version, returns the guidance view with '
              'its goal text'),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'axis_entry resolves the selected axis and returns the entry with its guidance view')],
 'leads_to': (('forms/lessons/sequence_homology_evidence_evidence_axis_contracts/judgment_schema/the_judges_form_has_no_numbers_and_every_answer_is_either_witnessed_or_marked_unknown.py',
               'the form a judge fills for the criteria and grades this record declares, built from it in '
               'the larger copy'),
              ('forms/lessons/evolutionary_history_evidence_protein_structure_contracts/NumberCell/a_value_carries_whether_it_is_there_why_not_its_unit_and_where_it_came_from.py',
               'how the measurements bound here are read from received records, and how an unbound one is '
               'reported'),
              ('forms/lessons/bvbrc_data_schema/validate/a_form_that_crosses_is_closed_and_checked_on_a_plain_finite_copy.py',
               'how every part of the record is closed, and how the valid range and the rubric are made '
               'optional'),
              ('instructions/lessons/experimental_activity_evidence_evidence_axis_instructions/instruction_view/from_a_frozen_library_to_the_heads_commission_and_the_task_text_of_its_axis.py',
               "what the investigating Episode's model is shown of this record, and what is kept from it; "
               'and the other record an axis can be kept as, when it holds only how to investigate'))}
