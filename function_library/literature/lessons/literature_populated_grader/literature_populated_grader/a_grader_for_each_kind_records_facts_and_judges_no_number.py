LESSON = {'topic': 'A hand-built grader for each kind of experiment: it records what the source states of one '
          'experiment, decides only what the source itself answers, and compares no number with a limit',
 'use_when': 'many kinds of experiment or measurement bear on one question, each needs checks of quality by '
             'its own standards, and what a source reports must be kept apart from how good it is, so that '
             'the judgement can be read, corrected and given by degree in one other place',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_*_grader.py',
              'grade_<kind>: one evaluating function per declared criterion, the native values, the support '
              'kept unjudged'),
             ('literature/literature_populated_grader.py',
              'GRADERS picks the grader by the kind the record names'),
             ('literature/literature_grader_record.py',
              "the merged record of one experiment is the grader's input")),
 'says': 'Each kind of experiment has its own grader, grade_<kind>(record) in literature_<kind>_grader.py, '
         "written by hand to that method's own standards and sharing no grading logic with another kind. "
         'GRADERS in this file maps the kind a record names to its grader, so code, never a model, picks it. '
         'Its input is the record of one experiment in one source (every extraction of that experiment '
         'merged); it gives back, for each criterion its kind declares, a status (supported, unknown, '
         'conflicting or not_applicable) with the references of the quoted spans it rests on, the reason '
         "code that decided it, and 'native': the values kept for the converter. The grader extracts "
         'information about the experiment; judging how good the experiment is belongs to the sheet side, '
         'the converter of the same kind. So it holds no limit that judges goodness. Where a criterion would '
         'compare a number with a limit (how many points a curve has, a ratio of two stated values, the gap '
         'between two estimates that should agree, a deviation from an expected value) the grader works the '
         'number out from the stated values by exact arithmetic, records it in native with the references of '
         'the quotes it rests on, and returns unknown with a reason ending in _recorded_for_the_sheet; it '
         'may record a percent deviation to make the comparison plain, never the limit. What it does decide '
         'is what the source answers itself: a fact the source states as no (a control not done, replicates '
         'not independent, a stoichiometry fixed by the analyst) is conflicting, because the paper itself '
         'shows the standard is not met; silence is unknown, never no and never yes. The facts of one '
         'criterion follow one shared rule (any no is conflicting, else any unknown is unknown, else all '
         'not_applicable is not_applicable, else supported); where either of two controls is enough, one yes '
         'supports. A check that cannot apply to this record (an injection count for a single-injection '
         'titration, a reporter fold when growth is the read-out) is not_applicable with its reason. A '
         "supported or conflicting answer carries its span references; most kinds' graders raise a "
         'ValueError when one would be built without them (spr, itc, bli, gci, fp, fret and trp do not check '
         'this); unknown and not_applicable carry none. Beside the criteria the grader keeps, unjudged: the '
         'quote support of the fields each criterion reads (criterion_supports), every quantity as stated, '
         "and the kind's own stated yes/no result (the paper saying it saw binding, conversion, transport or "
         'a product above its own control) with its spans and support, which no criterion reads and the '
         'converter uses only when no measured effect is stated. One evaluating function per criterion, in '
         "the order of the kind's criteria file, keeps the grader checkable against its declaration line by "
         'line. The other obvious design, a grader that also applies the limits, puts the judgement where '
         'experts cannot find and correct it, and makes every near miss all or nothing: an experiment just '
         'short of a limit would count like one far beyond it, where the right answer is strong partial '
         'credit, which the sheet side gives. A grader holds no fixed number but exact unit factors (a '
         'percent to a fraction, megaohm to gigaohm), kept in it or in its criteria file and marked fixed by '
         'definition; they decide nothing.',
 'leads_to': (('literature/lessons/literature_itc_criteria/literature_itc_criteria/one_readable_declaration_of_what_a_grader_asks.py',
               'the declaration a grader is checked against line by line: each question, what it reads, its '
               'rule and every status it can give'),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               "the other half: the converter's judge that takes each number recorded for the sheet and "
               'judges it against researched values made gradual'),
              ('literature/lessons/literature_quote_support/apply_support/how_directly_a_quote_states_a_value_is_kept_unjudged_by_the_grader_and_lowers_only_the_degree_on_the_sheet.py',
               'the support words the grader keeps unjudged beside each criterion, and where they lower a '
               'degree'),
              ('literature/lessons/literature_pulldown_converter/convert_pulldown/a_check_that_can_only_lose_a_signal_weighs_on_a_negative_result_and_never_on_a_positive_one.py',
               'where the shared rule for yes or no facts is departed from: a check that can only lose a '
               'signal weighs on a negative result only'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/from_a_raw_result_to_a_score_grader_subscoring_sheet_scoring_sheet.py',
               'the path this grader is the first step of: grader, subscoring sheet, scoring sheet'))}
