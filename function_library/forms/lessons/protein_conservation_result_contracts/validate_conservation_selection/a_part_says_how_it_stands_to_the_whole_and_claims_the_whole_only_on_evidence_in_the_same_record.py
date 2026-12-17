LESSON = {'topic': 'A part says how it stands to the whole: what it covers, how much was kept, selected, returned and '
          'left out, what could not be known, and it calls itself complete, all or validated only when the '
          'evidence is in the same record',
 'use_when': 'returning part of something large to the Episode that decides from it (a page of a stored '
             'table, a window of a long text or sequence, the members of a list that match a filter, the '
             'rows a program gave back for a list of requested items, a matrix read from a file that may be '
             'cut short, a check run over a sample or over everything), so that the receiver can tell from '
             'the result alone how much of the whole it holds, what was left out, what could not be known, '
             'and whether a claim of complete can be trusted',
 'files': ('messages/final_to_parent.py', 'messages/msg_to_child.py', 'task.py'),
 'with': ('conservation_public_value',),
 'says': 'The point. A result that is a part of something carries, in its own record, how it stands to the '
         'whole: the selection or request it answers, counts of what exists, what was selected, what was '
         'returned and what was left out, each item under its own place in the whole, and a word for how '
         "complete it is. The receiver's next decision (ask for the next page, ask again, take a matrix as a "
         'population, rely on a set as whole) turns on exactly that, and the record lets it decide without '
         'being handed the whole and without trusting a label.\n'
         '\n'
         'What every member of this family does, and what to copy:\n'
         "1. Counts are measured from what is held and recomputed by the validator; a record's own figures "
         'are never believed. The page counts are recomputed from the selection and the rows; the lists of '
         'selectors that matched nothing and of rows that matched no selector must equal what the rows show; '
         'the start, end and omitted prefix and suffix of a window are recomputed from offset, limit and the '
         "native length; a list's member counts must add up to the source's count.\n"
         '2. Unknown is null, never zero, and is kept apart from absent. A count that cannot be known is '
         'null (no alignment at all; a tree output whose count did not parse; a list whose source state is '
         'null or invalid), while an absent list has a count of 0; a field a program reported is null '
         'exactly when it names why (native_field_absent, native_field_invalid, ambiguous_population). An '
         'alignment whose rows do not share one length has a null column count, which the docstring gives as '
         'the reason: it prevents treating an incomplete or unequal matrix as a complete population, and a '
         'request for all columns of it is left unresolved (output_column_dimension_unresolved). Where the '
         'input records are not all available, an output row with no matching input is '
         "'unavailable_input_records', not 'unmatched_output_label', and the list of unmatched inputs is "
         "null, not empty. An extraction that returned no rows says 'unknown', not an empty selection.\n"
         '3. Each item keeps its place in the whole and nothing is renumbered: a returned alignment row '
         "keeps its row_index, a node its node_index, an extracted row the program's own row ordinal (gaps "
         'stay gaps), a list member its source ordinal and pointer (/features/<n>, ordinals strictly '
         "increasing and below the source's count; an evidence row lies under the item that owns them, its "
         'ordinals increasing within that owner).\n'
         '4. Whatever was asked for and is not there is accounted for, never dropped. From a stored result '
         'the requester can name only what was kept, so an index outside it is refused '
         '(selection_outside_retained_values, selection_tree_unavailable). From an outside source it is '
         'recorded: selectors nothing matched are listed, a record past the end of a response is '
         "'not_in_response' with its failure code, an ordinal past the end of a list answers no member and "
         'carries selected_ordinal_unavailable, and every page asked for has a reply or a top-level failure '
         'naming it.\n'
         "5. 'Complete', 'all' and 'validated' are conclusions that code rechecks from facts in the same "
         'record, never flags a producer sets, and a record that is less than complete is still valid: it '
         'says so. The words are closed sets (complete, partial, truncated, unknown; complete_selection, '
         'partial_selection, unknown; all_sequences, selected_sample, unknown; validated, unverified, '
         'incompatible), and the state of the run must agree with them: in the conservation value a parser '
         "status 'ok' needs a complete alignment, 'partial' a partial one with rows, 'invalid' a partial one "
         'with none.\n'
         '\n'
         'The variations, what was adjusted, and when a designer wants each:\n'
         '- A matrix read from a file that may be cut short (validate_alignment_document). Observed row and '
         'column counts are measured from the rows kept; for relaxed PHYLIP only rows of exactly the '
         'declared width count as observed, so rows read in part stay in the rows but cannot raise the '
         'count, and the observed counts must equal the declared ones whenever the column count is given. '
         "'complete' needs a column count and a label on every row (and for PHYLIP every declared row read); "
         'an empty alignment with a column count must be complete. Want this where a later calculation takes '
         'its population from the record; where the source cannot be partial a single count is enough.\n'
         "- A page of a stored result, chosen by the requester (the conservation value's rows and sites; the "
         "phylogeny value's trees, and each tree's nodes and distances). The selection gives an optional "
         "list of indices (each once; its order is the page's order) and an offset and limit that cut the "
         'page from that list or from everything. Each table carries retained, selected (before the page is '
         'cut), returned and omitted (selected minus returned). The projection copies and recalculates '
         'nothing. Adjusted in conservation: a table can be wholly unavailable (no alignment, no calculated '
         'sites), and then a selection of all or of named indices gives a null selected count and an empty '
         'page while an empty list gives 0. Adjusted in phylogeny: trees are chosen by role, a role once '
         "only; the retained tree count is null when any output's count is unknown, the selected count is "
         'null when a role chosen without explicit indices has an unknown count, and one node window and one '
         'distance window apply to every chosen tree. In both the validator trusts a view without the stored '
         "sheet by recomputing the counts from the view's own content (the node count from the tip and "
         'internal counts of the summary, the distance count from the pair requests). Want this where the '
         'full table is large and a parent reads it by pages: the omitted count tells it a short page from a '
         'short result, and it asks for more by raising the offset.\n'
         "- A window of a long value (the selected returns' text and sequence windows; the effective range "
         'of a sequence extracted by a range). A text window repeats offset and limit, states the native '
         'length, and the validator recomputes start = min(offset, length), end = min(offset + limit, '
         'length), the omitted prefix and suffix, and one extent word (offset_past_end, empty_value, '
         'whole_value, window); a field not in the source makes the text and all these numbers null with the '
         "extent 'unavailable'. A sequence window holds 0 <= start < end <= length and states the full "
         'length and digest. An extracted range starts where the requested range starts, is as long as what '
         "came back, and, when the full length is known, ends at the requested end or the sequence's end, "
         'whichever comes first. Want this where the receiver takes a piece and relies on its place; where '
         'it always needs the whole value, it asks for the whole as a grant instead.\n'
         "- A list filtered by a selector (the selected returns' features, evidence rows and cross "
         'references). Each listed member is matched, indeterminate or unavailable; members filtered out are '
         "only counted, as excluded; the four counts add up to the source's member count; a selector of "
         "'all' excludes none. Adjusted for selectors whose membership can be undecidable: with an interval "
         "overlap, a feature has an exact interval only when both ends are present with 'EXACT' modifiers, "
         'the start is not after the end and it sits on the entry sequence (the native one-based inclusive '
         'pair becomes [start - 1, end]); a feature without one is listed as indeterminate, not dropped and '
         'not counted as a match, and a feature that sits on another explicit sequence is refused under this '
         'selector; with a database selector, a cross reference whose database token could not be read '
         'exactly is indeterminate. Indeterminate is allowed only with these two selectors, and with them a '
         'member with no value must be indeterminate; with the others a member with no value is unavailable '
         'and carries a failure, and a matched member always has a value. Want this where a filtered list '
         'answers a decision; where the list is short and always wanted whole, ask for all.\n'
         '- Rows a program gave back for a list of requested items (the BLAST database extraction, standard '
         'and VDB). Each row is tied to the selectors it matches by a stated association (exact, explicit, '
         'unresolved, or, in the VDB one, not_applicable when the whole database was enumerated); missing '
         'selectors and unexpected rows must equal what the rows show; a row without a symbol count carries '
         'a failure saying why. complete_selection is accepted only as a conjunction the validator '
         'recomputes. Standard: no missing selector, no unexpected row, every row complete, the output '
         'complete, the run succeeded, and no parse or association failure; a complete row needs a count; '
         'and a length the program reported is compared with the count only when it describes the same '
         'sequence (the returned one, or the full one when no range was asked for). VDB, adjusted for an '
         'extraction from several member databases that may also be a whole enumeration: rows are in '
         'increasing native order with the line number the ordinal plus one; complete_selection also needs '
         'no failure at all, the writer closed, the file inventory complete and the error stream complete as '
         'well as the output; a complete row needs a count and no failure; invalid symbols must carry '
         'sequence_symbol_invalid, a reported length (which here always describes the returned sequence) '
         'that differs from the count of valid symbols must carry sequence_length_conflict, and a row whose '
         'identifier fits more than one member is bound to none and carries supplied_binding_conflict. Want '
         'the stricter conjunction where any failure on the record, or an unclosed stream, could mean rows '
         'are missing.\n'
         '- A check over a sample or over everything (the BLAST integrity record and the record of a built '
         'database). The scope is all_sequences, selected_sample or unknown. A pass or fail of the integrity '
         'check must be backed by evidence in the output streams and by a diagnostic of the matching '
         'category (check_pass or check_failure), and a pass needs a succeeded run. A full-check pass needs '
         'the scope all_sequences; that scope needs a full-check observation backed by evidence in the '
         'output streams and, when both are known, the number checked equal to the population; sampled '
         'identifiers are allowed only with selected_sample, and a sample can never carry a full-check pass '
         "(sampled_full_integrity_claim). A built database is 'validated' only with a complete inventory, a "
         "succeeded run and a passing full integrity check whose evidence is the checker's text output, and "
         'an inventory called complete needs the writer closed and every output complete with a path; '
         "without that it says 'unverified' or 'incompatible' and is still valid. Where two facts the "
         'program reported about a database disagree (two exact counts or format versions of one thing, a '
         "residue unit that is neither the molecule's own nor 'symbols', a built format other than the one "
         'asked for), the record does not choose between them: it must carry the conflict '
         '(database_metadata_conflict, database_kind_conflict, incompatible_database_format). Want this '
         'where a later decision depends on the whole set having been seen.\n'
         "- A reply to a request on a paged source (the selected returns' pages). whole_query_complete may "
         'be true only when the body was complete JSON and it is a single record or pagination metadata is '
         'available; a next link present forbids it; the native record count is null unless the body was '
         'complete JSON; the counts of records requested, returned and undecided are recomputed from the '
         'replies. Want this where the receiver acts on what is missing as well as on what is there; for one '
         'small record that is always complete the status block is more than is needed.\n'
         '\n'
         "Fixed numbers: none takes a decision from an Episode. How much to take is the requester's: a "
         "stored page's offset and limit have no default and no maximum (the limit may be 0), and a text "
         "window's limit has a floor of 1. The closed words above and 'the number checked equals the "
         "population' are what the words mean.",
 'shows': 'from function_library.forms.phylogeny_format_contracts import validate_alignment_document\n'
          'from function_library.forms.protein_conservation_result_contracts import (\n'
          '    bind_conservation_population, conservation_public_value)\n'
          '\n'
          'art = {"raw_artifact_ref": "raw:t1", "source_ref": "src:t1", "sha256": "0" * 64}\n'
          'def row(i, header, sequence):\n'
          '    where = {"artifact": art, "byte_start_0based": 0, "byte_end_0based_exclusive": 5, '
          '"line_start_1based": None,\n'
          '             "line_end_1based_inclusive": None, "xml_path": None}\n'
          '    return {"row_index": i, "raw_header": header, "member_label": header.split()[0], "sequence": '
          'sequence,\n'
          '            "source_location": where}\n'
          'alignment = {"alignment_id": "raw:t1#alignment", "artifact": art, "format": "aligned_fasta", '
          '"layout": "fasta",\n'
          '             "id_rule": "first_whitespace_token", "encoding": "ascii", "declared_row_count": '
          'None,\n'
          '             "declared_column_count": None, "observed_row_count": 2, "observed_column_count": 3,\n'
          '             "completeness": "complete", "rows": [row(0, "x desc", "AC-"), row(1, "y", "AC")]}\n'
          'try:\n'
          '    validate_alignment_document(alignment)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "phylogeny_alignment_column_count_conflict"\n'
          'alignment.update(observed_column_count=None, completeness="partial")\n'
          'validate_alignment_document(alignment)\n'
          'request = {"kind": "all_output_rows_and_columns", "label": "all", "completeness": "complete"}\n'
          'print(bind_conservation_population(request, alignment=alignment, evidence=[])["resolution"])\n'
          'value = conservation_public_value(alignment=alignment, population_request=request, '
          'population=None,\n'
          '    components=None, input_record=None, issues=[],\n'
          '    native_execution={"state": "completed", "returncode": 0, "reported_version": None,\n'
          '        "alphabet": {"state": "unknown", "value": None}, "parser_status": "partial",\n'
          '        "output_capture": {"state": "complete", "retained_size_bytes": 20, "original_size_bytes": '
          '20}},\n'
          '    associations={"state": "unavailable", "unmatched_input_record_ordinals": None,\n'
          '        "rows": [{"output_row_index": i, "input_record_ordinals": [], "state": '
          '"unavailable_input_records"}\n'
          '                 for i in (0, 1)]},\n'
          '    selection={"version": "protein_conservation_selection",\n'
          '        "native_rows": {"row_indices": None, "offset": 0, "limit": 1},\n'
          '        "sites": {"columns_0based": None, "offset": 0, "limit": 5}})\n'
          'print(value["accounting"]["native_rows"])\n'
          'print(value["accounting"]["sites"])',
 'runs': 'python',
 'seen_in': (('forms/protein_conservation_result_contracts.py',
              '_accounting, _view_indices and _page make the four counts and the page; '
              'conservation_public_value copies the page and _validate_value recomputes it; a wholly '
              "unavailable table gives null counts; bind_conservation_population leaves 'all' unresolved on "
              "a null column count; _associations keeps 'unavailable_input_records' apart from "
              "'unmatched_output_label'; _execution ties the parser status to the alignment's completeness"),
             ('forms/protein_phylogeny_result_contracts.py',
              'project_phylogeny_value and validate_phylogeny_value: trees chosen by role, one node window '
              "and one distance window for every tree, null tree counts where an output's count is unknown, "
              "and counts recomputed from the view's own summary and pair requests"),
             ('forms/phylogeny_format_contracts.py',
              'validate_alignment_document: observed counts measured from the rows kept, the four '
              "completeness words, a null column count for an unequal or cut-short matrix, and 'complete' "
              'refused unless the counts allow it'),
             ('forms/sequence_homology_evidence_blast_utility_contracts.py',
              '_extraction (standard): missing selectors and unexpected rows recomputed, the effective range '
              'of an extracted sequence, complete_selection as a conjunction; _integrity: all_sequences '
              "against selected_sample; _artifact_set: 'validated' only on full integrity evidence"),
             ('forms/sequence_homology_evidence_blast_vdb_utility_contracts.py',
              'validate_vdb_sequence_extraction: rows kept in native order with gaps, the stricter '
              'complete_selection, and the failure codes a row must carry for invalid symbols, a length '
              'conflict and a binding to several members; the normalized sequence and its count of valid '
              'symbols are recomputed with normalize_blast_utility_sequence_symbols'),
             ('forms/*_evidence_blast_utility_contracts.py',
              'the copies for other kinds of evidence hold the same checks; only their import lines differ'),
             ('forms/*_evidence_blast_vdb_utility_contracts.py', 'the same for the VDB extraction'),
             ('forms/uniprot_return_contracts.py',
              '_text (a text window recomputed from offset, limit and length), _collection (matched, '
              "indeterminate, unavailable and excluded counts that add up to the source's count) and _page "
              '(whole_query_complete and the next link); _incomplete is where absence and partiality '
              "propagate to a reply's status"),
             ('readers/phylogeny_formats.py',
              "the producer of the alignment counts: parse_aligned_fasta sets 'partial' and a null column "
              "count on a reader error or unequal lengths; parse_relaxed_phylip sets 'truncated' when rows "
              'or columns fell short of the declared size'),
             ('tools/sequence_homology_evidence_blast_database_extraction.py',
              'the producer of an extraction: complete_selection only when nothing failed and nothing is '
              'missing or unexpected, partial_selection when there are rows, else unknown')),
 'leads_to': (('forms/lessons/sequence_homology_evidence_communication/form_with_facts/what_a_parent_is_handed_judgements_a_model_fills_and_recorded_facts_code_fills.py',
               'how the value whose page this is is assembled from supplied parts with nothing calculated, '
               'goes up as a Return with the one reference the host grants, and is read again by that '
               'reference in read_stored mode for other pages'),
              ('forms/lessons/sequence_homology_evidence_sequence_masking_contracts/validate_sequence_masking_record/nothing_is_joined_chosen_or_written_without_stated_proof.py',
               'what a calculation over the part may take as its population, and the reason it gives when it '
               'may take none'),
              ('forms/lessons/uniprot_return_contracts/uniprot_selected_return_schema/a_parent_asks_by_selection_and_gets_back_one_checked_reply_for_each_request.py',
               "where the selection a page answers is held while the answer is made (in the parent's form, "
               'or repeated in the answer itself) and whether the answer comes whole or a page at a time'),
              ('forms/lessons/protein_conservation_result_contracts/conservation_fact_sources/a_kind_of_recorded_fact_is_registered_by_its_source_and_the_ways_sources_register_differ.py',
               "how a returned part is registered so that a parent's form must carry it exactly"),
              ('forms/lessons/uniprot_return_contracts/validate_uniprot_selected_values/every_thing_asked_for_comes_back_where_it_lies_or_is_accounted_for_at_every_level.py',
               'how each answer echoes its request, carries its place and has its status recomputed'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/what_a_program_got_wrong_is_written_into_the_record_and_never_raised.py',
               'the failure records and observations a less-than-complete result carries in place of an '
               'exception'),
              ('forms/lessons/sequence_homology_evidence_blast_vdb_utility_contracts/validate_vdb_utility_context/a_run_of_an_outside_program_is_checked_as_a_chain_from_request_to_supplied_context_to_result.py',
               'where two reported facts disagree, the record keeps both and carries the conflict'),
              ('readers/lessons/phylogeny_formats/parse_newick/one_pattern_for_readers_of_supplied_bytes_and_what_each_format_adjusts.py',
               'the reader that measures the counts an alignment record states'))}
