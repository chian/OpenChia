LESSON = {'topic': 'The uncertainty of levels read off a graph is kept as three separate things, the reading bounds, '
          'a supplied joint covariance propagated to first order, and the physical variability of the '
          'experiment, and none is made to stand in for another',
 'use_when': 'attaching uncertainty to a quantity computed from hand-read points: bounds from how precisely '
             'the points could be placed, a variance from a covariance that a source supplied, and the '
             "experiment's own variability or a published fit's uncertainty, which a graph cannot give and "
             'must not be made to',
 'files': ('task.py',),
 'says': 'Point: populate_endpoint_signal gives each amount up to two kinds of uncertainty, each with a name '
         "that says what it is, and never builds one from another. The calculator's own words are that "
         'manual reading bounds and optional joint uncertainty retain their separate meanings, and that '
         'physical covariance is never inferred from an enclosure or a supplied reading model; the '
         'instruction the Episode is given asks it to separate graph-reading resolution from physical '
         'experimental variability and from the uncertainty of a published fitted result, and says a missing '
         'covariance remains unknown.\n'
         "Reading bounds (lower and upper, with bound_kind 'manual reading enclosure, not a confidence "
         "interval' and the qualification that they are not a statistical interval). Each point may carry an "
         'enclosure, a low and a high row inside which the Episode places the true level. For an amount the '
         'bounds are the smallest and largest value over every corner of the enclosures of the points that '
         'amount uses, with the SAME initial level in numerator and denominator of a fraction, because one '
         "reading owns both. A fraction whose denominator's range includes zero has no bounds (reason "
         'reading_denominator_contains_zero). Where a point has no enclosure the amount is still given, '
         'without bounds and with the reason reading_enclosure_unreported; so a cell can be populated and '
         'still list a reason, which is then about its bounds. The bounds are rounded outward when written '
         'as floats, and exact fractions are kept beside them.\n'
         'Joint variance (the five variance cells, in squared units). Where a usable covariance file was '
         'supplied, the variance of each amount is J times the covariance times J transposed, first order, '
         'with J the gradient of the amount with respect to the three levels: (s, 0, -s) for the total, (s, '
         '-s, 0) for the corrected amplitude, (0, s, -s) for the additional one, and for the retained '
         'fraction ((b-t)/(a-t)^2, -1/(a-t), (a-b)/(a-t)^2), with the additional fraction its negative. A '
         'variance cell is filled only when its own amount is filled and the covariance is usable; it is '
         'otherwise empty with covariance_unreported (none named), covariance_unavailable (one named and '
         'refused when read) or covariance_status_unknown (variances declared unknown), together with the '
         'reasons of its amount. It carries the owners of the covariance and the conditions of its basis, '
         'whether the variances are known or estimated, and, where the origin is synthetic, a qualification '
         'and a condition saying the uncertainty is a scenario. Where every amount is filled and the '
         'covariance usable, the sheet also keeps the full 5 by 5 covariance of the five amounts, in exact '
         'fractions. Variance cells have no bounds.\n'
         'Physical variability. A covariance on the manual-reading basis describes the placing of the marks, '
         'so with it, or with none, every cell carries the qualification physical_covariance_unreported; '
         'only a covariance supplied on the physical basis, for the physical estimates of the levels, '
         'removes it, and the returned row calls that uncertainty a supplied physical estimate model. The '
         'uncertainty of a ratio the source itself published is not extracted.\n'
         'Where a covariance is not supplied, or is refused when read, the variance cells are empty and say '
         'so; the instruction the Episode is given says that a missing covariance remains unknown.\n'
         'Fixed numbers: none takes a decision. The outward rounding of float bounds by one step keeps the '
         'float interval around the exact one, and the first-order form is the definition of the variance '
         'cells.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_endpoint_signal_inputs.py',
              'covariance_source_schema and the covariance check give the matrix, its basis, origin and '
              'owners; y_enclosure of each point is the reading enclosure'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              'the uncertainty block of each returned row says whether a covariance was reported, its basis '
              'and origin, and that a published ratio uncertainty is not extracted'),
             ('literature/literature_endpoint_signal_prompt.py',
              'the instruction asks the Episode to separate reading resolution, physical variability and a '
              "published fit's uncertainty"),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_calculations.py',
              'the same code, made for the other kind of evidence; written in another layout, nothing '
              'differs in what it does')),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_figure_measurements/read_bar_ordinate/a_value_that_is_only_ink_in_a_picture_is_read_by_code_from_its_bytes_on_the_episodes_nominations_as_an_interval_conditional_on_them.py',
               'the same point in the other readers of pictures: an interval from reading a picture is not a '
               'sampling uncertainty, and how each reader makes its interval'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_inputs/covariance_source_schema/a_joint_uncertainty_of_hand_read_points_is_taken_only_as_an_exact_symmetric_matrix_in_pixel_units_tied_to_the_points_it_describes.py',
               'how the covariance file is accepted: exact, symmetric, positive semidefinite, in pixel units '
               'and tied to the owners of the points'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/populate_endpoint_signal/three_marked_levels_of_one_trace_give_five_related_amounts_and_each_waits_on_the_stated_meanings_it_needs.py',
               'what the five amounts are and which stated meanings each one waits on'))}
