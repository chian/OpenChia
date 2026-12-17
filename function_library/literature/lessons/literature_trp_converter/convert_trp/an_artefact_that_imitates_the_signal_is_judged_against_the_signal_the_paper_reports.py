LESSON = {'topic': 'An artefact that can make the signal with no binding at all is judged on its own size and, in '
          'addition, on the share of the signal the paper reports that it would explain',
 'use_when': 'grading a measurement whose readout can be lowered or raised by something other than the thing '
             'measured (light absorbed by the ligand, dilution of the protein by the added ligand), when the '
             'paper may leave the artefact uncorrected but gives its size, and an absolute limit alone would '
             'pass a case where the artefact accounts for the whole signal',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_trp_converter.py',
              '_judge_absorbance, _judge_dilution, _with_artefact, _artefact_over_quench, '
              '_inner_filter_loss_percent, _dilution_loss_percent; MAX_UNCORRECTED_ABSORBANCE, '
              'ABSORBANCE_ZERO_AGREEMENT, MAX_UNCORRECTED_DILUTION_PERCENT, DILUTION_ZERO_AGREEMENT_PERCENT, '
              'ARTEFACT_FULL_OVER_CHANGE, ARTEFACT_ZERO_OVER_CHANGE'),
             ('literature/literature_trp_grader.py',
              '_inner_filter and _dilution: a stated correction is supported; otherwise the number the paper '
              'gives (ligand_absorbance, added_volume_percent) is recorded with its references; the change '
              'and its references are recorded by _signal_amplitude'),
             ('literature/literature_trp_criteria.py',
              'inner_filter and dilution: the rule in words and the six and five cases they return'),
             ('literature/literature_trp_record.py',
              'ligand_absorbance (the largest the passage gives), added_volume_fraction, fluorescence_change '
              'and change_direction')),
 'leads_to': (('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               'the titrations in solution whose shared regime questions these two readout checks are added '
               'to, and the order in which the grader settles them: a stated correction, else a stated '
               "number, else a stated 'not corrected'"),
              ('literature/lessons/literature_populated_grader/literature_populated_grader/the_judge_of_a_kind_makes_researched_values_gradual.py',
               'why each researched value is a ramp, and the questions asked of each')),
 'says': 'When the paper does not state that the artefact was corrected but gives its size, the grader '
         'records the number and the converter judges it twice, and the weaker degree counts. The absolute '
         'judgement asks how large an uncorrected artefact is generally tolerable: for the inner filter, '
         "linear in the ligand's absorbance from 0.05 (full: the correction factor 10^((A_ex + A_em) / 2) is "
         'about 6 percent at 0.05 and 12 percent at 0.1, as large as the smallest usable signal) to 0.3 '
         '(none, conflicting: an uncorrected measurement loses 29 percent of its fluorescence when the '
         'ligand absorbs 0.3 at one wavelength, half when it absorbs 0.3 at both, more than most binding '
         'changes); for the dilution, linear in the total volume added over the starting volume, from 5 '
         'percent (full: the fluorescence falls by the same percentage) to 50 percent (none, conflicting: '
         'the protein is diluted by a third or more).\n'
         "The relative judgement asks how much of the paper's own quenching the artefact alone would "
         'produce. The fluorescence an uncorrected inner filter removes at an absorbance A is 100 x (1 - '
         '10^(-A / 2)) percent, taken as if the other wavelength did not absorb, which is the smallest loss '
         'the recorded absorbance allows (the record keeps only the larger absorbance); the dilution removes '
         'v / (100 + v) percent for v percent added. The ratio of that loss to the change the paper reports '
         'is full agreement at 0.2 or below and none, conflicting, at 1 or above, linear between. The end '
         '0.2 is the 1 percent at which the signal-size standard puts the reading noise of one measurement '
         'over the 5 percent it takes as the smallest fully usable change: an artefact no larger than a '
         'fifth of the signal is within noise the standard already accepts and leaves the binding change '
         'readable. The end 1 is where the artefact explains the whole change, so a ligand that does not '
         'bind, or the dilution alone, would show the same quench.\n'
         'Why both: the absolute ramp alone scored an absorbance of 0.1, uncorrected, beside a 10 percent '
         'quench at 0.8, although the inner filter alone removes at least 10.9 percent and so accounts for '
         'the whole quench; with the relative judgement added it is conflicting, and beside a 15 percent '
         'quench it falls from 0.8 to 0.34. A dilution of 10 percent uncorrected beside an 8 percent quench '
         'removes 9.1 percent, more than the whole quench: conflicting, where the absolute ramp alone gave '
         '0.89. The relative judgement applies only where the paper states a quenching of a stated size: a '
         'loss cannot make an enhancement, so an enhancement, a change whose direction is not stated and a '
         'change that is not stated get the absolute ramp only (an unstated direction is not assumed). The '
         'references of the change join those of the absorbance or the volume.\n'
         'Take this shape wherever an artefact of the readout can alone make the signal the experiment '
         'reports: judge the artefact against what is tolerable in general, and in addition against the '
         'signal the paper claims, so that the same artefact is mild beside a large signal and decisive '
         'beside a small one. The limits are settings inside scoring code that trade how strictly an '
         'uncorrected artefact is judged; no choice of an Episode turns on them.'}
