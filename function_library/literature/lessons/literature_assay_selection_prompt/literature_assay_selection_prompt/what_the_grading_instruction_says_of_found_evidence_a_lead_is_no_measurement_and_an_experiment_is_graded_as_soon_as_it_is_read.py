LESSON = {'topic': 'What a grading instruction tells the model about what it finds: what a source says about itself '
          'is a lead and only its measurements are evidence; an experiment is graded as soon as it is read, '
          "with what is established, and graded again as more comes; 'nothing applicable' is said only of "
          'material examined',
 'use_when': 'writing the part of an instruction that sends an Episode to find and grade evidence through '
             'papers and public databases, so that identifiers, record counts and provider labels are used '
             'to find experiments and are not taken for them, grading is neither skipped nor put off in '
             'favour of more reading, partial evidence still gives a sheet, and a failed search is not '
             'reported as an absence of experiments',
 'files': ('task.py', 'credit.py'),
 'says': 'Point. The grading instruction tells the model what each thing it finds counts for and when it is '
         'graded. What a source says about itself is a lead; what its measurements say is evidence. And an '
         'experiment found is graded at once, from the operands the source supports, and graded again when '
         'more is found; the one reason not to grade is that material actually examined holds no applicable '
         'experiment or result, and then that reason is kept, tied to the examined bytes.\n'
         'Leads and evidence, as the selection text states them. Database descriptions and citation scopes '
         'guide discovery; source measurements support the assessment. The names, organisms and citation '
         'counts a sequence-identity lookup returns are publication leads, and several records can share one '
         'sequence, so the organism stays ambiguous until the assayed construct and preparation are read in '
         'the acquired source. Provider confidence labels, activity flags, database coverage and the number '
         'of variant rows supply no scores and no independent experiments. A paper and its database record '
         'may report the same measurement: one experiment identity, the measurement owned in common. '
         'Deposited processed scores are reported measurements with their own definitions and establish no '
         'fitted affinity, mechanism or sampling model; for variant assays the measured phenotype, reference '
         'construct, normalization and controls are established first, and growth or abundance keeps its own '
         'functional resolution. A search hit or an identifier alone is a discovery lead, an unavailable '
         'source is a failure to acquire, a missing match leaves discovery unresolved, and a zero-result '
         'page settles only its own query; none of these is a finding that no experiment exists. An '
         'unsupported reader or grader is a processing limitation, again not a finding of no evidence, and a '
         "reader's rejection of a layout does not show that the measurement is absent: the model picks the "
         'reader made for that representation.\n'
         'Sequence-only input. The supplied sequence is the molecule; its experimental papers are still to '
         'be found. The text describes each discovery operation by what it returns: the identity lookup by a '
         'checksum of the protein with complete equality verified; the citations of a record with their '
         'scopes; the scan of acquired text, which keeps byte locations while normalizing case, whitespace, '
         'numbering and soft hyphens, and leaves a hard hyphen for the model to confirm as layout from its '
         'context. Publication search works on indexed words, so a sequence fragment can cross printed '
         'boundaries: several informative fragments, then verification with the reader. Database results are '
         'received sources in the same workflow as papers: their native records and authenticated '
         'measurement selectors are exposed, and a selector can be given to the grader directly, so the '
         'number is read from the retained provider bytes.\n'
         "Grading comes with reading. Both texts of the section say it, the selection and the grader's "
         'filling instruction: grading is required for every relevant experiment, not a follow-up; the model '
         'selects the grader, establishes the source-anchored experiment and assertion, uses the readers for '
         'the operands available and saves a first partial sheet before widening the investigation, and does '
         'not keep rereading or searching instead of grading an experiment in hand. Missing controls, '
         'uncertainty, predictions, target correspondence or an overall value not yet worked out stay '
         'explicit unknown or unavailable parts of the grading; they never allow skipping it or inventing an '
         'operand. Negative and contradictory results are graded too. Metadata-only preparation (entities, '
         'terms, contexts, candidate hypotheses) needs no grading.\n'
         'How the grader holds a partial grading (the same in the grader of both kinds of evidence). An '
         'operand the source does not state is null and kept as not selected, not defaulted. Every cell of '
         'the sheet exists; one whose operands are missing or whose questions are not answered supported has '
         'no value, status unavailable and the reasons. Which questions a cell rests on is fixed: the '
         'measured effect on none; the variance and the precision on variance correspondence; the recovery '
         'deviation on calibration; the attributed fraction on measurement identity and attribution; the '
         'condition response on measurement identity and condition scope; each prediction error on the '
         "kind's questions except variance correspondence and sampling basis; the log evidence ratio on all "
         'of them, the variance cell and both prediction errors. A question the grader permits to be not '
         'applicable for the quantity is not asked of that cell (save product identity for an endpoint '
         'amount, which is still asked). So one unknown answer leaves exactly the cells that rest on it '
         'unavailable, and the others stand. An unavailable value is not a zero: it has no number. The '
         'grading states what is established and judges nothing; how much an incomplete experiment is worth '
         'belongs to the subscoring sheet above.\n'
         'Which sheet stands. The experiment reference identifies the experiment: another experiment is '
         'another instance of the template, a repeated representation (a second table, a revised extraction, '
         'a paper and its database record) keeps the original reference and is not independent evidence. A '
         'new grading of the same experiment, assertion, kind, quantity kind and measured effect replaces '
         'the current sheet and the earlier stays saved; a grading of another quantity of the same '
         'experiment is a sheet of its own and withdraws nothing; complementary assays and disagreements are '
         'all kept. The sheet above combines one component of each experiment for each metric.\n'
         'How the commit carries it. The reasoning commit has an evidence_processing part with two kinds: '
         'graded, required whenever the commit records an applicable experiment or result, an observation, '
         'an assessment or a conclusion about function, each grading the JSON encoding of the chosen '
         "grader's arguments linked to the assay and the hypothesis the records name (@alias for records "
         'made in the same action, existing identifiers reused); and no_applicable_evidence, with the exact '
         'examined source witnesses and the reason, which may hold no assessment or conclusion and keeps any '
         'raw observation inside the examined spans. A commit without the part may hold only metadata '
         'preparation: one that records an observation, an assessment, an annotation update, an '
         'interpretation account or an original result (an assay or a literature result) without it is '
         'refused (applicable_evidence_requires_grading). Each grading is matched to the records by the '
         'experiment and hypothesis they already name, so the model keeps no second list of the same links. '
         'The text tells the model what the host then does: it saves the interpretation and the sheet '
         "together before credit is observed, refuses an ungraded interpretation, saves a grader's or "
         "reader's sheet even when no cell was asked back, and on saving or revising a sheet updates the "
         'subscoring and scoring sheets above it, so the model is told not to choose an action merely to '
         "copy or refresh scores. Which choice to make is the model's; that every graded record has a sheet "
         "is the code's, so credit never waits on the model remembering a separate step.\n"
         'What the text names and the reader is not given. The discovery and database operations are typed '
         'by name (an identity lookup, a references read, a scan, a search and a read for each of five '
         'experimental providers), and nothing compares them with what the reading Episode is offered. The '
         'head of the experimental-activity evidence, which is shown this text, runs no provider search and '
         'reads no paper: of its registry it is offered only the reading of records it holds '
         '(ROLE_REGISTRY_NAMES), and the literature Episodes below it do the finding. The text itself '
         "carries the correction: the current Episode's operation catalog, operation contracts and "
         'child-role descriptions define the choices, the model selects from those, narrower investigations '
         'are given the experimental question and what is needed to answer it, and a quantity no available '
         'operation can supply is reported as a specific unresolved requirement beside the useful results. A '
         'designer who writes one text for several Episodes names the catalog as what decides, so a typed '
         'list is read as a description and not as an offer.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/literature_assay_selection_prompt.py',
              "A105_ASSAY_SELECTION_TASK: the paragraphs from 'When a reason action records' to 'Readers and "
              "graders automatically save', and those on sequence-only input, the scan, the experimental "
              'databases and repeated representations'),
             ('literature/experimental_activity_evidence_literature_assay_grading_prompt.py',
              'ASSAY_GRADING_TASK, its second paragraph: grading required, a first partial sheet, regrading '
              'the same experiment, a repeated representation tied to its original'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_prompt.py',
              'the same paragraph, word for word'),
             ('literature/literature_grading_instructions.py',
              'grading_section: both texts are shown in one section, so the model reads the rule in each'),
             ('literature/experimental_activity_evidence_literature_assay_grading.py',
              'grade_assay: unavailable cells with their reasons, and which questions each cell rests on'),
             ('literature/evolutionary_history_evidence_literature_assay_grading.py',
              'grade_assay, the same code: the same cells rest on the same questions'),
             ('literature/literature_required_grading.py',
              'action_schema and execute: the two kinds of evidence_processing and the refusals that make an '
              'ungraded interpretation impossible'),
             ('literature/experimental_activity_evidence_literature_assay_grading_storage.py',
              'the sheet saved whether or not a cell is requested; family() makes a regrading replace the '
              'current sheet'),
             ('literature/experimental_activity_evidence_literature_aggregation_storage.py',
              'OPERATION_DESCRIPTION: the sheet above uses one component of each experiment for each metric'),
             ('records/experimental_activity_evidence_experimental_database_records.py',
              'the database_measurement selector a database record exposes, which the grader can take as its '
              'effect'),
             ('readers/experimental_activity_evidence_experimental_database_measurements.py',
              "the reading of that selector's number from the retained provider bytes"),
             ('readers/source_sequences.py',
              'the scan the text describes: byte locations kept, hard hyphens left for the model to confirm'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'ROLE_REGISTRY_NAMES and offered: what the head that reads this text is really given'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grade_reasoning: the commit with evidence_processing is filled here, with the section in its '
              'description')),
 'leads_to': [('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               'how the same text is assembled by code, and why the kinds and questions it shows are '
               "generated from the grader's own declaration"),
              ('literature/lessons/literature_required_grading/execute/an_interpretation_is_committed_in_one_answer_with_the_gradings_of_its_evidence_and_saved_with_their_sheets_or_refused_whole.py',
               'the code that refuses an ungraded interpretation and saves an interpretation with its '
               'gradings in one transaction'),
              ('literature/lessons/evolutionary_history_evidence_literature_assay_grading/grade_experimental_measurement/one_experiment_on_a_common_sheet_of_nine_cells_each_from_what_it_names_with_a_log_evidence_ratio_only_under_a_declared_model.py',
               "the grader's sheet of nine cells, each empty with its reasons where an operand or a verdict "
               'is missing, which is how a partial grading is held'),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading_storage/LiteratureAssayGradingRepository/the_grading_store_saves_each_sheet_once_keeps_one_current_sheet_per_experiment_effect_and_hands_up_only_the_cells_asked_for.py',
               'what makes one grading the current sheet of its experiment and effect while earlier ones '
               'stay saved'),
              ('literature/lessons/experimental_activity_evidence_literature_sheet_updates/publication/saving_a_sheet_refreshes_what_was_calculated_from_it_by_code.py',
               'the automatic refresh of the sheets above a saved one, which the text tells the model not to '
               'do by hand'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/graded_by_code_on_the_go_that_brings_it.py',
               'the Episode shown this text: how what a child brings back is graded by code on the go that '
               'brings it, so credit never waits on a choice')]}
