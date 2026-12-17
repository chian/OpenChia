LESSON = {'topic': 'A limit is made relative to what the paper states (its own scatter, detection volume and '
          'brightness), falling back to fixed ends when it states none',
 'use_when': 'judging a count, a concentration or a time where the right limit depends on a quantity the '
             'paper may state (how noisy its repeated measurements are, how large its measuring volume is, '
             'how bright its label is), and one absolute limit would misjudge a quieter, a larger or a '
             'brighter system',
 'files': ('task.py', 'credit.py'),
 'seen_in': (('literature/literature_fcs_converter.py',
              '_judge_diffusion_change, _judge_particle_number, _judge_labelled_concentration, '
              '_judge_acquisition, _acquisition_needed_s, _log_window_degree and the constants beside them'),
             ('literature/literature_fcs_grader.py',
              '_diffusion_change records diffusion_time_scatter; _labelled_range records '
              'particle_number_used (derived when worked out from the volume) and count_rate_kHz; '
              '_acquisition records the total, the brightness and the free diffusion time, each with its '
              'references'),
             ('literature/literature_fcs_criteria.py',
              'the rule of diffusion_change, labelled_range and acquisition: what each records for the '
              'sheet'),
             ('literature/literature_fcs_record.py',
              'free_diffusion_time_spread, detection_volume, brightness, particle_number: the quantities the '
              'form asks for so that the limits can be relative'),
             ('literature/literature_bli_converter.py',
              'the same move for a signal against the baseline noise the paper states, and a loading against '
              'the mass of the loaded partner')),
 'leads_to': [('literature/lessons/literature_fp_converter/convert_fp/a_binding_constant_from_a_titration_in_solution_is_judged_by_the_same_regime_questions_against_the_papers_own_constant.py',
               'the other judgements of this kind, the regime questions it shares with the other titrations '
               'in solution, and every fixed number'),
              ('literature/lessons/literature_spr_converter/convert_spr/a_constant_read_from_a_sensor_surface_is_judged_by_its_series_its_own_numbers_and_the_noise_and_mass_the_paper_states.py',
               'the same design for a surface method, whose limits are made relative to the noise and masses '
               'the paper states'),
              ('literature/lessons/literature_emsa_converter/convert_emsa/a_time_and_an_excess_are_judged_against_what_the_paper_never_states.py',
               'the other circumstance, where the quantity a check turns on is one the paper never states, '
               'so a range of plausible values stands in for it')],
 'says': 'Three judgements here read a quantity that the paper may or may not state, and the grader records '
         'that quantity beside the number, with its references, so that the limit can be made relative to '
         'it. Where the paper states nothing, the researched fixed ends stand unchanged.\n'
         'The diffusion change. The ratio of bound to free diffusion time is full from 1.3 and none at 1.0. '
         'When the paper states the spread of the free diffusion time, the grader records the scatter '
         '(spread over the free time) and the full-credit ratio becomes 1 + (1.3 - 1) x max(scatter, 0.10) / '
         '0.10. The reason is the error of a fraction bound, about scatter over (ratio - 1): the ratio that '
         'keeps the committed error grows with the scatter. The stated scatter can only raise the '
         'requirement and never lower it below the typical ten percent, because a few repeats on one sample '
         'understate the scatter between preparations.\n'
         "The labelled partner's range. The amplitude of a correlation curve is the inverse of the number of "
         'molecules in the measuring volume, so the labelled partner must hold a few molecules there: too '
         'few and too few passages are averaged (a rare bright impurity weighs as much as the sample), too '
         'many and the amplitude is lost in background, afterpulsing and laser noise. The judge takes the '
         'particle number the paper states; or, when it states the labelled concentration and the detection '
         'volume, works it out (nM x fL x 0.6022) and marks it derived; or, with only a concentration, '
         'judges the concentration against a window that assumes a confocal volume of about half a '
         'femtolitre. Full credit from 0.1 to 10 molecules (0.3 to 30 nM), none at 0.01 and 100 (0.03 and '
         '300 nM), a decade beyond each end, and between them linear in the logarithm of the value, because '
         'both failures scale by factors of concentration and a threefold excess is as bad as a threefold '
         'shortfall. When the molecular brightness is also stated, the count rate (particle number x '
         'brightness) is judged against the linear range of the detector, full to 1 MHz and none at 10 MHz, '
         'again linear in the logarithm (a detector with a dead time of about 50 ns loses about 5 percent of '
         'the counts at 1 MHz and a third at 10 MHz), and the weaker of the two degrees counts. Without a '
         'brightness the count rate is not known and only the particle number is judged. Inside the window '
         'the verdict is supported with no degree; at or past the far end it is conflicting.\n'
         'The acquisition. The noise of a correlation curve falls with the square root of the time, so the '
         'degree is sqrt(total / needed), never conflicting; total is one measurement times its repeats (one '
         'repeat when the count is not given). What is needed is 60 s at the reference of a molecule '
         "crossing the volume in a millisecond with a brightness of 10 kHz, scaled by the paper's own free "
         'diffusion time (the curve has total over diffusion time independent samples) and by the square of '
         "the ratio of the reference's signal factor to the paper's, where the factor is m / (1 + m) with m "
         'the photons a molecule gives in one diffusion time (it saturates at about one photon, so a '
         'brighter dye then helps no more). A value the paper does not give is taken at its reference, so 60 '
         's then applies unchanged. A short total with the repeat count not given stays unknown, since the '
         'repeats may simply be unreported.\n'
         'The move to copy: where a researched limit would be wrong for a system that differs in a quantity '
         'the paper may state, have the grader record that quantity with its references and let the judge '
         'use it, keeping the fixed end for the papers that state nothing. A limit made relative may only '
         'move in the direction the reasoning supports (the scatter raises the ratio needed, never lowers '
         'it). Every number here is a setting inside scoring code that trades strictness for this method; no '
         "choice of an Episode turns on it. The half-femtolitre window and the detector's linear range are "
         'specific to a typical confocal set-up, which is why the volume and the brightness are used when '
         'stated.'}
