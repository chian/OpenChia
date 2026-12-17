LESSON = {'topic': 'What a graded result hands on: named controlled features read by code from the kept grading, '
          "checked against one table of rules that the receiver's form is built from too; three readers, "
          'each adjusted for its kind of result',
 'use_when': 'an Episode must hand its parent (or show its own model) what a graded result found, as '
             'numbers, counts, booleans and values of fixed lists read by code from a saved grading sheet, '
             'never prose; declaring the fields of a return and refusing a return that does not fit them; '
             'keeping the check of a return and the form the parent reads from the same; deciding how to '
             'report nothing found, a value the sheet does not give, a result with one row per candidate, or '
             'a sheet read from only part of its rows',
 'files': ('messages/internal_summary.py', 'messages/final_to_parent.py', 'task.py'),
 'with': ('validate_features', 'saved_grading_features'),
 'says': 'Point. A graded result reaches whoever decides next as a finding: a dict of named features that '
         'code reads from the saved grading sheet (or from the kept grading artifact, by its reference), '
         'declared in one table name -> rule beside a table of one-sentence meanings, and checked by '
         'feature_rules.validated before it leaves the reader. The return form the parent reads is built '
         'from the same two tables, so the check, the form and what each field means cannot say different '
         'things: a designer who adds a feature writes one rule and one meaning, and the form and the check '
         'follow.\n'
         '\n'
         'Why a set of features. A finding is evidence for an answer: it says what type of evidence it is '
         'and how strong it is, or gives fields that tell how strong (how many comparisons, the signal, the '
         'uncertainty), in fields with controlled answers that code can validate, one thing to a field, no '
         'open field and no field holding all the evidence. So the evidence type is a constant fixed by the '
         "sheet's schema and no model picks it; what is data stays in the sheet, reached by reference "
         '(per-residue intervals and pairs, issue texts, source titles, descriptions, assumptions and '
         "meanings); and the sheet's own score is not restated as a feature.\n"
         '\n'
         "The rules (feature_rules.valid). Seven kinds: ('number', low, high), an int or float that is "
         'finite and in the closed range (math.inf may be a bound, the value itself must be finite); '
         "('count',), an int of 0 or more; ('choice', options); ('boolean',); ('text',), a non-empty str of "
         "at most 200 characters, meant for an identifier or a name from a controlled list; ('refs',), a "
         "non-empty list of str record references; ('ref',), a list of exactly one. The type tests are "
         'exact: a bool is neither a number nor a count, a float is not a count, and None satisfies no rule. '
         "A kind the module does not know raises 'feature_rule_kind_unknown:<kind>', so a misspelt rule "
         'fails loudly instead of passing every value. validated(features, rules, what) requires every '
         "required name, refuses a name the table lacks ('<what>_features_mismatch'), refuses the first "
         "value outside its rule ('<what>_feature_invalid:<name>') and returns the same dict. It reads no "
         'sheet: the reader decides what each feature is, this decides only whether it is well formed. The '
         "'what' prefix tells one table's refusals from another's.\n"
         '\n'
         "Absent, never defaulted. A rule is optional when it ends in 'optional' (('number', 0, 1, "
         "'optional')) or is wrapped (('optional', rule)); every other rule is required. Each reader gathers "
         'its optional values and drops those that are None before it validates, so a feature the sheet does '
         'not give is left out; since None satisfies no rule, leaving it out is the only way to say nothing. '
         "The receiver can then tell 'not measured' from any value. Mark a rule optional exactly where the "
         'measurement can be missing.\n'
         '\n'
         'The form. The final_to_parent of the sequence homology head and of the two database-search '
         "Episodes each build their form with a feature_field: a 'choice' rule becomes a ChoiceField of its "
         "options; 'number', 'count', 'boolean' (and 'text', in the database form) become number, integer, "
         "boolean and text fields, required unless the rule's last item is 'optional'. These builders read "
         "only the trailing spelling: a wrapped rule's first item is 'optional', which their FIELD_TYPES "
         "does not hold. So a table a form is built from writes 'optional' at the end; the wrapped spelling "
         'is used only in the context tables of the database reader, which the reader checks with validated. '
         "A 'ref' feature (sheet_refs) is left out of the database form and taken out of the value handed "
         'up: the parent reaches the grading through the graded record references it may select.\n'
         '\n'
         'Three readers, and what was adjusted in each.\n'
         'One result of one search, many hits (blast_database_features, this file). Two tables: '
         'SHEET_FEATURES for the whole result and FUNCTION_FEATURES for one row per function the hits name, '
         'each row validated with its own prefix. A designer whose finding is one entry for the whole result '
         'and one row per candidate writes two tables so. It accepts the three schemas of a database sheet '
         "and refuses any other ('blast_database_sheet_required'). saved_grading_features(reader, ref) "
         "parses the kept artifact (any reader with get_artifact) and reads its 'grading', with ref as the "
         "one sheet reference; the search tool's graded_rows calls it once per source of its provider the "
         'Episode holds, so the features a summary shows are always computed from the saved sheet. The '
         'finding goes up as finding.identification; the sequence homology head, receiving it, shows its own '
         'model the identification with the list of functions replaced by their number, since its candidates '
         'already carry them with their scores.\n'
         'One query against one subject (blast_pairwise_features). One flat table of counts and fractions of '
         'paired residues, taken from the union of all alignments, and the E-value given with what makes it '
         'readable: the threshold the search ran with, the effective search space, the effective alignment '
         'length and the Karlin-Altschul lambda, kappa and entropy of the report, each kept only when it is '
         'finite and not negative. What the E-value means for scoring is not decided here. Adjusted for '
         'finding nothing: a sheet of status no_reported_alignment (the hit list was given, empty) is a '
         'finding of zero (identical pairs 0, both coverages 0.0, hsp_count 0, no reference_length, '
         'traceback_complete false), while a sheet of status alignment_report_unavailable (the report did '
         'not give its hit list, or gave a hit with no alignments) is not made zero and is refused at '
         'identical_residue_pairs; where an alignment came without its aligned residues, traceback_complete '
         'is false and the counts are those of the alignments that could be read. Make this adjustment '
         'wherever finding nothing is itself a result and must not be confused with a report that does not '
         'say. The comparison tool returns this finding as its result, with its observation references, and '
         'the head shows it to its own model among its own outcomes. Its saved_grading_features is the same '
         "code as the database reader's: a designer takes it where a comparison's features are to be read "
         'again from its kept grading by reference.\n'
         "Every target of a scope (axis_features). One entry per target, from that target's rows of a paged "
         'correspondence sheet. Adjusted for completeness: axis_features refuses '
         "('a101_axis_finding_requires_every_comparison') unless the rows it holds are every row the sheet "
         'scored, so a finding is never computed from part of the rows; ALL (2**62) is the page size the '
         'head asks for so one page holds every row. Per algorithm of the profile it gives a component '
         'weighted by region length: an algorithm in the profile that covered nothing has its component at '
         '0, one outside the profile has none, so a search that found nothing shows as its own zero and not '
         "as a drop in a mixed number. The sheet's value (the residue-similarity index) is not a feature. "
         "The head pairs the scope's targets with the findings (strictly, so the two lists must be as long "
         "as each other), adds each target's reference and its candidates, and returns them as "
         "finding.targets in a form built from FEATURES and MEANINGS. The root's read_from_child keeps of "
         "such a finding its single values (numbers, counts, booleans) and what it reads from each target's "
         'candidates: the candidates with their scores, which its choice of annotation turns on.\n'
         'Between them: the axis and database readers name the uncertainty as three fields (kind '
         'native_evalue, sampling basis native_search_space, magnitude the smallest E-value, per function in '
         'the database rows), so it is read in the context of the search that made it; the pairwise reader '
         'gives the E-value with its statistics instead. The pairwise and database readers carry sheet_refs '
         '(one reference) and routed_to_axis_credit, true only for blastp, which is the only BLAST program '
         'route_native_grading takes into the axis sheet. Each reader reports what repeats beside what is '
         'distinct: comparisons beside distinct references (axis), alignments beside distinct paired '
         'positions (pairwise), duplicate hits beside sequence groups (database).\n'
         '\n'
         "Fixed numbers. None takes a decision from an Episode. 200 characters bounds a 'text' value, a "
         "check of form. The ranges of the rules are the quantities' own domains: 0 to 1 for fractions, "
         'components, identity and weights, 0 upward for E-values and search statistics, any finite number '
         "for a bit score. ALL is a guard of the page. TAXON_RANK, 'genus', is a setting naming the rank "
         'whose target-matching fraction a function row carries (every rank is read by context_features), '
         'and the row takes the first genus row, the only one since the sheet holds one row per rank. '
         'competing_function_count is the number of functions with a weight less one, not below 0.',
 'shows': 'import json\n'
          'import math\n'
          'from function_library.grading.feature_rules import validated\n'
          'from function_library.grading.blast_graders import grade_blast_result\n'
          'from function_library.grading.blast_pairwise_features import grading_features\n'
          '\n'
          "rules = {'evidence_type': ('choice', ('pairwise_homolog',)), 'hsp_count': ('count',),\n"
          "         'paired_identity': ('number', 0, 1, 'optional'), 'min_evalue': ('optional', ('number', "
          '0, math.inf))}\n'
          "finding = {'evidence_type': 'pairwise_homolog', 'hsp_count': 2, 'paired_identity': 0.8}\n"
          "assert validated(finding, rules, 'demo') is finding      # min_evalue is optional: absent, not "
          'defaulted\n'
          "for wrong, code in (({'evidence_type': 'pairwise_homolog'}, 'demo_features_mismatch'),          # "
          'a required one missing\n'
          "                    ({**finding, 'note': 'looks good'}, 'demo_features_mismatch'),              # "
          'a name the table lacks\n'
          "                    ({**finding, 'paired_identity': None}, "
          "'demo_feature_invalid:paired_identity'),  # absent is not None\n"
          "                    ({**finding, 'hsp_count': True}, 'demo_feature_invalid:hsp_count')):        # "
          'a bool is no count\n'
          '    try:\n'
          "        validated(wrong, rules, 'demo')\n"
          "        raise AssertionError('accepted')\n"
          '    except ValueError as error:\n'
          '        assert str(error) == code\n'
          '\n'
          'def report(result):\n'
          '    return json.dumps({"BlastOutput2": [{"report": {"program": "blastp", "search_target": '
          '{"subjects": ["s"]},\n'
          '        "results": {"bl2seq": [{"query_id": "Q", "query_len": 12, **result}]}}}]}).encode()\n'
          '\n'
          'none = grading_features(grade_blast_result(report({"hits": []}), mode="pairwise", '
          'resource="local", output_format="json2"), "a")\n'
          'assert (none["query_paired_coverage"], none["identical_residue_pairs"], none["hsp_count"]) == '
          '(0.0, 0, 0)\n'
          'assert "reference_length" not in none                    # nothing found is a finding of zero\n'
          'try:\n'
          '    grading_features(grade_blast_result(report({}), mode="pairwise", resource="local", '
          'output_format="json2"), "b")\n'
          '    raise AssertionError("a report without its hit list was read as zero")\n'
          'except ValueError as error:                              # a report that does not say is refused\n'
          '    assert str(error) == "blast_pairwise_finding_feature_invalid:identical_residue_pairs"\n',
 'runs': 'python',
 'seen_in': (('grading/feature_rules.py',
              'the one validator every reader calls: valid (the seven kinds and their exact type tests), '
              'optional (the two spellings) and validated (nothing missing, nothing unnamed, the prefix of '
              'the refusals)'),
             ('grading/blast_database_features.py',
              'SHEET_FEATURES and FUNCTION_FEATURES, two tables for one entry and one row per function; '
              'validate_features checks the rows apart; grading_features reads the sheet and the '
              'probabilities; saved_grading_features reads a kept artifact by its reference'),
             ('grading/blast_pairwise_features.py',
              'one flat table; the no_reported_alignment branch that makes nothing found a finding of zero; '
              "STATISTICS and _number, the report's statistics carried beside the E-value only when finite "
              'and not negative'),
             ('grading/axis_features.py',
              "axis_features refuses a page that misses a row; target_features weights each algorithm's "
              "component by region length and leaves out the sheet's value; a distinct reference is a "
              'grading artifact with its hit index for BLAST and with its target name for HMMER; '
              'uncovered_region_count counts the regions whose value is exactly 0, any of which makes the '
              "sheet's value 0"),
             ('grading/blast_source_class.py',
              'the vocabulary of one context feature of the database reader, whose classes the reader '
              'validates as choices (taught in the lesson on the context of a hit list)'),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/final_to_parent.py',
              "feature_field and TARGET_FORM: the form of each target built from axis_features' FEATURES and "
              'MEANINGS'),
             ('episodes/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/messages/final_to_parent.py',
              'feature_field, FUNCTION_FORM and IDENTIFICATION_FORM built from the database tables, the '
              "'ref' rule left out of the form and sheet_refs taken out of the value"),
             ('episodes/gene_annotation/feature_calling/feature_calling_bvbrc_blast/messages/final_to_parent.py',
              "the same form as the other database-search Episode's, with a count of claims added beside it"),
             ('episodes/gene_annotation/sequence_homology_evidence/messages/internal_summary.py',
              'read_details asked for every row (details_limit=ALL), the targets paired strictly with '
              "axis_features, and the pairwise tool's result kept as a unit's features"),
             ('episodes/gene_annotation/sequence_homology_evidence/task.py',
              "counted and reported: what the head's model is shown of its own outcomes and of a child's "
              'identification (the functions as their number)'),
             ('tools/pairwise_blast_comparison.py',
              "the comparison's result is grading_features of the grading it has just kept, with its "
              'observation references'),
             ('tools/bvbrc_blast_search.py',
              "graded_rows calls saved_grading_features once per held source, on the source's first "
              'auxiliary artifact')),
 'leads_to': (('grading/lessons/blast_database_features/context_features/the_context_of_a_hit_list_kept_as_counts_with_no_weight_or_verdict.py',
               'the second half of the database reader: how the support of many hits and their context are '
               'counted so that repeats add no vote and no weight is read as a probability'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/sequence_homology_evidence_bvbrc_blast/a_commission_of_values_and_a_return_of_controlled_facts.py',
               'the whole return of the search Episode whose form is built from the database tables, and '
               'what its parent and its own model are shown of the finding'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/what_comes_back_and_what_goes_up_in_dense_form.py',
               'the path these findings travel above: what the head keeps from a child, what its model is '
               'shown, and what it hands up per target'),
              ('grading/lessons/gene_context_evidence_tool_grading_artifacts/retain_tool_grading/a_tools_whole_grading_kept_beside_its_output_and_read_back_by_source.py',
               'how the grading these readers read back by reference was kept beside its output, and checked '
               'as it is read'),
              ('literature/lessons/literature_sheet_features/row_features/what_is_handed_on_about_a_graded_record_is_a_table_of_features_read_by_code_each_validated_and_an_unknown_is_never_a_zero.py',
               'the variation for a finding whose fields must agree with each other, checked beyond each '
               'field alone, with the same form built from the same tables'))}
