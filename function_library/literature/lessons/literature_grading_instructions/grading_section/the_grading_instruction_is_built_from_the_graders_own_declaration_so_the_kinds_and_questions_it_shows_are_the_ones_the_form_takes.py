LESSON = {'topic': "The text an Episode reads to grade is assembled by code from fixed words, the grader's own "
          'declaration and the instruction of each tool it is offered, so the kinds it may choose and the '
          "questions it answers are the ones the grader's form takes; a copy for another kind of evidence "
          'changes only the declaration it imports',
 'use_when': 'writing the instruction a model reads to choose one of several graders for an experiment and '
             "fill that grader's form, where the grader declares its kinds of measurement and the questions "
             'each kind asks; deciding what is generated from the grader and what stays as typed prose; '
             'making a copy of such an instruction for a grader that declares another set of kinds; writing '
             'the short description that goes with the grading operation',
 'files': ('credit.py', 'task.py'),
 'says': "Point. Every list in the grading instruction that the grader's form checks is generated from the "
         "grader's own declaration, never typed: the table of graders the model chooses from, and, for each "
         'kind, the questions it must answer. The words around those lists are fixed, and the instruction of '
         'a reader tool is added only when that tool is offered. So the names the model is told to use are '
         'exactly the names the form accepts, and a kind added to the declaration reaches the text with no '
         'edit to it.\n'
         'How it is assembled. grading_section(population_tools=()) joins, in order: a heading that says '
         "where the grader's arguments go (the gradings of evidence_processing, as the JSON encoding of the "
         "grader's argument object); the entry of the quantities a source prints (QUANTITY_ENTRY, its own "
         "lesson); the selection (A105_ASSAY_SELECTION_TASK); the grader's filling instruction "
         '(ASSAY_GRADING_TASK); and, only for the tools named, the instruction of each sheet family through '
         "family_tasks. The grader's own tool is taken out of that list because the grading family's "
         'instruction in the family table is ASSAY_GRADING_TASK itself, already in the block. The head of '
         'the experimental-activity evidence calls grading_section() with no tools in grade_reasoning '
         '(credit.py), so it is shown no family: it populates no reader sheet.\n'
         "What is generated. The selection's table has one row for each name of ASSAY_TYPES with its label "
         'from ASSAY_TYPE_LABELS. The filling instruction lists the common questions (COMMON_CRITERIA, each '
         "with its text from CRITERION_QUESTIONS) and then one paragraph 'label (kind): ...' for each kind, "
         "holding that kind's questions beyond the common ones (CRITERIA_BY_TYPE). This matters because the "
         'grader holds the model to the same declaration: its input form takes an assay_type only from '
         "ASSAY_TYPES and, for each kind, only that kind's interpretation keys, and grade_assay refuses an "
         'answer to a question of another kind (criterion_from_different_assay_type), a not_applicable for a '
         'question the quantity cannot do without (required_criterion_not_applicable), and a supported or '
         'not_applicable answer with no supporting passage (interpretation_support_required). A question '
         'shown that the form does not hold, or one missing that it does, would ask the model for something '
         'its form cannot carry.\n'
         'What is typed, and is not checked against the declaration: the hierarchy (a subscore, its grader, '
         'the readers the grader uses; reading a number alone does not complete an assessment), how to '
         'choose, the misreadings named kind by kind, the operand rules, the reader tools named, the '
         'sentence on the combination rules, and the operation description. These are right for one '
         'declaration and have to be read by hand against any other.\n'
         'The variation: two copies of the filling instruction, one for each kind of evidence. Their texts, '
         'ASSAY_GRADING_TASK and ASSAY_GRADING_OPERATION_DESCRIPTION, are the same word for word; the one '
         'line that differs is the import of the declaration. The experimental-activity grading module '
         'declares six kinds (activity_rate, endpoint_conversion, product_distribution, reaction_coupling, '
         'ligand_binding, transport_response), so that copy generates six paragraphs of questions; the '
         'evolutionary-history module declares those six and protein_signal and protein_amount, so its copy '
         'generates eight. The typed sentences, written for the eight, stay in the copy built on six: they '
         "ask for the resolution of 'protein signal and amount', tell the model when to use protein_signal "
         'and protein_amount, and the operation description lists protein signal and protein amount among '
         'the kinds, though the six-kind form refuses both. The same holds of a field the form gains: the '
         'experimental-activity form lets an interpretation carry a degree from 0 to 1, which the sheet '
         'reads nothing of, and no sentence of the instruction mentions it. A designer wants this adjustment '
         'when a grader for another kind of evidence declares a different set of kinds: changing the import '
         'makes the generated parts right at once, and every typed sentence that names a kind, a tool or a '
         'field must then be read against the new declaration, or the model is told of something its form '
         'will not take. Which copy is shown: grading_section, the grading row of the family table (ROWS of '
         'literature_task_families) and the experimental-activity grading store take the '
         'experimental-activity copy; of the evolutionary-history copy only the operation description is '
         'used, by its own grading store, and its ASSAY_GRADING_TASK is imported by nothing in the library. '
         "The selection's table is built from the experimental-activity declaration as well, so it has six "
         'rows.\n'
         'Typed words can also name a route the reader of the text is not given. The filling instruction '
         'tells the model to send a kinetic parameter whose unit is printed once in a table header through '
         'literature.kinetic.populate and to pass the returned sheet as a received component; the head that '
         'is shown the section populates no reader sheet, and the grading store refuses that route there '
         '(assay_grading_reader_namespace_unbound, as grade_reasoning says).\n'
         "How the model is told to choose a kind. By the experiment's protocol, measured quantity, design "
         'and intended comparison, and by the functional assertion; never by the paper, the case, a protein '
         'name, a protein-substrate example or the format of the reader that produced the number '
         '(identities, preparation details, reagents and conditions are operands and evidence of '
         'applicability, though chemistry, calibration and stoichiometry can decide whether a method '
         "applies); and at the functional resolution the experiment really has. One reader's number may be "
         'graded by another kind when the experiment is of that kind: a controlled gel shift as '
         "ligand_binding on its own band fraction without claiming a fitted constant, a kinetic reader's Km "
         "as transport_parameter when it belongs to the studied transport system. The grader's inputs allow "
         "exactly these two crossings and hold every other effect taken from a reader's sheet to the kind "
         'its quantity belongs to. One experiment may feed more than one grader, with its measurements owned '
         'in common. Within the chosen grader the reader is chosen by the quantity and the real '
         'representation of the source; row labels only locate operands, and a restricted reader stays '
         'restricted to its layout, so no general parser is assumed. All the graders feed the same four '
         'dimensions, which the selection defines by what each asks: reliability by the signal, uncertainty, '
         'sampling design, independent replication and dependence; validity by the method, calibration, '
         'operating regime and controls of the protocol; relevance by what the endpoint establishes about '
         'the assertion and its conditions; attribution by whether the effect is isolated to the molecule '
         'assayed, which the text keeps apart from relevance.\n'
         "How the answers are put. The keys are the common ones plus the chosen kind's; other kinds' keys "
         'are left out. Only the questions relevant to the selected quantity and assertion apply (a '
         'descriptive rate comparison need not fit a kinetic model; substrate disappearance does not claim '
         'an identified product). not_applicable is used only where the grader permits it and the source '
         'supports it; a question the evidence does not settle is unknown and keeps its support list, empty '
         'when no passage is established, because a missing piece of evidence does not make a question not '
         "applicable. A control's label does not show its adequacy, and a reported count does not show "
         'independent preparations. After the questions, the text names for each quantity the misreading '
         'that would turn a true number into a false claim: a higher Km is not higher activity; an optical '
         "depletion rate is the reporter's endpoint until coupling and attribution are shown; for omission "
         "and addback the partner's intended change is not a nuisance penalty; IC50 and Kd are kept apart; a "
         'saturation correction is not a measured flux and charge equivalents do not identify the ion; '
         'display darkness is not calibrated occupancy; a mass fraction is not an active fraction. A '
         'designer of another grader takes the method: after the generated questions, name kind by kind the '
         'misreading of its quantity a model would otherwise make.\n'
         'The operation description. ASSAY_GRADING_OPERATION_DESCRIPTION is the one paragraph each grading '
         "store gives as its operation's description (OPERATION_DESCRIPTION). It keeps one order: what the "
         'operation does (one reusable kind of assay, each real experiment its own instance of one '
         'template); how it is used (applicability by protocol, quantity and design, then readers or '
         "authenticated source numbers by their capability and the source's format); what it returns (the "
         'native effect and the reliability, validity, attribution, comparability and assertion-comparison '
         'components); the conditions of the score (explicit fixed predictions, a supported model, '
         'uncertainty and censoring limits kept, missing inputs leaving partials, corrections not applied '
         'twice); and, last, what it never infers: no grader made for the case, no general parser, no '
         'transfer to a target, no annotation credit. The description ends with what a caller must not take '
         'the operation to have done; the long instruction teaches the filling, the paragraph states the '
         'same limits short.\n'
         'Fixed numbers: none. The combination rules the text states (reliability SUM, validity SUM, '
         'relevance MAXIMUM, attribution MAXIMUM, overall SUM) are automatic scoring; they are stated, in '
         'both the selection and the filling instruction, just before the sentence telling the model not to '
         'choose another action merely to copy or refresh saved scores. No decision of the Episode turns on '
         'them.',
 'seen_in': (('literature/literature_grading_instructions.py',
              "grading_section: the order of the parts, and the grader's own tool taken out of the families "
              'offered'),
             ('literature/literature_assay_selection_prompt.py',
              'A105_ASSAY_SELECTION_TASK: the table of graders generated from ASSAY_TYPES and '
              'ASSAY_TYPE_LABELS of the experimental-activity grading module; the hierarchy and the choice '
              'by protocol are typed around it'),
             ('literature/experimental_activity_evidence_literature_assay_grading_prompt.py',
              'the copy shown to the Episodes: questions generated from a declaration of six kinds, typed '
              'sentences that still speak of protein signal and protein amount'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_prompt.py',
              'the same text importing a declaration of eight kinds, so eight paragraphs of questions; only '
              'its operation description is used, by its grading store'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'ASSAY_TYPES, ASSAY_TYPE_LABELS, COMMON_CRITERIA, CRITERIA_BY_TYPE, CRITERION_QUESTIONS: the '
              'declaration; assay_grading_input_schema and grade_assay hold the model to it; '
              'interpretation_schema adds the degree no sentence mentions'),
             ('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'the declaration of eight kinds the other copy imports'),
             ('literature/experimental_activity_evidence_literature_assay_grading_inputs.py',
              "read_assay_grading_inputs: the two crossings of a reader's cell into another kind that the "
              'text describes'),
             ('literature/literature_task_families.py',
              'family_tasks, and the grading row of ROWS whose instruction is ASSAY_GRADING_TASK'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'OPERATION_DESCRIPTION is set from the operation description'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              "OPERATION_DESCRIPTION is set from that copy's operation description"),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              "grade_reasoning: the head fills its commit with this section in the form's description, with "
              'no tools offered')),
 'leads_to': [('literature/lessons/literature_assay_selection_prompt/literature_assay_selection_prompt/what_the_grading_instruction_says_of_found_evidence_a_lead_is_no_measurement_and_an_experiment_is_graded_as_soon_as_it_is_read.py',
               'the other half of what the same text teaches: what each kind of source can support, and that '
               'an experiment is graded as soon as it is read'),
              ('literature/lessons/literature_grading_instructions/grading_section/a_model_that_sees_a_form_only_as_a_schema_is_given_a_worked_example_and_told_that_null_is_for_what_the_source_does_not_state.py',
               'the entry of printed quantities, the part of the section the schema cannot show'),
              ('literature/lessons/literature_task_families/family_tasks/each_family_has_its_own_instruction_shown_only_when_its_reader_is_offered.py',
               'the instruction of each reader family, and when it is added to this section'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               "the grader's closed form and nine cells that this instruction is generated from and read "
               'beside'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading_inputs/read_assay_grading_inputs/a_held_cell_or_printed_number_enters_the_common_sheet_as_one_operand_routed_by_its_quantity_keeping_its_limits_origin_and_measurements.py',
               'how code holds a received cell to the kind its quantity belongs to, and the two crossings it '
               'allows')]}
