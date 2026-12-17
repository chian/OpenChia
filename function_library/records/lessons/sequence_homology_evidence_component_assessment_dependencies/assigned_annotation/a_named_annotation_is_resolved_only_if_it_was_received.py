LESSON = {'topic': 'A commission that names a proposed annotation grants no record: the annotation is resolved only '
          "if it and its subjects were received, and a commission naming none reads as the caller's subjects "
          'say, the whole scope when it gives none',
 'use_when': 'an Episode is commissioned to judge one proposed claim and must look it up by reference in a '
             'store that holds more than it was given; a lookup by a reference found in an assignment',
 'files': ('task.py',),
 'says': 'assigned_annotation(store, known_record_refs, assignment) returns the proposed annotation (a '
         "hypothesis record) that assignment['proposed_annotation_ref'] names, or None when there is no "
         'assignment or it names none, which means the caller reads the subjects it passed, or the whole '
         'scope when it passed none, and not one annotation. It refuses by raising ValueError: '
         'assigned_proposed_annotation_not_received when the named reference is not among the received '
         'references; assigned_proposed_annotation_required when the record is not a hypothesis; '
         'assigned_annotation_subject_not_received when its subjects are not all received or subjects of the '
         'problem.\n'
         'The point, as its docstring puts it: resolve the existing original assignment without granting '
         'unseen records. Being assigned a claim does not give the Episode the records of the claim; receipt '
         'is checked and the lookup refuses what was not given. Where an Episode reads records by a '
         'reference it was handed, bind the lookup to what the Episode received, as the reader of stored '
         'hits does.\n'
         'Where it is used: grading/native_correspondence.py read_details calls it before it reads anything '
         'of the evidence; when it returns an annotation, the evidence read is restricted to the '
         'measurements assessed for that annotation (annotation_assessments), and when it returns None the '
         'reading is the broad one.\n'
         'Fixed numbers: none.',
 'shows': 'from function_library.records.sequence_homology_evidence_component_assessment_dependencies import '
          'assigned_annotation\n'
          '\n'
          'class Store:\n'
          "    rows = {'h1': {'record_type': 'hypothesis', 'subject_refs': ['t1']}}\n"
          '    def get(self, ref): return self.rows[ref]\n'
          "    def problem(self): return {'subject_refs': ['t1']}\n"
          '\n'
          "store, assignment = Store(), {'proposed_annotation_ref': 'h1'}\n"
          "assert assigned_annotation(store, ['h1'], assignment)['subject_refs'] == ['t1']\n"
          "assert assigned_annotation(store, ['h1'], None) is None\n"
          'try:\n'
          '    assigned_annotation(store, [], assignment)\n'
          'except ValueError as error:\n'
          "    assert str(error) == 'assigned_proposed_annotation_not_received'\n"
          'else:\n'
          "    raise AssertionError('should have refused')",
 'runs': 'python',
 'seen_in': (('records/evolutionary_history_evidence_component_assessment_dependencies.py',
              'the same function, the same code; no file of the library calls it'),
             ('grading/native_correspondence.py',
              'read_details calls it before reading, and restricts the reading to the annotation it '
              'returns')),
 'leads_to': (('records/lessons/sequence_homology_evidence_component_assessment_dependencies/assessment_transfer/one_status_per_link_folded_into_the_one_a_contribution_carries_and_absence_is_never_invalidation.py',
               'what the reading is narrowed to once the annotation is resolved: one status for each link of '
               'a measurement to it, folded into the one a contribution carries'),
              ('readers/lessons/native_blast_hsp_views/native_blast_pairwise_hsp/a_stored_hit_is_shown_only_after_each_of_its_claims_is_derived_again_from_what_was_kept_when_it_was_made.py',
               'the same separation of what an Episode is assigned from what it received, in a reader of '
               'stored hits'))}
