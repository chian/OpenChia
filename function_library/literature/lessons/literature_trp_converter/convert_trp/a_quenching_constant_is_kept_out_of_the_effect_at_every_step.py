LESSON = {'topic': 'A constant that reads like the binding constant but is another quantity is asked for in its own '
          'field, kept apart in the record, never taken for the constant by the grader, and not carried as '
          'the effect by the converter',
 'use_when': 'a method reports two constants that look alike but mean different things (a dissociation '
             'constant, and a quenching or half-maximal constant that depends on the method), and the '
             'evidence is about only one of them, so that putting the wrong number in the effect would score '
             'a different quantity',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_trp_extraction.py',
              "MEANING['kd'] and MEANING['ksv']: the Stern-Volmer constant is 'not a dissociation constant "
              "and is never put in the kd field'; MEANING['fit_model']: the model named in words, never "
              'worked out from the form of an equation'),
             ('literature/literature_trp_record.py',
              "QUANTITIES holds ksv in 'M^-1', apart from kd (UNITS); FIT_MODELS holds 'stern_volmer'"),
             ('literature/literature_trp_grader.py',
              "CONSTANTS = ('kd',): the reported constant is the KD only; _fit_model returns conflicting "
              'with stern_volmer_fit_gives_ksv_not_kd and the references of the KD and of Ksv'),
             ('literature/literature_trp_criteria.py',
              'the Terms paragraph and the fit_model question: a Stern-Volmer fit gives Ksv, not a KD'),
             ('literature/literature_trp_converter.py',
              '_binding_constant, convert_trp (the three reasons the effect stays empty), _variance, '
              '_judge_incubation')),
 'leads_to': (('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               'the seven titrations in solution this method is one of: the regime questions they share, '
               "each judged against the paper's own constant, and what each readout adds"),
              ('literature/lessons/experimental_activity_evidence_literature_assay_grading/grade_assay/a_converter_puts_one_kind_onto_the_common_sheet_of_its_class.py',
               "what every kind's converter does the same way: the combining rule, the effect and its "
               'variance, the null reasons, the stated-result path')),
 'says': 'In a fluorescence titration the Stern-Volmer constant Ksv is the slope of the quenching plot, a '
         'quenching efficiency, static (a complex is formed) or dynamic (collisional); only a KD describes a '
         'complex. A paper may give a KD, Ksv alone, or a KD together with a curve fitted with the '
         'Stern-Volmer equation, whose fit gives Ksv and so makes that number no KD. The design keeps them '
         'apart at every step of the path.\n'
         'In the form, Ksv has its own field, in inverse molar units that no KD field offers, and the field '
         'of the KD says that a Stern-Volmer, quenching or half-maximal constant is not the KD unless the '
         "passage reports it as the KD. The fit model is a field of its own with 'stern_volmer' among its "
         'values, and the model is taken only when the passage names it in words, not worked out from an '
         'equation. In the grader the reported constant is the KD alone, and a fit model of stern_volmer '
         'makes the fit_model question conflicting, with the references of both constants. In the converter, '
         'the effect is the KD only when a KD is given as a point value and its fit was not the Stern-Volmer '
         'one (_binding_constant); otherwise the effect stays empty with a reason that names which case it '
         'is: the KD was fitted with the Stern-Volmer equation, only a Stern-Volmer constant is given, or no '
         "KD is given as a point value. With no effect there is no variance, and the experiment's stated "
         "yes/no result stands as the statement. The incubation, which is judged on the paper's own binding "
         'constant, is unknown with no such constant; the judgements of the series and of the protein still '
         'read the KD number that was given.\n'
         'Take this path wherever a method has a number that looks like the target quantity and is not: ask '
         'for it in a field of its own, keep its unit apart so that it cannot be mistaken, let the grader '
         'name the cases where a fit makes the number something else, and leave the effect empty with a '
         'named reason rather than carry the look-alike. Nothing here is a fixed number.'}
