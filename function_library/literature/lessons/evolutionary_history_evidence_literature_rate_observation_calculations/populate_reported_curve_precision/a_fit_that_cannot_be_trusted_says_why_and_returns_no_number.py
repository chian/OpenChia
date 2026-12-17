LESSON = {'topic': 'Fitting a saturating curve by a search over one parameter inside a stated finite range, so that a '
          'fit the search cannot establish returns a named reason and no number, and the sheet says the '
          'search is not a global proof',
 'use_when': 'fitting a rate against concentration with a Michaelis-Menten form when the fit feeds a later '
             'precision or comparison, and a wrong minimum, a flat likelihood or a minimum at the edge of '
             'the search would otherwise pass as a result',
 'files': ('task.py',),
 'says': 'The fit behind the curve and pooled estimators (_grid_fit, run for each reported curve and once '
         'for the point means) is unweighted least squares for rate = Vmax x / (Km + x) with Vmax and Km '
         'positive. It refuses before searching if any concentration is not positive '
         '(positive_concentrations_required), if fewer than two distinct concentrations are given '
         '(insufficient_distinct_concentrations) or if no rate is positive (fit_nonpositive_response). '
         'Concentrations are divided by the median concentration and rates by their largest magnitude, so '
         'the search is dimensionless and the same for any unit.\n'
         'For a given Km the best Vmax has a closed form, which leaves one parameter to search. The search '
         'looks at 257 values of Km spaced a quarter of an octave apart from 2^-32 to 2^32 times the median '
         'concentration, finds every place where the slope of the fit error changes from falling to rising, '
         'narrows each by up to 80 halvings, and keeps the one with the smallest error. Then it asks for '
         "evidence that this is a real, single, well-shaped minimum, and answers 'no' with a reason when it "
         'cannot get it: no minimum with a positive Vmax in the range, or one whose error is not lower than '
         'the error at one of the two ends of the range (fit_domain_exhausted); two separate minima whose '
         'errors are equal to within a relative 1e-11 (fit_solution_unresolved); a curvature matrix that is '
         'not positive definite, or nearly singular (fit_nonidentifiable); a slope at the answer above 1e-9 '
         '(fit_solver_failed); or a result that is not finite or not positive in native units '
         '(numerical_model_range). On success it also returns the sensitivity of each fitted parameter to '
         'each observed rate, which the fit-to-averaged-observations estimator uses, and the diagnostics.\n'
         'Why it is built to refuse: a cell that rests on a fit is empty with that reason rather than filled '
         'with the nearest number, and the sheet records, for every curve, the range searched, the slope and '
         "the curvature determinant, with the label of the solver's scope: a finite numerical range, not a "
         "global certification. A caller that asked for fit_model 'none' gets model_not_selected on every "
         "fit-dependent cell and still gets the descriptive ones; a concentration unit left 'unknown' gives "
         'concentration_unit_unknown the same way. A fit that needs a complete roster is refused for a '
         'missing entry (incomplete_selected_roster) rather than fitted on the entries that remain.\n'
         'Fixed numbers: the range of 64 octaves, the quarter-octave step, the 80 halvings and the five '
         "tolerances (1e-9, 1e-10, 1e-11, 1e-12, 1e-14) are the solver's own settings. They say where it "
         'looks and when it gives up, never which model is fitted or which cells are asked for (the request '
         'chooses those), and a Km outside the range returns a named reason, not a wrong number. They are '
         'tolerances inside calculation code, so no decision of an Episode turns on them.',
 'seen_in': (('literature/experimental_activity_evidence_literature_rate_observation_calculations.py',
              'the same code for the other kind of evidence'),),
 'leads_to': (('literature/lessons/evolutionary_history_evidence_literature_rate_observation_calculations/populate_reported_curve_precision/three_estimators_of_a_curve_are_kept_apart_and_each_cell_says_what_it_rests_on.py',
               'the cells this fit feeds, and what each says it rests on'),)}
