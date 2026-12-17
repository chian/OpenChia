LESSON = {'topic': 'The joint uncertainty of three hand-read points is accepted only as a supplied file: an exact, '
          "symmetric, positive semidefinite 3 by 3 matrix in the picture's own pixel units, naming the "
          'owners of the points it describes',
 'use_when': 'a calculation will propagate the uncertainty of several readings that share a measurement (one '
             'initial level used in two differences) and the covariance must come from a source and belong '
             'to exactly those readings, never be built from a reading error or a fit spread',
 'files': ('task.py',),
 'says': 'Point: covariance_source_schema is the closed form of the one file a reading may name as its '
         'covariance, and read_endpoint_signal_inputs (the same file as this lesson) checks that file when '
         'the Episode names it. Without a file, the covariance is simply unreported; nothing is estimated in '
         'its place. The checks are exact, so a matrix that is slightly wrong is refused, not rounded into '
         'shape.\n'
         'What the file holds: a basis, one of two (joint_manual_reading_error, the joint uncertainty of the '
         'marks themselves, or joint_physical_ordinate_estimates, the joint uncertainty of physical '
         'estimates of the levels); the three roles in a fixed order (initial, baseline_at_addition, late) '
         'with the unit of each fixed as native ordinate pixels; the owner of each role; the 3 by 3 matrix; '
         'whether the variances are known, estimated or unknown; the origin (source_reported, source_derived '
         'or synthetic); quoted passages for its provenance and, for a physical basis, for the declaration '
         "that its numbers are already in the picture's native coordinate units. The reader performs no unit "
         'conversion and no calibration: a covariance is accepted only as already in those units.\n'
         'What code checks. The file is read as JSON whose numbers keep their printed digits, with a '
         'repeated key, a not-a-number and an infinity each refused; it must hold a 3 by 3 matrix of plain '
         'numbers. The matrix is made exact (fractions), must be symmetric, must have no negative variance, '
         'and every two-by-two minor and the determinant must be at least zero, which is the test for '
         'positive semidefinite, made without tolerance. The form is then checked on the matrix as floats. '
         'The listed owners must equal, in order, the owners the reader made for the three points: for the '
         'manual basis the owner of each position in the picture, for the physical basis the owner each '
         "point's quoted physical-estimate passage names. A source that is not synthetic must give "
         'provenance passages; a physical basis must give the passage declaring the native units; each '
         'passage is found again in its source. Where two roles have one owner they are one reading, so they '
         'must have one y and their rows and columns of the matrix must be identical.\n'
         "Why it is built so: the calculator's own statement is that physical covariance is never inferred "
         'from an enclosure or from a supplied reading model. The instruction the Episode is given asks it '
         'to track shared traces and other measurement owners, says that corrected and total amplitudes '
         'share the initial reading, asks it to preserve the joint covariance needed for the requested '
         'contrast, and says a missing covariance remains unknown.\n'
         "What it raises or keeps: any failure here is recorded as the covariance's own error and the points "
         'are unaffected; the calculator then gives its variance cells the reason that the covariance is '
         'unavailable.\n'
         'Fixed numbers: the size 3 is the number of roles; there is no tolerance anywhere in the checks, by '
         'design of exact arithmetic, so no decision of an Episode turns on one.',
 'seen_in': (('literature/evolutionary_history_evidence_literature_endpoint_signal_calculations.py',
              'populate_endpoint_signal turns the matrix into variances of the five quantities and says why '
              'a variance is empty'),
             ('literature/evolutionary_history_evidence_literature_endpoint_signal_storage.py',
              "the row's uncertainty block says whether a covariance was reported, available or unavailable, "
              'its basis, origin and source'),
             ('literature/experimental_activity_evidence_literature_endpoint_signal_inputs.py',
              'the same code, made for the other kind of evidence; nothing differs in what it does')),
 'leads_to': (('literature/lessons/experimental_activity_evidence_literature_binding_models/binding_model_operand_keys/a_covariance_belongs_to_named_physical_measurements.py',
               'the general rule this follows: a covariance belongs to the measurements it names, and two '
               'names never prove two independent measurements'),
              ('literature/lessons/evolutionary_history_evidence_literature_endpoint_signal_calculations/populate_endpoint_signal/reading_error_in_a_graph_is_three_different_things_and_none_stands_in_for_another.py',
               'what the calculator does with the accepted matrix, and the reading bounds and physical '
               'variability it keeps apart from it'))}
