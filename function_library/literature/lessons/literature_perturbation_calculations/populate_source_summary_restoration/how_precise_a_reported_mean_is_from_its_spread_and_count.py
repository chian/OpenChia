LESSON = {'topic': 'How precise a reported mean is, worked out from its printed spread and count only as far as their '
          'stated meanings allow, and what a spread and a count can never supply',
 'use_when': 'a document reports means with a spread (SD, SEM, an interval) and a number of repeats, and a '
             'later step needs how sure each value is or how sure a difference of two values is, without '
             'inventing sampling assumptions the document does not support',
 'files': ('task.py', 'credit.py'),
 'says': 'populate_source_summary_restoration(extraction, origin=...) hands an intervention experiment whose '
         'arms are printed as summaries to the summary calculation. That calculation first runs the point '
         'calculator unchanged, so the point cells are the ones a point-only reading gives (only the origin '
         'of the three endpoint cells is replaced by graph_derived or derived when a value came from a graph '
         'or from raw units, and a graph value that could not be read gives its unavailable reason), and '
         'then adds, per arm, the summary value, the reported spread, the reported count, the sample SD, the '
         'standard error and the variance of the mean, and per contrast its variance. The point form stays '
         'exact and the summary form is a versioned extension of it, so a sheet made earlier keeps its '
         'meaning.\n'
         "How a mean's variance is reached, and only so: from the raw unit values of an arithmetic mean on "
         'the same scale, with independent units, the sample variance over n; from a reported SEM, its '
         'square, kept with the variance status the source supports; from a reported SD, SD squared over n '
         'only when the summary is an arithmetic mean on the same scale as the spread, the units are '
         'independent and n is above one. Anything else leaves the variance unavailable with its reason. '
         "What n counts is kept as the variance's scope (technical readings within one studied unit, "
         'preparations, biological units), because a variance over technical readings is not the variance '
         'between preparations.\n'
         'A difference of two arms has variance Va + Vb - 2 Cov. Where the covariance between the arms is '
         'reported or declared, it is used; where it is not, the sheet gives only the enclosure that holds '
         'for every possible covariance, from (sqrt(Va) - sqrt(Vb))^2 to (sqrt(Va) + sqrt(Vb))^2, computed '
         'with outward-rounded exact roots and marked as an enclosure, not a confidence interval; covariance '
         'is never set to zero by default. A control arm used by two contrasts makes them covary, and that '
         'shared covariance is its own cell.\n'
         'The same reasoning recurs where a family reads one reported summary (the kinetic summary precision '
         'family): the printed count, the number of independent physical preparations and the statistical '
         "count the SD was computed over are three different numbers, and only the last gives a mean's "
         "variance; a qualified count ('at least three') never becomes an exact n. There, cells supported by "
         'the source and cells made under explicitly stipulated assumptions (an SD with n - 1, independent '
         'units sharing one mean, normality for a Student-t interval) are filled separately, each listing '
         'the assumptions it rests on.\n'
         'What a spread and a count never supply: a known sampling covariance between arms, or a variance of '
         'a mean when the units are not independent; the restoration summary leaves such a covariance '
         'unavailable and gives the enclosure instead. In the kinetic summary precision family the sheet '
         'also keeps total uncertainty and the assay error probability null, and shared systematic errors '
         'stay unknown. Use the point form when a document prints values only, and this one when spreads and '
         'counts are printed and the next step needs how sure each number is.\n'
         'Fixed numbers: a 95% Student-t level, where a family offers one, is a proposed calculation '
         'setting, not an experiment; the large integer scale inside the exact square root only makes the '
         'bound round outward. No decision of an Episode turns on either.',
 'leads_to': (('literature/lessons/literature_perturbation_summary/populate_summary_restoration/the_summary_form_of_an_intervention_adds_what_spreads_counts_and_covariances_support_read_from_text_a_raw_table_or_a_figure.py',
               'the summary form this reasoning is built into: the three ways a summary arrives and the '
               'covariance of two arms'),
              ('literature/lessons/evolutionary_history_evidence_literature_kinetic_summary_precision_calculations/populate_kinetic_summary_precision/the_precision_of_one_reported_mean_keeps_three_counts_apart_and_what_the_source_supports_beside_what_is_stipulated.py',
               'the variation for one mean with no contrast, where the assumptions behind a variance are '
               'named and what the Episode stipulates is kept apart from what the source supports'),
              ('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'the rule another family keeps for a supplied covariance: it is accepted only for the exact '
               'physical measurements it names, and two names never prove independence'))}
