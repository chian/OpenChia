LESSON = {'topic': "The short description of a family's population operation, kept beside the family's instruction: "
          'one paragraph that says what the operation reads and from what received input, what it fills and '
          'keeps, and, last, what it never does or claims; in this library no code shows any of them to a '
          'model',
 'use_when': 'writing the few sentences that tell a model what an operation it can call will do with its '
             'request (which input it accepts, which cells it fills, which tempting readings of its output '
             'it rules out), as distinct from the longer instruction for filling the request',
 'files': ('task.py', 'episode.py'),
 'says': 'Point. Eleven of the instruction files of the families of measurement keep, beside the long '
         'instruction, a second text of one paragraph (<FAMILY>_OPERATION_DESCRIPTION; OPERATION_DESCRIPTION '
         'in the compiled-assay file). The instruction teaches the model what to establish when it fills the '
         'form; the description says what the operation does once called and what it does not. Each keeps '
         'one order: what is read, from what the Episode has actually received; what is filled; what is '
         'preserved (meanings, unknowns and conflicts, partial results, measurement identity); and what is '
         'ruled out, which closes eight of them. The active-site and completion-time descriptions close '
         'instead by naming the commission field and the cell namespace that come back, with what is ruled '
         'out in the sentence before; the depletion description closes with what stays unknown. What is '
         "ruled out restates the instruction's limits in few words and no examples (darkness is not "
         'occupancy; an inverse time is not activity retained; no target transfer or annotation credit), and '
         'each limit is something the code holds: the gel reader measures only the boxes it is given, keeps '
         'a negative corrected signal negative and labels the range across alternative boxes as a range of '
         'the choice of boxes.\n'
         'What a description adds, which most instructions do not say: what the reader accepts. A designer '
         'who builds an operation for a narrow input says there that it is narrow, so the model offers it '
         'only what it can take:\n'
         '- A reader bound to one layout names it, and the depletion and raw-replicate descriptions say '
         "outright that it is not general: the depletion reader's fixed workbook columns, with the row "
         'selectors (compound, submixture, time) said to be selectors and not kinds of assay; one time row '
         "of one figure's workbook sheet for the soluble-product balance, in exact decimal arithmetic, with "
         'its one-phosphate-per-transfer premise bound to the source; mapped CSV or TSV columns for raw '
         "replicates, 'not an arbitrary publisher-table parser'; publisher spreadsheet cells for the entries "
         'and curves.\n'
         '- A reader of pictures says what it does not do: the gel reader takes original 8-bit grayscale PNG '
         'or JPEG images and does no character recognition, image classification or axis extraction; the '
         'controlled-response image reader takes a linear mean-bar image through selected axes and bar '
         'regions, not character recognition, gels or arbitrary graphs, and its digitization bounds are not '
         'sampling uncertainty; the ratio reader takes an exact percentage written in the text or a literal '
         "nominated in the Episode's own image view, with regions given as [left, top, right, bottom] inside "
         'the view, and does no densitometry.\n'
         '- An operation with two branches names each branch with what it joins or reads: the compiled '
         "operation's within-assay branch (received measurement, calibration, amount, nuisance-control and "
         'uncertainty cells under their correction model) and its two-arm branch (native estimates against '
         'binding parameters, substrate concentrations and named model assumptions); the spreadsheet '
         "operation's row-labelled branch and its reported-curve branch.\n"
         '- What a parent may ask for: the controlled-response description says the parent chooses the '
         'returned component names and views in its assignment, exact component keys may narrow them, and an '
         'assignment that asks for none receives none.\n'
         '- What a variant reuses and what it needs: the summary-precision description reuses the plain '
         "kinetic selectors and its unit and count reading, gives a mean's precision without a central value "
         'from independent SD units, and marks its Student-t interval proposed, needing normality and the '
         'identity of the mean.\n'
         "Where it is used. No file of the library imports any of the eleven, and no family's store takes "
         'one as its own; what family_tasks shows is the instruction. The other design is the grading store, '
         'which sets its OPERATION_DESCRIPTION from its own prompt module (the lesson on that description). '
         'A designer who binds such an operation for an Episode shows the description where the operation is '
         'offered.\n'
         'Why it is kept apart from the code. It is guidance for what the model selects and offers, not a '
         "rule the code applies: changing it changes the selection guidance, not the reader's acceptance "
         'rules, the numerical values or the scoring formulas. So the limits are said here and a sentence '
         'can be tuned without touching what the code accepts.\n'
         'Fixed numbers. The 1e-12 named in the depletion description is the tolerance by which the '
         "calculator's exact subtraction must agree with the workbook's own reported differences, a larger "
         "disagreement refusing the sheet; it is automatic arithmetic checked against the source's "
         'arithmetic, takes no decision from an Episode, and the sheet records it (its reader also lists at '
         'most 32 rows of a compound and refuses unless that listing is complete, a guard on one lookup). '
         'The 95 percent of the summary-precision interval is a setting of the calculation; the model '
         'decides only whether an interval is wanted. The 8-bit grayscale formats and the region bounds are '
         "what the readers accept, the view's own width and height bounding a region.",
 'shows': 'from function_library.literature.literature_gel_prompt import GEL_OPERATION_DESCRIPTION\n'
          'from function_library.literature.literature_parent_depletion_prompt import '
          'PARENT_DEPLETION_OPERATION_DESCRIPTION\n'
          'from function_library.literature.literature_compiled_assay_prompt import OPERATION_DESCRIPTION\n'
          '\n'
          "for name, text in (('gel', GEL_OPERATION_DESCRIPTION), ('depletion', "
          "PARENT_DEPLETION_OPERATION_DESCRIPTION), ('compiled', OPERATION_DESCRIPTION)):\n"
          "    sentences = text.split('. ')\n"
          "    print(name, len(text.split()), 'words | starts:', sentences[0])\n"
          "    print('   ends:', sentences[-1])\n",
 'runs': 'python',
 'seen_in': (('literature/literature_gel_prompt.py',
              'GEL_OPERATION_DESCRIPTION: what is needed (selected regions of received original grayscale '
              'images), what is made (pixel summaries, corrected darkness, display fractions, contrasts, the '
              'range over alternative boxes) and what is ruled out, in that order'),
             ('literature/experimental_activity_evidence_literature_gel_calculations.py',
              "what the gel description's limits are in code: negatives kept, a direct contrast without a "
              'baseline, a range over alternative boxes that is not an interval'),
             ('literature/literature_kinetic_summary_precision_prompt.py',
              'SUMMARY_PRECISION_OPERATION_DESCRIPTION: reuses the plain kinetic selectors; precision '
              'without a central value; the 95 percent interval marked proposed with its conditions; '
              'repeated representations of precision one contribution'),
             ('literature/literature_parent_depletion_prompt.py',
              'PARENT_DEPLETION_OPERATION_DESCRIPTION: the fixed column layout named and said not to be '
              "general; the row selectors are not kinds of assay; the check of the workbook's own "
              'differences within 1e-12; the contrasts are dependent and not rates or yields; what stays '
              'unknown closes it'),
             ('literature/experimental_activity_evidence_literature_parent_depletion_calculations.py',
              'CHECK_TOLERANCE: the 1e-12 the description names'),
             ('literature/literature_stoichiometric_balance_prompt.py',
              'STOICHIOMETRIC_BALANCE_OPERATION_DESCRIPTION: one time row of one workbook sheet, exact '
              'decimal arithmetic, a premise bound to the source; no measured insoluble product, ratio '
              'uncertainty, attribution, reliability multiplier or credit'),
             ('literature/literature_rate_replicate_prompt.py',
              'RATE_REPLICATE_OPERATION_DESCRIPTION: mapped CSV or TSV only; readings averaged within units, '
              'then unit means equally; SD descriptive and SE conditional on the selected design; no '
              'arbitrary publisher layouts'),
             ('literature/literature_rate_observation_prompt.py',
              'RATE_OBSERVATION_UNION_OPERATION_DESCRIPTION: one operation, two branches (row-labelled '
              'entries; reported curve), each with what it reads and supplies; a native amount-rate Vmax is '
              'not kcat'),
             ('literature/literature_compiled_assay_prompt.py',
              'OPERATION_DESCRIPTION: one operation for two families, each branch named with what it joins; '
              'the model selects meanings and spans and never enters a value'),
             ('literature/literature_controlled_response_prompt.py',
              'CONTROLLED_RESPONSE_OPERATION_DESCRIPTION: the one comparison the route takes, what the image '
              'reader takes and does not, digitization bounds not sampling uncertainty, the components and '
              'views a parent names, and nothing for an empty request'),
             ('literature/literature_ratio_source_prompt.py',
              "SOURCE_RATIO_OPERATION_DESCRIPTION: text percentages or literals in the Episode's own views, "
              'the region form, a pair divided only on a common scale, unbuilt readers named as unbuilt and '
              'not as absence in the paper'),
             ('literature/literature_active_site_prompt.py',
              'ACTIVE_SITE_OPERATION_DESCRIPTION: the components filled and the meanings kept; no correction '
              'applied to rates; closes with the field and namespace returned'),
             ('literature/literature_completion_time_prompt.py',
              'COMPLETION_TIME_OPERATION_DESCRIPTION: the units read, the positive-duration conditioning, '
              'what an inverse ratio is not; closes with the field and namespace returned'),
             ('literature/literature_task_families.py',
              'ROWS registers the instructions only; no description is registered or shown'),
             ('literature/evolutionary_history_evidence_literature_assay_grading_storage.py',
              "the other design: OPERATION_DESCRIPTION is set from the grading prompt's description, so that "
              'store carries it as its own')),
 'leads_to': [('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               "the long instruction each description goes with, and the manner every family's instruction "
               'is written in'),
              ('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               "the other design: the grading store's operation description, which the store gives as its "
               'own, and the order it keeps'),
              ('literature/lessons/evolutionary_history_evidence_literature_gel_inputs/read_gel_inputs/a_gel_is_measured_from_boxes_the_episode_nominates_and_worked_out_into_display_fractions_that_say_nothing_about_molecules.py',
               'the picture reader whose limits the gel description states: boxes the Episode nominates, cut '
               'from the original pixels, worked out into display fractions'),
              ('literature/lessons/evolutionary_history_evidence_literature_rate_observation_inputs/read_rate_observations/a_table_or_workbook_is_read_by_code_from_the_places_the_model_names_and_a_fact_that_does_not_fit_refuses_the_read.py',
               'the readers bound to one table or workbook layout that the depletion, balance and replicate '
               'descriptions name')]}
