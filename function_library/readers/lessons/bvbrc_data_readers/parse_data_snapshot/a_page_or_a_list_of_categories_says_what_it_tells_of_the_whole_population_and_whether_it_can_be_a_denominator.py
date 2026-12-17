LESSON = {'topic': 'A page of rows or a list of categories read from an outside service says what it tells of the '
          'whole matching population: the total the service reported with its exactness, whether that total '
          'can serve as a denominator and why not, how much of the population the page covers and where the '
          'next page would begin, and whether the list of categories is the whole list',
 'use_when': 'a service answers one page of a larger set of matches, or groups the matches by a field and '
             'gives the groups with their counts, and a later step will divide by the total, work out shares '
             'of categories, decide whether to ask for more pages, or conclude that a category is absent; '
             'the reply may be cut short, inexact, or at odds with itself or with the request',
 'files': ('task.py',),
 'says': 'The point: the size of the whole population is what the service reported, never the number of rows '
         'that came, and the sheet says beside it whether it may be used as a denominator, with a reason '
         'when it may not. The same holds for a list of categories: the sheet says whether the list is the '
         'whole of the categories or only a window of it. A step that divides, compares shares or decides to '
         'fetch more reads these facts and never works them out from the rows in hand.\n'
         '\n'
         'THE COUNT AND THE PAGE. The sheet keeps three parts apart. The population: the total the service '
         'reported (numFound), whether it called it exact, where in the reply it came from, the query text '
         'compiled and the query text and filter the service echoed, and the population key of the saved '
         'request. The count: that total, its exactness, and whether it is available as a denominator. The '
         'page: the offset and limit asked, where the reply says it starts, the rows returned and how many '
         'were valid, whether the response is complete, how much of the population the page covers, and '
         "where the next page would begin. Exactness is only what the reply says: 'exact' or 'inexact' as "
         "the service flags it, 'provider_reported' when it says nothing, 'unknown' when there is no total.\n"
         '\n'
         'The count is available only when nothing contradicts it. A population conflict is recorded, and '
         'the total kept beside it, when the service echoes a query text other than the one sent, a filter '
         "other than the public documents' only, or any parameter other than what was sent; when the "
         'Content-Range header disagrees with the body (its start, its end against the rows returned, its '
         'total) or is repeated differently; when the reply starts somewhere other than the offset asked; '
         'when start plus rows returned passes the total; or when more rows than the limit came back. The '
         "reason for 'unavailable' is the first that holds, in this order: 'transport_incomplete' (the body "
         "was not captured whole), 'native_partial_results' (the service flagged a partial answer), "
         "'native_value_invalid' (a native error or a fault of the reply's form), 'population_conflict', "
         "'native_value_invalid' again (when the only fault is a start or total that is not a non-negative "
         "integer, or an exactness flag that is not true or false), 'unknown_denominator' (no total). This "
         'reader records a missing total as a value that is not a non-negative integer, so a reply with no '
         "total gets 'native_value_invalid' and an incomplete response; the reason 'unknown_denominator' is "
         'in the code but this reader does not reach it.\n'
         '\n'
         "Coverage is stated, not assumed: 'complete' only when the response is complete, the total exact, "
         "the offset 0, the total equal to the rows returned and every row valid; 'subset' when a total is "
         'known and the page starts after 0 or the total is more than the rows returned; otherwise '
         "'unknown', which is also what any page whose population facts carry any issue gets (a conflict, or "
         'a start, total or exactness flag not of its kind). The next offset is the offset plus the rows '
         'actually returned, given only when rows came, the response is complete, and more matches remain '
         "('reported_more'); the basis 'total_unknown' is in the code, but a missing total already makes the "
         'response incomplete, so this reader does not reach it. The reader never fetches that page: it says '
         'where it would start, and whether to ask for it is for the step that decides.\n'
         '\n'
         'THE LIST OF CATEGORIES. In category mode the reply has no rows. The reader takes the flat list of '
         'alternating term and count for the field asked and makes one bucket for each pair: the term (text, '
         'or null for the bucket of documents with no value), the count, its path in the bytes, and a '
         'status. A bucket is invalid when the list has an odd length, a term is not text or null, a count '
         'is not a non-negative integer, a term is repeated, or the no-value bucket appears though it was '
         "not asked for. A copy of the counts given in a response header must equal the body's, and kinds of "
         'grouping other than by field (queries, ranges, intervals, heatmaps) are reported. A header copy '
         'that differs from the body, more non-missing buckets than the limit asked, or a bucket count above '
         'an exact total, is a population conflict: the count becomes unavailable with that reason, the '
         'response is no longer complete, and the window is invalid.\n'
         '\n'
         "The window says how much of the list is in hand: 'invalid' when anything above went wrong; "
         "'more_unknown' when the non-missing buckets returned reach the limit, because more may exist and "
         "the reply cannot say; 'exhausted_window' when fewer came back than the limit, so none were left "
         "after the offset. The list is the whole set of categories ('all_categories_complete') only when "
         'the response is complete, the window exhausted, the offset 0, the minimum count 1 or less, and the '
         'no-value bucket asked for; otherwise it may leave categories out and says so by staying false. So '
         'a step that wants to conclude a category is absent asks from offset 0 for the no-value bucket, a '
         'minimum count of 1 and a limit the list stays under.\n'
         '\n'
         'WHERE THESE FACTS ARE USED. The page counts take the total from here, never the length of the '
         'rows, and refuse a sheet whose count, population and page disagree about the total or its '
         "exactness. A share of a category is the bucket's count over the same response's exact total, with "
         'numerator and denominator kept either way; the counts of buckets are never added to make a '
         'denominator, because a field with several values puts one document in several buckets; and a share '
         "that cannot be had carries its reason (a total of zero is 'empty_population', not a share of zero; "
         "an inexact total is 'inexact_population'). The check of a kept sheet makes the window and the "
         'completeness over from the buckets and leaves the count and population parts to these '
         'calculators.\n'
         '\n'
         'When to use this design: where a total is the denominator of a fraction or the sign of whether '
         'more must be fetched, or where a distribution over a field is the question, and the reply may be '
         'truncated or inconsistent. Taking the rows received as the total turns every cut-off page into the '
         'whole population; a list of pairs returned without its window and completeness lets a category '
         'left out pass for one that is absent. Where a page is only looked at, or a list is used only to '
         'see whether one given term is present, none of this is needed.\n'
         '\n'
         'Fixed values: none that an Episode decides. The public-documents filter and the echoed-parameter '
         'checks are the contract of the saved request, verified by automatic code; the offset, limit, '
         'minimum count and whether the no-value bucket is asked for are chosen in the request of the '
         "Episode's step, and the reader only reports what that choice leaves known.",
 'shows': 'import json\n'
          'from function_library.acquisition.gene_context_evidence_acquisition import SourceSnapshot\n'
          'from function_library.acquisition.gene_context_evidence_bvbrc_data_query import '
          'encode_native_query\n'
          'from function_library.readers.bvbrc_data_readers import parse_data_snapshot\n'
          '\n'
          'def reader(request):\n'
          '    prepared = encode_native_query(request, base_url="https://www.bv-brc.org/api")\n'
          '    native = prepared["native_request"]\n'
          '    params = {item["name"]: item["value"] for item in native["query_parameters"]}\n'
          '    params["fq"] = "public:true"\n'
          '    transport = {"status": 200, "header_items": [], "effective_url": native["url"], '
          '"automatic_redirects": False,\n'
          '                 "body_complete": True, "request": {"method": native["method"], "url": '
          'native["url"],\n'
          '                                                    "headers": native["headers"], "body": None}}\n'
          '    def read(total, docs, facet_pairs=None, echoed=None, complete=True):\n'
          '        reply = {"responseHeader": {"status": 0, "params": dict(params, **(echoed or {}))},\n'
          '                 "response": {"numFound": total, "start": 0, "numFoundExact": True, "docs": '
          'docs}}\n'
          '        if facet_pairs is not None:\n'
          '            reply["facet_counts"] = {"facet_fields": {request["facet"]["field"]: facet_pairs}}\n'
          '        snapshot = SourceSnapshot("bvbrc_data", native["url"], prepared["effective_request"], '
          '"t",\n'
          '                                  json.dumps(reply).encode(), "application/solr+json",\n'
          '                                  dict(transport, body_complete=complete))\n'
          '        return parse_data_snapshot(snapshot, prepared=prepared)["sheet"]\n'
          '    return read\n'
          '\n'
          'page = reader({"version": "bvbrc_data_request", "collection": "genome", "mode": "page", '
          '"filters": []})\n'
          'one = [{"genome_id": "a"}]\n'
          'whole = page(1, one)\n'
          'assert whole["page"]["population_coverage"] == "complete" and whole["count"]["availability"] == '
          '"available"\n'
          'more = page(40, one)\n'
          'assert more["page"]["population_coverage"] == "subset" and more["page"]["next_offset"] == 1\n'
          'assert more["page"]["next_offset_basis"] == "reported_more"\n'
          'conflict = page(1, one, echoed={"q": "something else"})\n'
          'assert conflict["count"]["availability"] == "unavailable" and conflict["count"]["reason"] == '
          '"population_conflict"\n'
          'assert conflict["count"]["reported_value"] == 1\n'
          'cut = page(1, one, complete=False)\n'
          'assert cut["count"]["reason"] == "transport_incomplete" and cut["page"]["next_offset"] is None\n'
          '\n'
          'facet = {"field": "taxon_lineage_names", "offset": 0, "limit": 2, "min_count": 1, "sort": '
          '"count", "include_missing": False}\n'
          'grouped = reader({"version": "bvbrc_data_request", "collection": "genome", "mode": "facet", '
          '"facet": facet,\n'
          '                  "filters": [{"field": "taxon_id", "operator": "eq", "value": 562}]})\n'
          'full = grouped(10, [], ["Bacteria", 6, "Proteobacteria", 3])["facets"][0]\n'
          'assert full["bucket_window_status"] == "more_unknown" and full["all_categories_complete"] is '
          'False\n'
          'short = grouped(10, [], ["Bacteria", 6])["facets"][0]\n'
          'assert short["bucket_window_status"] == "exhausted_window" and short["all_categories_complete"] '
          'is False\n'
          'impossible = grouped(10, [], ["Bacteria", 6, "Proteobacteria", 30])\n'
          'assert impossible["facets"][0]["bucket_window_status"] == "invalid"\n'
          'assert impossible["count"]["reason"] == "population_conflict"\n'
          '\n'
          'everything = reader({"version": "bvbrc_data_request", "collection": "genome", "mode": "facet",\n'
          '                     "facet": dict(facet, include_missing=True),\n'
          '                     "filters": [{"field": "taxon_id", "operator": "eq", "value": 562}]})\n'
          'listed = everything(10, [], ["Bacteria", 6, None, 4])["facets"][0]\n'
          'assert listed["bucket_window_status"] == "exhausted_window" and listed["all_categories_complete"] '
          'is True\n'
          'assert listed["buckets"][1]["is_missing_bucket"] is True\n',
 'runs': 'python',
 'seen_in': (('readers/bvbrc_data_readers.py',
              '_decode_native_payload builds the population, count and page parts and the reason for an '
              'unavailable count; _facets builds the buckets, the window and the completeness of a list of '
              'categories; _validated_sheet makes the window and completeness over'),
             ('readers/gene_context_evidence_bvbrc_data_fields.py',
              'facet_supported for each field decides which fields a list of categories may be asked for; '
              'the closed list of unavailable reasons the count and the shares use'),
             ('readers/sequence_homology_evidence_bvbrc_data_fields.py',
              'the same flags and reasons in the other copy of the table'),
             ('calculations/bvbrc_data_calculators.py',
              'calculate_page_counts takes the reported total, never the length of the rows, and refuses '
              'disagreeing population parts; _denominator_reason and calculate_facet_fractions give a share '
              'only over an exact total from the same response, with its reason otherwise'),
             ('acquisition/api_bvbrc.py',
              '_parse, the reader of the plain form of request, also starts the next page after the rows '
              'that really came, and takes the total from the Content-Range text'),
             ('readers/bvbrc_data_views.py',
              'the facts a receiver is shown about the page, the count and the buckets are projected from '
              'these parts'),
             ('records/bvbrc_data_publication.py',
              'the page components worked from this sheet are kept in the grading')),
 'leads_to': (('readers/lessons/bvbrc_data_readers/parse_data_snapshot/a_reply_becomes_controlled_data_through_one_frozen_field_table_after_it_is_shown_to_answer_the_saved_request.py',
               'The path this sheet is made on: the frozen field table, the check that the reply answers the '
               'saved request, each value kept as written, and the check of a kept sheet.'),
              ('calculations/lessons/phylogeny_calculation_contracts/quantity/a_worked_out_number_carries_its_numerator_denominator_unit_and_population_and_is_empty_with_a_reason_never_zero.py',
               "How a share is worked out from these facts, over the same response's exact total and never "
               'the sum of the buckets, and each reason a share is refused.'),
              ('acquisition/lessons/api_bvbrc/BVBRCDataService/a_search_service_that_answers_at_once_is_one_fixed_path_prepared_whole_sent_as_saved_kept_as_it_came_and_never_asked_twice_for_the_same_page.py',
               'How the request side starts the next page after the rows that really came and never asks the '
               'service twice for the same page.'))}
