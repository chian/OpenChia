LESSON = {'topic': 'What is shown of a stored hit once it is authenticated: one hit in depth, as a page of its '
          'alignment with what its numbers mean and the reason when something is not there; or many hits, as '
          'a closed row of six numbers each where a number not reported is null and never zero',
 'use_when': 'an Episode, a parent or a later step is to look at hits an outside program reported and that '
             'were kept as records (how one hit lines up, a stretch at a time, or the main numbers of '
             'several), without running the search or the alignment again, fetching the full reference '
             'sequence, receiving invented numbers or being shown more than it can take in at once',
 'files': ('task.py',),
 'says': 'The point. Both views show only what was kept, and only after the record has passed the '
         'authentication of the lesson this one leads to; they differ in how much of how many hits they '
         'show. read_blast_hsp shows one hit in depth and pages through it; blast_hsp_facts shows several '
         'hits as one closed row of numbers each. Neither aligns, acquires, publishes or gives credit.\n'
         '\n'
         'One hit in depth: read_blast_hsp(store, observation_ref, column_offset, column_limit, '
         'permitted_inputs=, scope=, grade_result=). It is the reader the Episode is offered among the '
         'readers of what it received, so it is bound to the held references its task.py passes. It returns '
         "the observation's own native locator and measurements, which meaning those measurements have, the "
         'operand intervals, a window of the alignment and a short preview of a grading of that window.\n'
         'The window. column_offset is a whole number from 0 and column_limit one from 1 to '
         'MAX_ALIGNMENT_COLUMNS (4096), checked before anything else '
         '(bounded_blast_alignment_window_required). The window is [offset, min(total, offset + limit)) of '
         'the reported query string, reference string and midline, and the answer gives column_offset, '
         'column_end, total_columns and next_column_offset (None at the end), so the Episode pages through a '
         'long alignment by feeding the next offset back; an offset past the end raises '
         'blast_alignment_window_out_of_bounds and one at exactly the end gives an empty window. The 4096 is '
         'a page size: the Episode chooses offset and limit, the whole alignment stays kept, and no decision '
         'of the Episode turns on the number.\n'
         'The reason when there is no alignment. If the response reported neither query nor reference '
         'string, the answer carries alignment None, alignment_available False and '
         "alignment_unavailable_reason 'native_alignment_not_reported'; if it reported strings that do not "
         'hold together (not text, of different lengths, a reported alignment length or a midline of another '
         "length) the reason is 'native_alignment_incomplete'. Both are returned, not raised, so the Episode "
         'is still shown the hit and is told which of the two it is, a missing report or a damaged one. A '
         'reference length is never recovered from the gapped strings: full_reference_sequence_available '
         'only says whether a reference sequence was stored.\n'
         'What the numbers mean. measurement_semantics says which of three things the measurements are: '
         "'blast_shared_hsp_projection' when they were copied from the retained calculation of the whole "
         'result (then reported_counts, reported_percentages and hsp_component_issues come with them from '
         "that entry, and are None otherwise); 'native_pairwise_retained' for a comparison of two supplied "
         "sequences; 'legacy_saved_native_reported' for an older record whose saved numbers keep the meaning "
         'they were saved with. The receiver of the numbers is told which meaning they carry instead of '
         'being left to assume one.\n'
         'The grading of the window. The same call grades the window (which columns are identical, '
         'substituted or gaps, and where each lies on the original sequences), keeps the whole grading as a '
         'stored artifact and returns its reference, site_grading_artifact_ref. What is shown of it is a '
         "preview: the first 12 columns of the window with eleven fields each, the count of all the window's "
         'columns, column_correspondence_preview_limit (12) so the receiver sees where the cut is, the '
         'summary of the selected column components and data_status (preview and count are None when the '
         'grading gave no sheet or the sheet has no realized window). 12 is how much is put in front of the '
         'Episode at once; the rest is kept and reached by the reference, so nothing is taken from it. A '
         'grading whose input does not hold (a ValueError of the grader) does not stop the read: by default '
         "it becomes {'sheet': None, 'scores': None, 'failure': {'code', 'category': 'grading_input'}}, "
         "data_status is 'unavailable' and the failure is returned as site_grading_failure, so the native "
         'evidence is shown and the failure is said. A caller may pass its own grade_result to take the '
         "failure into its own account: the tool registry's version also adds it to the failures it "
         'reports.\n'
         '\n'
         'Many hits as rows: blast_hsp_facts(store, references, scope). For each distinct reference in the '
         'order given it returns one row of BLAST_HSP_FACT_SCHEMA: hsp_ref, reference_ref, bitscore, '
         'alignment_score, evalue, query_coverage, target_coverage and identity_fraction. The form is closed '
         '(no other field, every field required, both references of the namespace of results of executions) '
         'and each number is a number or null. Each row is copied from the measurements of a record that was '
         'first authenticated (with a list of that one reference, so which references are asked for is the '
         "caller's to keep to what the Episode received; the scope is still checked). A reference that is "
         'not an observation or not a hit of a search is passed over without a row (a comparison of two '
         "supplied sequences is passed over too); a hit of a search that is not a tool's comparison with "
         'exactly one reference, or whose measurement of one of the six numbers is there but not a plain '
         'number, raises (native_blast_hsp_observation_required, blast_hsp_native_measurement_required). A '
         'measurement that is absent gives null: an absent number and a measured zero are different facts '
         "and stay so, and the receiver can tell 'the program did not report it' from 'it reported zero'. No "
         'cut on identity or expectation is made: every hit asked for gets its row.\n'
         '\n'
         'Which view a designer wants. Where the receiver must see how one hit lines up, or the counts and '
         'issues behind a coverage, hand it the reference and let it read the window, a page at a time. '
         'Where it must weigh several hits against each other by their main numbers, hand it the closed '
         'rows, which carry six numbers per hit and no alignment. Neither has a fixed number that takes a '
         'decision: 4096 and 12 are page sizes of what one call shows, with the rest kept and reachable.',
 'shows': 'from function_library.readers.blast_result_views import BLAST_HSP_FACT_SCHEMA\n'
          '\n'
          "row = BLAST_HSP_FACT_SCHEMA['items']\n"
          "assert row['additionalProperties'] is False and set(row['required']) == set(row['properties'])\n"
          "assert all(row['properties'][name]['type'] == ['number', 'null'] for name in (\n"
          "    'bitscore', 'alignment_score', 'evalue', 'query_coverage', 'target_coverage', "
          "'identity_fraction'))",
 'runs': 'python',
 'with': ('blast_hsp_facts',),
 'seen_in': (('readers/blast_result_views.py',
              'read_blast_hsp: the window, the reasons, measurement_semantics and the graded preview; '
              '_grade_read: a grading input failure returned, not raised; blast_hsp_facts and '
              'BLAST_HSP_FACT_SCHEMA: the closed rows where an absent number is null'),
             ('readers/native_blast_hsp_views.py',
              'native_blast_pairwise_hsp: what read_blast_hsp is handed for a comparison of two supplied '
              "sequences, whose numbers it shows as 'native_pairwise_retained'"),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'RECEIVED_RECORD_READERS: the Episode is offered this reader among the two that read only what '
              'it received'),
             ('tools/sequence_homology_evidence_tools.py',
              "the 'result.blast.hsp' action: passes the received references, the scope and a grade_result "
              'that records a grading input failure among the failures it reports'),
             ('tools/alignment_site_native.py',
              'blast_grading: grades the window from the same kept records; _blast_result extracts the '
              'columns and calculates their components'),
             ('readers/blast_hsp_site_inputs.py',
              "extract_blast_hsp_columns: the reader of the window's columns the grading calls"),
             ('grading/sequence_homology_evidence_tool_grading_artifacts.py',
              'retain_tool_grading keeps the whole grading and returns the reference the answer carries'),
             ('readers/blast_pairwise_result_views.py',
              'projected_measurements: the same rule that a missing number is never made zero, there with '
              'its reason')),
 'leads_to': (('readers/lessons/native_blast_hsp_views/native_blast_pairwise_hsp/a_stored_hit_is_shown_only_after_each_of_its_claims_is_derived_again_from_what_was_kept_when_it_was_made.py',
               'The authentication every record passes before anything here is shown: receipt, scope, and '
               'each claim of the stored hit derived again from what was kept.'),
              ('readers/lessons/alignment_site_inputs/extract_biopython_reference_sites/one_alignment_read_into_rows_for_chosen_positions_or_a_window_of_columns_adjusted_to_how_the_program_hands_it_over.py',
               "How the window's columns are read into a sheet, with each column's original positions and "
               'what could not be read kept apart.'),
              ('grading/lessons/gene_context_evidence_tool_grading_artifacts/retain_tool_grading/a_tools_whole_grading_kept_beside_its_output_and_read_back_by_source.py',
               'How the whole grading of the window is kept as one artifact beside its output and found '
               'again by source, so that the short preview takes nothing away.'),
              ('readers/lessons/blast_pairwise_result_views/projected_measurements/a_view_copies_the_numbers_asked_for_names_each_missing_one_with_a_closed_reason_and_turns_each_unfilled_request_into_a_typed_entry.py',
               'The other ways a missing number carries its reason: beside the values in a list of its own '
               'or in the cell itself, with every request that could not be filled made a typed entry.'),
              ('episodes/lessons/gene_annotation/never_a_message_cut_at_a_length_or_to_the_first_few.py',
               'Why a page size that pages through all of something, with the rest kept and reachable, is '
               'not a cut of what an Episode is shown, while a cut at a length or to the first few is.'))}
