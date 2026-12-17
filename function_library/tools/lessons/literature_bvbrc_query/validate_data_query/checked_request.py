LESSON = {
    "topic": "A request to a public gene-and-genome database checked against the fields it supports before it is sent",
    "use_when": "an Episode lets a model fill out a query to the BV-BRC Data API (genomes, genome features, taxonomy, "
    "feature sequences) and the request must be refused with a stated reason rather than sent wrong",
    "files": ("task.py",),
    "says": (
        "validate_data_query(request) returns a detached copy of the request, unchanged (no defaults added, no "
        "network, no files), or raises a ContractError whose code says what is wrong. The request is a form: "
        "version 'bvbrc_data_request', collection, mode ('page', 'count' or 'facet'), filters, and for a page "
        "optional fields, sort, offset and limit; for a facet a facet block. It is refused if it holds anything not "
        "JSON (a tuple, a non-text key, a non-finite number, a cycle), if a count or facet request carries fields, "
        "sort, offset or limit, if a page or count carries a facet or a facet request lacks one, and if any "
        "collection, field, operator or value type does not fit the field registry. The registry holds only the four "
        "collections this reader uses (genome_feature, genome, taxonomy, feature_sequence) and, for each field, its "
        "type and whether it may be matched exactly, ranged, tested for existence, sorted and faceted; for example "
        "a text sequence cannot be filtered or sorted, and range needs a number field. "
        "A case-insensitive text field (gene, product, genome_name, taxon_name) may be matched with eq or in, as a "
        "whole-value phrase, which is how an Episode looks up the organism or gene a paper names by its written "
        "name; use it for that, and use the exact-key fields (ids, accessions, md5) when the identifier is known. "
        "A range needs at least one bound and an inclusive bound needs a value; integers are not floats, so 2.0 does "
        "not pass for an int field. The page limit may be 1 to 25000: that is the schema's own ceiling for one "
        "request, a limit of the service's request size and not a decision of an Episode, which still sets its own "
        "limit under it."
    ),
    "shows": (
        "from function_library.tools.literature_bvbrc_query import validate_data_query\n"
        "request = {'version': 'bvbrc_data_request', 'collection': 'taxonomy', 'mode': 'page', 'limit': 5,\n"
        "    'filters': [{'field': 'taxon_name', 'operator': 'eq', 'value': 'Escherichia coli'}]}\n"
        "assert validate_data_query(request) == request\n"
        "try:\n"
        "    validate_data_query({**request, 'filters': [{'field': 'sequence', 'operator': 'eq', 'value': 'ACGT'}]})\n"
        "except Exception as error:\n"
        "    refused = str(error)\n"
        "assert 'bvbrc' in refused"
    ),
    "runs": "python",
}
