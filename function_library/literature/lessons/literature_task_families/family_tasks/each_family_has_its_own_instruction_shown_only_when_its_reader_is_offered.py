LESSON = {'topic': 'Each family of measurement carries its own instruction for the model, registered once with its '
          "store and shown only when that family's reader is offered",
 'use_when': 'giving a model the instruction for filling one kind of measurement sheet among many, without '
             'showing it the instructions of sheets it cannot fill in this Episode',
 'files': ('task.py', 'episode.py'),
 'says': 'ROWS registers every family once: its cell namespace (literature_<family>_cells), its instruction '
         '(the TASK text of literature_<family>_prompt.py), its store module and repository class, the '
         'commission field that asks for its components (requested_<family>_components) and the name of its '
         "population tool. family_tasks(tools) gives, once per family and in table order, '<namespace> "
         "(<tool>): <TASK>' for each family whose tool is among those offered, with a scope note added for "
         "the two families that need one; family_row(namespace) gives one family's entry. grading_section "
         "places these after the grader's own instructions. The experimental activity head calls it with no "
         'tools, so no family instruction is shown there, and its grader takes printed numbers directly.\n'
         "What a family's instruction says. Each is written for one kind of sheet and kept apart from the "
         'numerical contract and the readers. The instructions of the families that read a printed '
         'measurement share a manner: identify the actual organism, molecule, construct, preparation, '
         'system, conditions and endpoint; take the number with its unit, its spread and its count, each '
         'with its own meaning; keep apart the quantities the family must not merge (a competition IC50 and '
         'a direct Kd; a physical preparation count and a statistical n); do not invent a reference arm, a '
         'zero or a relationship the source does not state; and nominate what to use, leaving validation, '
         'unit conversion and arithmetic to the deterministic functions. Each then names the misreadings '
         'particular to its quantity (a higher Km is not automatically stronger affinity; a WT label may '
         'mean a tagged copy put back on a plasmid; an interval average is not an initial rate). Not every '
         'family reads a measurement that way: the instruction of the across-experiment total states its '
         'arithmetic exactly (sums for reliability, validity and the overall score, maxima for relevance and '
         'attribution, missing values kept missing and a partial total labelled partial).\n'
         'Why: a model is shown what steers its choice and nothing else, and too much shown is a fault; an '
         'instruction for a sheet it cannot fill in this Episode steers nothing.\n'
         'Fixed numbers: none; the table order only orders the text.',
 'leads_to': (('literature/lessons/literature_assay_prompt/literature_assay_prompt/the_instruction_of_a_family_of_measurement_settles_what_each_reading_is_before_any_number_names_its_look_alikes_and_leaves_the_numbers_to_code.py',
               "the one manner every family's instruction is written in, step by step, and the look-alike "
               'quantities each family names, for writing the instruction of a new family'),
              ('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               'the grading text these instructions are placed in, whose kinds and questions are generated '
               "from the grader's own declaration"),
              ('literature/lessons/literature_rate_observation_prompt/legacy_task_relevant/an_instruction_for_one_family_of_sheets_is_wanted_in_a_go_when_the_state_shows_the_family_requested_or_answered.py',
               "the other way to decide which family's instruction is shown: a test on the state that can "
               'change from one go to the next, where this table decides once by the tools offered'))}
