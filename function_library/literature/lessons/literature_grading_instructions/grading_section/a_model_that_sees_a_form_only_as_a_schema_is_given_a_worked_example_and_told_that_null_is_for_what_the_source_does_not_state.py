LESSON = {'topic': 'A model that reaches a form only as a schema inside a JSON-encoded string is given a worked '
          'example of its awkward entry and told that null is for what the source does not state, never for '
          'a number it did not enter',
 'use_when': 'writing the instruction for a form whose entries name exact bytes of a source (a number and '
             'the unit printed after it), where the form reaches the model only as a schema inside the '
             'description of an encoded string, and where an empty value must not become a way of skipping a '
             'measurement the source states',
 'files': ('credit.py', 'task.py'),
 'says': 'Point. QUANTITY_ENTRY, the part of the grading section that says how a quantity is entered, does '
         'three things the schema cannot. It lists the keys of the encoded arguments and the nine quantities '
         'each as one operand or null. It gives one worked example of the one entry that is awkward to get '
         'right, a number printed directly followed by its unit. And it says what null means.\n'
         'Why it is there. The argument object reaches the model only as a JSON schema inside the '
         'description of an encoded string, and the entry of a printed number (byte witnesses and the '
         'character positions of the number inside the witness) has no example there. Without an example and '
         'a meaning for null, a model can read every number of a table and still enter every quantity as '
         'null. So the instruction supplies the example and the meaning.\n'
         'What null means. Null says that the examined source does not state that quantity for this '
         'experiment. It is never a shortcut for a quantity the Episode has read: every one of the nine that '
         'the examined bytes state is to be entered, and a sheet whose quantities are null although the '
         'bytes print them is a wrong grading, not a partial one. The same holds for the interpretations: '
         'unknown is for a criterion the source does not settle, supported or conflicting for one it does, '
         "each with the anchored reference that shows it. The code's own comment gives the rule this "
         'follows: a missing measurement is graded partial or unresolved, and a measurement the source '
         'states is not missing.\n'
         'The worked example. A quantity printed as a number followed by its unit is entered as a source '
         'number that names bytes and never carries a typed value: a witness (the source, the representation '
         'and a byte interval that contains the number, such as the printed phrase), the positions of the '
         'number inside that witness (counted from its first character), the unit as its own byte interval '
         'directly after the number with only whitespace between, and the origin (reported for a value the '
         'source reports, proposed for one it only proposes, synthetic for a constructed value). The text '
         "works one case through: a located match of 'activity 4.2 U/mg' at bytes 2310 to 2327 gives number "
         'positions 9 to 12 and a unit at bytes 2323 to 2327. Offsets are taken from a match of the locating '
         'tool or from the start offset of a read window of plain ASCII, and are not guessed. The numbers of '
         'the example are an illustration, not settings.\n'
         'What it tells the Episode to do on a failure. An operand the host cannot read comes back as an '
         'invalid outcome naming the field; the Episode corrects that operand and commits again and does not '
         'replace it by null. A reason that fails saves nothing and earns nothing, and its outcome names the '
         'error. Every observation, assessment and new assay or result row of a commit must be covered by a '
         'grading of the same commit, an experiment that already has a reference record uses it, and a label '
         'must occur literally in the bytes of its anchor, so the Episode chooses the anchor first and '
         'copies the label from inside it.\n'
         'A designer takes from it: where the form reaches the model only as a schema, show one exact '
         'example of the entry that is hard to produce, say what the empty value means, and tell the Episode '
         'to correct what the failure names and not to leave it out.\n'
         'Fixed numbers: none.',
 'seen_in': (('literature/literature_grading_instructions.py',
              'QUANTITY_ENTRY and GRADING_HEADING, the two constants of the section before the selection'),
             ('literature/experimental_activity_evidence_literature_assay_grading_prompt.py',
              'ASSAY_GRADING_TASK, which follows this part in the section and restates the operand rules '
              'where the model must choose'),
             ('episodes/gene_annotation/experimental_activity_evidence/credit.py',
              'grade_reasoning: where the section is shown to the Episode that fills the grading')),
 'leads_to': [('literature/lessons/literature_grading_instructions/grading_section/the_grading_instruction_is_built_from_the_graders_own_declaration_so_the_kinds_and_questions_it_shows_are_the_ones_the_form_takes.py',
               "the whole section this part belongs to, and how it is assembled from the grader's own "
               'declaration'),
              ('literature/lessons/literature_assay_selection_prompt/literature_assay_selection_prompt/what_the_grading_instruction_says_of_found_evidence_a_lead_is_no_measurement_and_an_experiment_is_graded_as_soon_as_it_is_read.py',
               'how a partial grading is held, which is why a missing measurement is not a reason to leave a '
               'stated quantity null'),
              ('literature/lessons/experimental_activity_evidence_literature_contract_error/ExperimentalContractError/a_refusal_names_its_code_and_its_field_and_goes_back_as_feedback_never_as_a_grade.py',
               'what the invalid outcome naming the field is, and how it reaches the Episode on its next go '
               'so it corrects that one operand')]}
