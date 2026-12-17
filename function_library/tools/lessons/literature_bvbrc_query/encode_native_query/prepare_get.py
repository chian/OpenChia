LESSON = {
    "topic": "Turning a checked database request into one reproducible web request that can be run later and recorded",
    "use_when": "building the query to the BV-BRC Data API that an Episode will send, where the request, the rows it "
    "will return and the population it asks about must be kept apart in the record",
    "files": ("task.py",),
    "says": (
        "encode_native_query(request, base_url=..., page_selector=None) checks the request with validate_data_query "
        "and returns a prepared request without sending anything: the original request, the effective request, a "
        "query_population, the field and sort selections, and the native GET (method, URL, public headers, no body, "
        "the query parameters). It sends no token: the requests are public and unauthenticated, and the prepared "
        "request says so. A page request gets the collection's unique key added to the fields and as the last sort, "
        "so rows come back in a fixed order that pages consistently, and the answer says which fields and sort were "
        "defaulted or added; the page limit defaults to 25 and offset to 0. A page_selector {offset, limit} replaces "
        "only the window, so the same query can be paged without changing its population. Values are escaped for "
        "the search syntax (a quote, a wildcard or a word like AND stays data) and then URL-quoted, as two layers. "
        "Several filters are joined by AND. The population holds the endpoint, collection, filters and a hash of "
        "them: it names what is asked about, apart from which window of rows is taken, and it does not claim the "
        "database stands unchanged between requests. The base URL must be http or https with no credentials, query "
        "or fragment. Run the prepared request with a client that executes a prepared request; this module "
        "does no retry, scoring or storing. 25 rows and the 25000 ceiling are the service's paging limits and the "
        "schema's, not decisions of an Episode."
    ),
    "shows": (
        "from function_library.tools.literature_bvbrc_query import encode_native_query\n"
        "request = {'version': 'bvbrc_data_request', 'collection': 'taxonomy', 'mode': 'page', 'limit': 5,\n"
        "    'filters': [{'field': 'taxon_name', 'operator': 'eq', 'value': 'Escherichia coli'}], 'fields': ['taxon_id']}\n"
        "prepared = encode_native_query(request, base_url='https://example.org/api')\n"
        "assert prepared['native_request']['method'] == 'GET'\n"
        "assert prepared['effective_request']['sort'] == [{'field': 'taxon_id', 'direction': 'asc'}]\n"
        "assert 'taxon_name%3A%22Escherichia%20coli%22' in prepared['native_request']['url']"
    ),
    "runs": "python",
}
