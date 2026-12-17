LESSON = {
    "topic": "The candidates a deciding model picks from are made by code before anything is measured: each once, each named by the id the measure, the view, the pick and the next step all use, and each holding exactly what the next step will be given; one long source cut into parts by its structure, or an outside service's hit lists read into fixed fields and joined by any shared identifier",
    "use_when": "building the list a deciding model picks from out of what an Episode holds: cutting a long document that mixes tables and prose into parts for readers that read byte windows; reading the result lists of an outside search service into controlled data, keeping only the items the next step can open and offering each item once although several lists or identifiers name it; telling the kinds of stored sources apart by their records; knowing whether an item is already held, already examined, or held without the text the next step needs",
    "files": ("messages/internal_summary.py", "task.py"),
    "with": ("provider_hits", "hit_candidate", "source_kind", "is_search_response", "is_article", "article_sources", "articles_held_with_text"),
    "says": (
        "The point. Code makes the candidates, and makes them the same way every time, before they are measured or "
        "offered: every candidate once, under one id that the measuring unit, the view the chooser reads, the pick and "
        "the step after the pick all use with nothing translated between them, and holding exactly what the step after "
        "the pick will be handed. The functions are pure and only read, so each caller that makes the list (the unit "
        "that measures and the summary that offers) gets the same candidates under the same ids. Two variations.\n"
        "Parts of one long source (page_candidates, in literature_page_content.py). The bytes of the commissioned "
        "representation are cut into every table region (id 'source_table:<hash>' of its kind, span and text) and "
        "every non-blank prose chunk of the text between the tables (id 'prose_chunk:<index>'), each with its start "
        "and end as UTF-8 byte offsets, in document order; a table also carries the kind it parsed as. The offsets are "
        "bytes because the children that read a part read a byte window of the original representation. Tables are "
        "found by structure, never by a word: an HTML table of at least two rows; a markdown table (lines with pipes and "
        "a separator line); tab-separated lines (three or more); comma- or semicolon-separated lines (four or more); "
        "columns set apart by runs of spaces (four or more); for the last three at least three lines of two or more "
        "cells must exist and at least three quarters of them hold the same count. Where two regions overlap, the "
        "earlier start wins, then the kind in that order, then the longer. Prose is chunked segment by segment between "
        "the tables and not over the text with the tables blanked, because a reader reads the original bytes of its "
        "window and a chunk spanning a table would hand the table's bytes to a reader sent for prose. Chunks are 2,000 "
        "characters with 200 of overlap; a blank chunk is dropped; when no more than 200 characters of a segment are "
        "left after a chunk, chunk_spans stops there, so those last characters lie in no chunk and no part offers them. candidate_text gives a part's text from the bytes. The "
        "measuring unit (assess_content in page/task.py) and the page's summary both cut the same bytes with "
        "page_candidates, so they agree on every part. report_windows gives the child that reads the rest in order its "
        "windows: the remaining prose chunks only, consecutive ones that touch or overlap joined into one byte window of "
        "at most 1,000,000 bytes, a gap (a chunk already read, a table) starting a new one; each remaining chunk lies in "
        "exactly one window, so what is read next is exactly what is left. A part is used once: a chunk or table when it "
        "is handed to a child, a prose chunk also when it lies inside the span of a record a report child returned "
        "(consumed_candidates in the page's summary).\n"
        "Hit lists of an outside search service (search_result_assessment.py). A stored source is told by its own "
        "record's fields, never by reading its content: source_kind says search_response when the provider and the "
        "address are the service's search (is_search_response: the provider alone does not tell, since the same "
        "provider's fetched full texts are stored beside the hit lists), article when it is that provider's, not "
        "a hit list, and carries an accession and a text reference (is_article: all four needed), and other otherwise "
        "(a file listing, a version listing, a caller's file), which is no error and is passed over. The listing unit "
        "keeps only the search responses among what an operation produced, and the summary raises ValueError naming a "
        "result list that is not a search response instead of reading hits out of something else. provider_hits reads "
        "one response into hits in the provider's order, each with the same seven fields (pmcid, pmid, doi, title, "
        "journal, year as text, abstract), a missing identifier None and a missing text empty, so what comes after is "
        "written once against one shape. Only a hit with a PMCID is kept, because the PMCID is what the full-text fetch "
        "takes: a hit without one is passed over, not guessed at or listed with a flag. A body that is not JSON or holds "
        "no result list raises. ranked_hits joins the responses in the order held: two hits that share any one of "
        "PMCID, PMID or DOI are one publication and the first keeps its place; a missing identifier is never compared; "
        "ranks are given after the join, so they run 1, 2, 3 among the hits that can be opened. The papers a database "
        "lists for the target's own records join the list after the search hits by the same three identifiers "
        "(IDENTIFIERS, used by merge_listed), and are read with the same provider_hits (with_full_text). hit_candidate "
        "makes a hit into the candidate {result_id, provider_rank, title, description}: the result_id is the PMCID, "
        "the id the fetch takes, and the description is the journal, the year and the abstract the provider returned, "
        "put together as one text ('<journal>, <year>. <abstract>'); a candidate has no text of its own, so its description is what the measuring model reads "
        "and what the chooser sees, and for another list the description is where to put what a reader needs to judge "
        "the item. article_sources gives, for each accession, the sorted references of every stored source record "
        "('source_...') of the provider with that accession and a text reference: an article is told by what it is, "
        "so a paper fetched twice is one article and what was examined stays examined whichever record is looked at. "
        "The summary leaves out every hit whose article any examined reference names (those the parent passed as "
        "examined and those of this Episode's pages), so a paper examined earlier is not offered again however it is "
        "held. articles_held_with_text narrows that to the sources whose text the records hold too: holding a source "
        "record is not holding the text it names, and an Episode handed only the source record of a paper fetched "
        "elsewhere knows the article but cannot give its text to a page. fetch_search_hit opens an article held with "
        "its text without a new fetch, so the article keeps one record, and fetches one held without it; taking such a "
        "paper as held would make the page fail on a record it does not have. Use article_sources to ask whether an "
        "item is already known or examined, which needs no text; articles_held_with_text to ask whether its text can be "
        "opened now.\n"
        "When a designer wants which. Cut by structure when the candidates are parts of one long document, read by "
        "children that are handed byte windows, and a child sent for one kind of part must not be handed another. Read "
        "into fixed fields and join by identifiers when the candidates come from outside lists that may name one item "
        "more than once under different identifiers, and some items cannot be opened by the next step.\n"
        "Fixed numbers. The table thresholds, 2,000, 200 and 1,000,000 are the detection of structure and the sizes of "
        "the reading; a rank is a position, a definition. None takes a choice from an Episode: which candidate is read "
        "or opened stays the chooser's."
    ),
    "shows": """import json
from function_library.literature.literature_page_content import page_candidates, report_windows
from function_library.literature.search_result_assessment import (
    SEARCH_PROVIDER, SEARCH_URI, article_sources, articles_held_with_text, hit_candidate, ranked_hits, source_kind)

# Parts of one source: tables by structure, prose chunked between them, all as byte ranges; the same bytes give the same ids.
text = 'Méthode: ' + 'a' * 50 + '\\n| protein | KD (nM) |\\n|---|---|\\n| X | 20 |\\n| Z | 35 |\\n' + 'b' * 30
content = text.encode('utf-8')
parts = page_candidates(content)
assert [part['candidate_type'] for part in parts] == ['prose_chunk', 'source_table', 'prose_chunk']
assert parts == page_candidates(content) and content[parts[1]['start']:].startswith(b'| protein')
assert len(report_windows(parts, {parts[0]['candidate_id'], parts[2]['candidate_id']})) == 2   # the table is a gap

# Hit lists: one publication once by any shared identifier, named by the id the fetch takes.
def response(*entries):
    return json.dumps({'resultList': {'result': list(entries)}}).encode()
hits = ranked_hits([response({'pmcid': 'PMC1', 'pmid': '11', 'title': 'A', 'pubYear': 2020, 'abstractText': 'X binds Y.'},
                             {'pmid': '99', 'title': 'cannot be opened: no PMCID'}),
                    response({'pmcid': 'PMC7', 'pmid': '11', 'title': 'A again, by its PMID'},
                             {'pmcid': 'PMC2', 'doi': '10.1/b', 'title': 'B'})])
assert [(hit['pmcid'], hit['provider_rank']) for hit in hits] == [('PMC1', 1), ('PMC2', 2)]
assert hit_candidate(hits[0]) == {'result_id': 'PMC1', 'provider_rank': 1, 'title': 'A', 'description': ', 2020. X binds Y.'}

# Stored sources told by their own fields; an article known by its accession, its text held or not.
class Records:
    sources = {'source_a': {'provider': SEARCH_PROVIDER, 'uri': 'https://example.org/a', 'accession': 'PMC1', 'text_ref': 't1'},
               'source_b': {'provider': SEARCH_PROVIDER, 'uri': 'https://example.org/b', 'accession': 'PMC2', 'text_ref': 't2'},
               'source_c': {'provider': SEARCH_PROVIDER, 'uri': SEARCH_URI, 'accession': '', 'text_ref': ''}}
    def refs(self):
        return list(self.sources)
    def get(self, ref):
        return self.sources[ref]
    def holds(self, ref):
        return ref == 't1'          # the text of PMC2 was never handed over
assert [source_kind(Records.sources[ref]) for ref in sorted(Records.sources)] == ['article', 'article', 'search_response']
assert article_sources(Records()) == {'PMC1': ['source_a'], 'PMC2': ['source_b']}
assert articles_held_with_text(Records()) == {'PMC1': ['source_a']}
""",
    "runs": "python",
    "seen_in": (
        ("literature/search_result_assessment.py", "the hit-list variation: is_search_response, is_article and source_kind (a source told by its record's fields), provider_hits (seven fixed fields, only hits with a PMCID), ranked_hits and IDENTIFIERS (one publication once, ranked after the join), hit_candidate (the PMCID as the id, the description as what is measured), article_sources and articles_held_with_text (an article by its accession; held with its text or not)"),
        ("literature/literature_page_content.py", "the cutting variation: discover_table_regions (tables by structure, the overlap order), chunk_spans (2,000 with 200 of overlap), page_candidates (byte ranges, prose chunked between tables, stable ids), candidate_text, report_windows (the remaining prose joined into windows, a gap starting a new one)"),
        ("literature/literature_record_publications.py", "merge_listed joins the papers a database lists after the hits by the same three identifiers; with_full_text reads their answers with provider_hits"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/messages/internal_summary.py", "search_hits refuses a result list that is not a search response and calls ranked_hits; the candidates leave out hits whose article an examined reference names (article_sources) and are made by hit_candidate"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py", "the listing unit keeps only search responses (source_kind); fetch_search_hit opens an article held with its text without a new fetch (articles_held_with_text)"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/task.py", "assess_content cuts the page with page_candidates before measuring; child_options offers every unused part with its byte range and the report windows"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/messages/internal_summary.py", "cuts the same bytes the same way, consumed_candidates, and report_windows of the parts left"),
        ("episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/report/messages/read_from_parent.py", "the byte windows a report child is handed"),
    ),
    "leads_to": (
        ("literature/lessons/search_result_assessment/assess_search_results/measure_every_candidate_once_before_the_model_chooses_and_show_it_only_what_is_left.py", "what is done with the candidates next: each is measured once and the chooser is shown what is left"),
        ("literature/lessons/literature_record_publications/record_publications/the_papers_a_proteins_own_database_records_list_found_by_its_exact_sequence_join_the_search_hits_as_partial_leads.py", "the same joining rule used a second time, for papers a database lists"),
        ("episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/one_reading_child_a_go_from_parts_not_yet_read.py", "the Episode that offers the parts one at a time to a reader"),
        ("episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/a_child_is_told_a_byte_range_and_hands_back_counts_and_references.py", "why a part is a byte range: what the reading child is told"),
    ),
}
